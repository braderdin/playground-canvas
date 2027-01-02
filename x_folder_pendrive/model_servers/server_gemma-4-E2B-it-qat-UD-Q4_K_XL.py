import re
from typing import Any, Dict, List, Optional

from model_servers.server_base import BaseModelServer


class ModelServer(BaseModelServer):
    """Pemacu terasing khusus untuk gemma-4-E2B-it-qat-UD-Q4_K_XL."""

    driver_name: str = "server_gemma-4-E2B-it-qat-UD-Q4_K_XL"
    model_family: str = "gemma4"
    think_style: str = "gemma4"
    prepend_think_token: bool = True
    enable_research_gate: bool = True
    enable_plan_deep_research_prompt: bool = True
    enable_act_auto_continue: bool = True

    def get_plan_research_directive(self) -> str:
        return (
            "- MANDATORY DEEP RESEARCH FIRST (ONLINE vs OFFLINE vs MCP): Distinguish sources clearly — "
            "`search_offline_docs` queries local `docs_offline/docs_index.sqlite`, "
            "`context7_resolve_library`/`context7_query_docs` queries online library docs via MCP Context7, "
            "and `web_search` + `fetch_webpage` searches the live internet. Whenever the user asks for online/web research, "
            "fresh ideas, comparisons, or up-to-date references, you MUST perform thorough online verification FIRST: "
            "perform 5 to 10 total `web_search` + `fetch_webpage` checks (1-3 focused `web_search` queries covering EVERY distinct topic asked, "
            "followed by `fetch_webpage` on at least 2 to 3 distinct relevant URLs PER topic — minimum 5 full pages read in total) "
            "so every single question and detail is thoroughly verified BEFORE presenting your answer or plan. "
            "NEVER stop at search snippets alone, and NEVER write 'I will check...' without actually emitting the tool calls."
        )

    def evaluate_research_gate(
        self,
        mode: str,
        task: Any,
        messages: List[Dict[str, Any]],
        parsed_text: str,
        unresolved_failure: Optional[Dict[str, str]],
        step_idx: int,
        max_steps: int,
    ) -> Optional[Dict[str, str]]:
        if mode not in ("plan", "act") or unresolved_failure or step_idx >= max_steps:
            return None

        _rg_count = sum(
            1 for _m in messages
            if isinstance(_m, dict)
            and _m.get("role") == "user"
            and str(_m.get("content", "")).startswith("[RESEARCH GATE")
        )
        if _rg_count >= 2:
            return None

        _ws_groups: List[Dict[str, Any]] = []
        _all_ws_urls: List[str] = []
        _fetched_urls: set[str] = set()
        _fetch_ok_calls = 0
        _had_empty_ws = False
        _c7_resolved = False
        _c7_queried = False

        for _lg in getattr(task, "tool_logs", []) or []:
            if not isinstance(_lg, dict):
                continue
            _lt = _lg.get("tool")
            _raw_lr = _lg.get("result")
            _lr: Dict[str, Any] = _raw_lr if isinstance(_raw_lr, dict) else {}
            _raw_la = _lg.get("args")
            _la: Dict[str, Any] = _raw_la if isinstance(_raw_la, dict) else {}
            if _lt == "web_search":
                if _lr.get("status") == "online":
                    _grp_q = str(_la.get("query") or _lr.get("query") or "web").strip()
                    _grp_urls: List[str] = []
                    _res_list = _lr.get("results")
                    if isinstance(_res_list, list):
                        for _it in _res_list:
                            if isinstance(_it, dict):
                                _u = str(_it.get("url") or "").strip()
                                if _u.startswith(("http://", "https://")):
                                    if _u not in _grp_urls:
                                        _grp_urls.append(_u)
                                    if _u not in _all_ws_urls:
                                        _all_ws_urls.append(_u)
                    if _grp_urls:
                        _ws_groups.append({"query": _grp_q, "urls": _grp_urls})
                elif _lr.get("status") == "online_no_results":
                    _had_empty_ws = True
            elif _lt == "fetch_webpage":
                _fu = str(_la.get("url") or _lr.get("url") or "").strip()
                if _fu:
                    _fetched_urls.add(_fu)
                if _lr.get("status") == "ok":
                    _fetch_ok_calls += 1
            elif _lt == "context7_resolve_library" and _lr.get("status") == "ok":
                _c7_resolved = True
            elif _lt == "context7_query_docs":
                _c7_queried = True

        _prompt_low = str(getattr(task, "prompt", "") or "").lower()
        _wants_online = bool(
            re.search(
                r"\b(cari\s+online|search\s+online|carian\s+online|carian\s+web|online|internet|web\s*search|terkini|terbaharu|latest|free\s*tier|freetier)\b",
                _prompt_low,
            )
        ) and not bool(re.search(r"\b(offline|luar\s+talian)\b", _prompt_low))
        _multi_topic = bool(
            re.search(r"\b(dan\s+juga|serta\s+pasal|dan\s+pasal|bandingkan|vs\.?|and\s+also)\b", _prompt_low)
        )

        # Gerbang 1: Pengguna minta carian online tetapi model belum panggil web_search/fetch/context7 langsung
        if _wants_online and not _ws_groups and not _had_empty_ws and not _fetched_urls and not _c7_queried:
            return {
                "status_text": "⏳ Sedang menjalankan carian internet rasmi...",
                "prompt": (
                    f"[RESEARCH GATE {_rg_count + 1}/2] STOP: You answered from memory WITHOUT calling `web_search` or `fetch_webpage`! "
                    "Never claim you verified online when 0 web tools were called. "
                    "Call `web_search` RIGHT NOW with short English queries (emit ONE separate `web_search` call per distinct service/topic asked by the user), "
                    "then read the returned official pages with `fetch_webpage` before writing your final answer."
                ),
            }

        # Gerbang 2: Pengguna tanya 2+ topik tetapi model baru cari 1 topik sahaja
        if _wants_online and _multi_topic and len(_ws_groups) == 1 and _rg_count == 0:
            _only_q = str(_ws_groups[0]["query"])
            _rem_first = [_u for _u in _ws_groups[0]["urls"] if _u not in _fetched_urls][:2]
            _extra_u = ("\nYou can also fetch these pages in parallel:\n" + "\n".join(f"- {_u}" for _u in _rem_first)) if _rem_first else ""
            return {
                "status_text": "⏳ Sedang menyemak topik kedua secara online...",
                "prompt": (
                    f"[RESEARCH GATE {_rg_count + 1}/2] The user asked about MULTIPLE topics, but you only ran `web_search` for ONE topic (`{_only_q}`). "
                    "Do NOT answer the other topic(s) from memory! "
                    f"Call `web_search` RIGHT NOW for the remaining unsearched topic(s) from the user's prompt.{_extra_u}"
                ),
            }

        # Gerbang 3: Wajib baca sekurang-kurangnya 2 halaman per topik (kira juga bacaan offset penuh)
        _per_topic_min = 2
        _total_target = min(max(2, len(_ws_groups) * 2), len(_all_ws_urls))
        _uncovered_topics: List[str] = []
        _seen_uncov_q: set[str] = set()
        _prioritized_picks: List[str] = []
        _seen_picks: set[str] = set()

        for _rank_i in range(3):
            for _grp in _ws_groups:
                _g_urls: List[str] = _grp["urls"]
                _g_q = str(_grp["query"])
                _g_fetched = sum(1 for _u in _g_urls if _u in _fetched_urls)
                if len(_ws_groups) == 1 and _fetch_ok_calls >= 2:
                    _g_fetched = max(_g_fetched, 2)
                _g_need = min(_per_topic_min, len(_g_urls))
                if _g_fetched < _g_need:
                    if _g_q not in _seen_uncov_q:
                        _seen_uncov_q.add(_g_q)
                        _uncovered_topics.append(f"{_g_q} ({_g_fetched}/{_g_need})")
                    _g_rem = [_u for _u in _g_urls if _u not in _fetched_urls and _u not in _seen_picks]
                    if _rank_i < len(_g_rem):
                        _u_pick = _g_rem[_rank_i]
                        _seen_picks.add(_u_pick)
                        _prioritized_picks.append(f"- [{_g_q}] {_u_pick}")

        _effective_fetched = max(len(_fetched_urls), _fetch_ok_calls) if len(_ws_groups) == 1 else len(_fetched_urls)
        if _prioritized_picks and (_uncovered_topics or _effective_fetched < _total_target):
            _pick_list = "\n".join(_prioritized_picks[:4])
            _gap_note = f" Uncovered topic(s): {', '.join(_uncovered_topics)}." if _uncovered_topics else ""
            return {
                "status_text": "⏳ Sedang membaca halaman rujukan rasmi untuk melengkapkan jawapan...",
                "prompt": (
                    f"[RESEARCH GATE {_rg_count + 1}/2] Your online research is incomplete "
                    f"({_effective_fetched}/{_total_target} pages fetched).{_gap_note} "
                    "Call `fetch_webpage` on the prioritized URLs below RIGHT NOW (2-3 in parallel), then write your final complete answer:\n"
                    f"{_pick_list}"
                ),
            }

        if not _ws_groups and _had_empty_ws and _rg_count == 0:
            return {
                "status_text": "⏳ Cuba semula carian internet dengan kata kunci lebih ringkas...",
                "prompt": (
                    f"[RESEARCH GATE {_rg_count + 1}/2] Your previous `web_search` returned 0 results because the query was too long or specific. "
                    "Retry `web_search` RIGHT NOW using shorter, simpler 3 to 4 word keywords, then fetch the returned pages with `fetch_webpage`."
                ),
            }

        if _c7_resolved and not _c7_queried:
            return {
                "status_text": "⏳ Sedang mengambil dokumentasi penuh melalui MCP Context7...",
                "prompt": (
                    f"[RESEARCH GATE {_rg_count + 1}/2] You called `context7_resolve_library` and obtained a library ID, "
                    "but you have NOT called `context7_query_docs` yet. "
                    "Call `context7_query_docs` with the resolved `library_id` (e.g., `/org/project`) and a specific query RIGHT NOW before answering."
                ),
            }

        return None
