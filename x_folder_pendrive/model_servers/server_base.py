import re
from typing import Any, Dict, List, Optional, Tuple

THOUGHT_BLOCK_RE = re.compile(r"<\|channel>thought\n(.*?)<channel\|>", re.DOTALL)
QWEN_THINK_BLOCK_RE = re.compile(r"<think>\s*(.*?)\s*</think>", re.DOTALL)
ACT_PENDING_TODO_RE = re.compile(r"(?m)^\s*(?:[-*+]|\d+[.)])?\s*\[\s*\]\s+")


class BaseModelServer:
    """
    Kelas asas pemacu model terasing bagi AI Pocket Lab.
    Lalai selamat: sifar Research Gate, sifar paksaan gelung tambahan,
    supaya model baharu atau model kecil sentiasa berhenti dengan bersih.
    """

    # Identiti & keupayaan lalai model
    driver_name: str = "server_base"
    model_family: str = "generic"
    think_style: str = "none"  # none | gemma4 | qwen35
    prepend_think_token: bool = False
    is_cloud_hybrid: bool = False

    # Kawalan pintu gelung (opt-in per model sahaja)
    enable_research_gate: bool = False
    enable_plan_deep_research_prompt: bool = False
    enable_act_auto_continue: bool = True

    # Had watchdog strim alat (boleh ditala berasingan per model)
    raw_tool_call_char_limit: int = 18000
    native_tool_arg_char_limit: int = 16000

    # Pelarasan perkakasan & anggaran VRAM khusus model
    est_layers_override: int = 0
    vulkan_overhead_extra_mb: float = 0.0

    # Pemalam UI pilihan (untuk model khas seperti braderdin / autobot pada masa hadapan)
    ui_plugin: str = ""

    def __init__(self, model_stem: str = "") -> None:
        self.model_stem = model_stem

    # --- Cangkuk 1: Perkakasan & VRAM ---
    def get_est_layers(self, size_gb: float) -> int:
        if self.est_layers_override > 0:
            return int(self.est_layers_override)
        return 28 if size_gb >= 3.8 else 36

    def get_vulkan_overhead_mb(self, size_gb: float) -> float:
        base_mb = 350.0 if size_gb >= 2.5 else 200.0
        return base_mb + float(self.vulkan_overhead_extra_mb)

    # --- Cangkuk 2: Penyediaan Prompt & Mod ---
    def get_plan_research_directive(self) -> str:
        # Arahan penyelidikan ringan & selamat untuk model biasa/kecil
        return (
            "- RESEARCH SOURCES (ONLINE vs OFFLINE vs MCP): Distinguish sources clearly — "
            "`search_offline_docs` queries local `docs_offline/docs_index.sqlite`, "
            "`context7_resolve_library`/`context7_query_docs` queries online library docs via MCP Context7, "
            "and `web_search` + `fetch_webpage` searches the live internet when online verification is requested. "
            "Never write 'I will check...' without emitting the actual tool call."
        )

    def format_system_prompt(self, sys_text: str, mode: str, thinking_on: bool) -> str:
        if self.prepend_think_token and thinking_on and not sys_text.startswith("<|think|>"):
            return f"<|think|>\n{sys_text}"
        return sys_text

    # --- Cangkuk 3: Penguraian Strim Langsung & Akhir ---
    def _strip_stray_qwen_tags(self, text: str) -> str:
        return re.sub(r"</?think>", "", text or "").strip()

    def extract_live_stream_parts(
        self, raw_text: str, reasoning_buf: str, thinking_on: bool = True
    ) -> Tuple[str, str]:
        txt = raw_text or ""
        if self.think_style == "qwen35":
            if reasoning_buf.strip():
                closed_thoughts = QWEN_THINK_BLOCK_RE.findall(txt)
                visible_ans = self._strip_stray_qwen_tags(QWEN_THINK_BLOCK_RE.sub("", txt))
                parts = [p.strip() for p in [reasoning_buf, *closed_thoughts] if p and p.strip()]
                return "\n".join(parts), visible_ans
            if "</think>" in txt and "<think>" not in txt:
                txt = "<think>\n" + txt
            elif thinking_on and txt and "<think>" not in txt and "</think>" not in txt:
                txt = "<think>\n" + txt
            closed_thoughts = QWEN_THINK_BLOCK_RE.findall(txt)
            without_closed = QWEN_THINK_BLOCK_RE.sub("", txt)
            open_tag = "<think>"
            live_open = ""
            if open_tag in without_closed:
                before_open, after_open = without_closed.split(open_tag, 1)
                live_open = after_open.lstrip("\n")
                visible_ans = self._strip_stray_qwen_tags(before_open)
            else:
                visible_ans = self._strip_stray_qwen_tags(without_closed)
            parts = [p.strip() for p in [reasoning_buf, *closed_thoughts, live_open] if p and p.strip()]
            return "\n".join(parts), visible_ans

        if self.think_style == "gemma4":
            closed_thoughts = THOUGHT_BLOCK_RE.findall(txt)
            without_closed = THOUGHT_BLOCK_RE.sub("", txt)
            open_tag = "<|channel>thought"
            live_open = ""
            if open_tag in without_closed:
                before_open, after_open = without_closed.split(open_tag, 1)
                live_open = after_open.lstrip("\n")
                visible_ans = before_open.strip()
            else:
                visible_ans = without_closed.strip()
            parts = [p.strip() for p in [reasoning_buf, *closed_thoughts, live_open] if p and p.strip()]
            return "\n".join(parts), visible_ans

        return (reasoning_buf or "").strip(), txt.strip()

    def parse_final_output(
        self, raw_text: str, thinking_on: bool = True, has_reasoning_buf: bool = False
    ) -> Tuple[str, str]:
        txt = raw_text or ""
        if self.think_style == "qwen35":
            if has_reasoning_buf and "</think>" not in txt:
                return "", self._strip_stray_qwen_tags(txt)
            if "</think>" in txt and "<think>" not in txt:
                txt = "<think>\n" + txt
            thoughts = QWEN_THINK_BLOCK_RE.findall(txt)
            thought_str = "\n".join(t.strip() for t in thoughts if t.strip())
            clean_answer = self._strip_stray_qwen_tags(QWEN_THINK_BLOCK_RE.sub("", txt))
            return thought_str, clean_answer

        if self.think_style == "gemma4":
            thoughts = THOUGHT_BLOCK_RE.findall(txt)
            thought_str = "\n".join(t.strip() for t in thoughts if t.strip())
            clean_answer = THOUGHT_BLOCK_RE.sub("", txt).strip()
            return thought_str, clean_answer

        return "", txt.strip()

    # --- Cangkuk 4: Pintu Penyelidikan (Lalai: TIDAK AKTIF) ---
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
        return None

    # --- Cangkuk 4b: Pemulihan Jawapan Kosong Selepas Tool (Lalai: TIDAK AKTIF) ---
    def evaluate_empty_answer_recovery(
        self,
        mode: str,
        task: Any,
        messages: List[Dict[str, Any]],
        parsed_text: str,
        unresolved_failure: Optional[Dict[str, str]],
        step_idx: int,
        max_steps: int,
    ) -> Optional[Dict[str, Any]]:
        return None

    # --- Cangkuk 5: Auto-Continue Mod ACT ---
    def should_auto_continue_act(
        self,
        mode: str,
        parsed_text: str,
        unresolved_failure: Optional[Dict[str, str]],
        auto_continue_count: int,
        max_auto_continue: int,
        step_idx: int,
        max_steps: int,
    ) -> bool:
        if not self.enable_act_auto_continue:
            return False
        return bool(
            mode == "act"
            and not unresolved_failure
            and auto_continue_count < max_auto_continue
            and step_idx < max_steps
            and ACT_PENDING_TODO_RE.search(parsed_text or "")
        )

    # --- Cangkuk 6: Peringatan Mod Aktif & Senarai Alat Sah Bila Salah Guna Alat ---
    def build_mode_tool_guidance(
        self,
        mode: str,
        active_tool_names: List[str],
        bad_tool: str,
        reason: str,
    ) -> str:
        m_up = (mode or "ask").upper()
        if m_up == "ASK":
            mode_desc = "ASK MODE (CHAT & Q&A ONLY — 0 WORKSPACE TOOLS)"
            next_act = "Answer directly in prose without calling any workspace tools."
        elif m_up == "PLAN":
            mode_desc = "PLAN MODE (STRICT READ-ONLY — NO FILE/FOLDER CREATION OR EDITS)"
            next_act = (
                "Stop retrying blocked or failing tools immediately and output your complete plan "
                "ending with plain Markdown `- [ ] Step 1: ...` checkboxes so the user can switch to ACT mode."
            )
        else:
            mode_desc = "ACT MODE (AUTONOMOUS FULL READ/WRITE/EXECUTE)"
            next_act = "Inspect the error, switch to a valid tool from the active list below, and complete the task."
        tools_str = ", ".join(active_tool_names) if active_tool_names else "NONE (0 tools)"
        return (
            f"[MODE & ACTIVE TOOLS CORRECTION] You are currently in {mode_desc}. "
            f"Tool `{bad_tool}` failed/was rejected: {reason}. "
            f"AVAILABLE TOOLS IN {m_up} MODE ({len(active_tool_names)}): {tools_str}. "
            f"{next_act}"
        )

    def augment_tool_error(
        self,
        mode: str,
        active_tool_names: List[str],
        tool_name: str,
        tool_res: Dict[str, Any],
        consecutive_count: int,
        fail_streak: int,
    ) -> None:
        err_txt = str(tool_res.get("error", "") or "")
        if "BLOCKED IN PLAN MODE" in err_txt or "ACT-only tool" in err_txt:
            tool_res["MODE_AND_TOOLS_GUIDANCE"] = self.build_mode_tool_guidance(
                mode=mode,
                active_tool_names=active_tool_names,
                bad_tool=tool_name,
                reason=err_txt[:160],
            )

    # --- Cangkuk 7: Enjin Awan-Hibrid (Lalai: Tidak Aktif untuk GGUF Lokal) ---
    def build_cloud_stream_request(
        self,
        *,
        payload: Dict[str, Any],
        cloud_mode: str = "model",
    ) -> Tuple[str, bytes, Dict[str, str]]:
        raise NotImplementedError(f"{self.driver_name} bukan pemacu cloud-hybrid.")

    async def check_cloud_health(self) -> Dict[str, Any]:
        raise NotImplementedError(f"{self.driver_name} bukan pemacu cloud-hybrid.")

    async def run_cloud_chat(
        self,
        *,
        messages: List[Dict[str, Any]],
        params: Dict[str, Any],
        thinking_on: bool,
        tools_schema: Optional[List[Dict[str, Any]]] = None,
        cloud_mode: str = "model",
    ) -> Dict[str, Any]:
        raise NotImplementedError(f"{self.driver_name} bukan pemacu cloud-hybrid.")

    # --- Manifes Keupayaan UI untuk Frontend ---
    def get_ui_capabilities(self) -> Dict[str, Any]:
        return {
            "driver_name": self.driver_name,
            "model_family": self.model_family,
            "think_style": self.think_style,
            "research_gate": self.enable_research_gate,
            "ui_plugin": self.ui_plugin or None,
            "is_cloud_hybrid": self.is_cloud_hybrid,
        }
