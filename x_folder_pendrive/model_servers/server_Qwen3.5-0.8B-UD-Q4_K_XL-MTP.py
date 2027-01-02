from model_servers.server_base import BaseModelServer


class ModelServer(BaseModelServer):
    """Pemacu terasing khusus untuk Qwen3.5-0.8B-UD-Q4_K_XL-MTP."""

    driver_name: str = "server_Qwen3.5-0.8B-UD-Q4_K_XL-MTP"
    model_family: str = "qwen35"
    think_style: str = "qwen35"
    est_layers_override: int = 24
    enable_research_gate: bool = False
