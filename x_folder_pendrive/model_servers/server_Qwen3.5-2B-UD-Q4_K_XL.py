from typing import Any, Dict, List, Optional

from model_servers.server_base import BaseModelServer


class ModelServer(BaseModelServer):
    """Pemacu terasing khusus untuk Qwen3.5-2B-UD-Q4_K_XL (anti-freeze watchdog aktif, Research Gate OFF)."""

    driver_name: str = "server_Qwen3.5-2B-UD-Q4_K_XL"
    model_family: str = "qwen35"
    think_style: str = "qwen35"
    raw_tool_call_char_limit: int = 18000
    native_tool_arg_char_limit: int = 16000
    enable_research_gate: bool = False

    def format_system_prompt(self, sys_text: str, mode: str, thinking_on: bool) -> str:
        base = super().format_system_prompt(sys_text, mode, thinking_on)
        if mode == "plan":
            base += (
                "\n[QWEN3.5-2B PLAN DISCIPLINE]: "
                "Do NOT call `memory_note` or `mkdir`/write commands in PLAN mode. "
                "When the user asks for a build plan or To-Do checklist (e.g., 8-15 steps), "
                "keep your checklist concise within the requested step count using exact plain-Markdown `- [ ] Step 1: ...` lines."
            )
        return base

    def augment_tool_error(
        self,
        mode: str,
        active_tool_names: List[str],
        tool_name: str,
        tool_res: Dict[str, Any],
        consecutive_count: int,
        fail_streak: int,
    ) -> None:
        super().augment_tool_error(mode, active_tool_names, tool_name, tool_res, consecutive_count, fail_streak)
        if mode == "plan" and tool_name == "memory_note" and fail_streak >= 2:
            tool_res["MODE_AND_TOOLS_GUIDANCE"] = self.build_mode_tool_guidance(
                mode=mode,
                active_tool_names=active_tool_names,
                bad_tool=tool_name,
                reason="memory_note is unnecessary in PLAN mode and failed repeatedly",
            )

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
        # Jika Qwen3.5-2B habis berfikir selepas memanggil alat tetapi tidak menulis jawapan kelihatan,
        # minta 1 pusingan rumusan terus dengan thinking=OFF supaya jawapan tidak kosong.
        if mode not in ("plan", "act") or unresolved_failure or step_idx >= max_steps:
            return None
        if (parsed_text or "").strip():
            return None
        if not (getattr(task, "tool_logs", None) or []):
            return None
        already_recovered = any(
            isinstance(m, dict)
            and m.get("role") == "user"
            and str(m.get("content", "")).startswith("[EMPTY ANSWER RECOVERY]")
            for m in messages
        )
        if already_recovered:
            return None
        return {
            "status_text": "⏳ Menyusun jawapan akhir...",
            "force_disable_thinking": True,
            "prompt": (
                "[EMPTY ANSWER RECOVERY] You already gathered the tool results and finished thinking, "
                "but you did NOT output a visible final answer to the user. "
                "Write your complete, well-structured final answer directly to the user NOW in the user's exact language "
                "based on the verified tool results above. Do NOT call any more tools."
            ),
        }
