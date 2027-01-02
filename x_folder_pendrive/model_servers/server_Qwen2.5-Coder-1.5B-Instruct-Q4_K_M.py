from model_servers.server_base import BaseModelServer


class ModelServer(BaseModelServer):
    """Pemacu terasing khusus untuk Qwen2.5-Coder-1.5B-Instruct-Q4_K_M."""

    driver_name: str = "server_Qwen2.5-Coder-1.5B-Instruct-Q4_K_M"
    model_family: str = "qwen25_coder"
    think_style: str = "none"
    enable_research_gate: bool = False
