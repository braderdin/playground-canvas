import importlib.util
from pathlib import Path
from typing import Dict, List, Tuple, Type

from .server_base import BaseModelServer

MODEL_SERVERS_DIR = Path(__file__).resolve().parent
_DRIVER_CACHE: Dict[str, Tuple[int, Type[BaseModelServer]]] = {}


def _load_driver_class(model_stem: str) -> Type[BaseModelServer]:
    stem = (model_stem or "").strip()
    if not stem:
        return BaseModelServer

    cand = MODEL_SERVERS_DIR / f"server_{stem}.py"
    if not cand.exists() or not cand.is_file():
        return BaseModelServer

    try:
        mtime_ns = cand.stat().st_mtime_ns
        cached = _DRIVER_CACHE.get(stem)
        if cached is not None and cached[0] == mtime_ns:
            return cached[1]

        mod_name = f"pocket_model_server_{stem.replace('-', '_').replace('.', '_')}"
        spec = importlib.util.spec_from_file_location(mod_name, str(cand))
        if spec is None or spec.loader is None:
            return BaseModelServer

        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        cls = getattr(mod, "ModelServer", None)
        if isinstance(cls, type) and issubclass(cls, BaseModelServer):
            _DRIVER_CACHE[stem] = (mtime_ns, cls)
            return cls
    except Exception as exc:
        # Ralat pada 1 fail pemacu tidak dibenarkan menjatuhkan model lain
        print(f"[MODEL_SERVER WARN] Gagal memuatkan {cand.name}: {type(exc).__name__}: {exc}", flush=True)

    return BaseModelServer


def get_model_server(model_stem: str) -> BaseModelServer:
    cls = _load_driver_class(model_stem)
    return cls(model_stem=model_stem)


def list_registered_model_servers() -> List[str]:
    out: List[str] = []
    for p in sorted(MODEL_SERVERS_DIR.glob("server_*.py")):
        if p.name == "server_base.py":
            continue
        out.append(p.stem[len("server_"):])
    return out
