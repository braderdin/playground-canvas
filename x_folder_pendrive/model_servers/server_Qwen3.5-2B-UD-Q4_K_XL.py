from model_servers.server_base import BaseModelServer


class ModelServer(BaseModelServer):
    """Pemacu terasing khusus untuk Qwen3.5-2B-UD-Q4_K_XL (anti-freeze watchdog aktif, Research Gate OFF)."""

    driver_name: str = "server_Qwen3.5-2B-UD-Q4_K_XL"
    model_family: str = "qwen35"
    think_style: str = "qwen35"
    raw_tool_call_char_limit: int = 18000
    native_tool_arg_char_limit: int = 16000
    enable_research_gate: bool = False
