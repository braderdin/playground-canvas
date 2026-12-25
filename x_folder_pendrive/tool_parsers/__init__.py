import importlib.util
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

PARSERS_DIR = Path(__file__).resolve().parent
GENERIC_XML_CALL_RE = re.compile(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", re.DOTALL)


def _fallback_parse(raw_text: str, native_calls: List[Dict[str, Any]], step_idx: int = 1) -> Tuple[List[Dict[str, Any]], str]:
    parsed: List[Dict[str, Any]] = []
    if native_calls:
        for idx, tc in enumerate(native_calls):
            fn = tc.get("function", {})
            raw_args = fn.get("arguments", "{}")
            try:
                args_dict = json.loads(raw_args) if isinstance(raw_args, str) else (raw_args or {})
            except Exception:
                args_dict = {}
            parsed.append({
                "id": tc.get("id") or f"call_{step_idx}_{idx}",
                "name": fn.get("name", ""),
                "arguments": args_dict,
            })
        return parsed, (raw_text or "").strip()

    for idx, m in enumerate(GENERIC_XML_CALL_RE.finditer(raw_text or "")):
        try:
            obj = json.loads(m.group(1))
            parsed.append({
                "id": f"call_xml_{step_idx}_{idx}",
                "name": obj.get("name", ""),
                "arguments": obj.get("arguments") or obj.get("parameters") or {},
            })
        except Exception:
            pass
    cleaned = GENERIC_XML_CALL_RE.sub("", raw_text or "").strip()
    return parsed, cleaned


def dispatch_model_tool_parser(
    model_stem: str,
    raw_text: str,
    native_calls: List[Dict[str, Any]],
    step_idx: int = 1,
) -> Tuple[List[Dict[str, Any]], str]:
    # Muatkan fail parser khusus mengikut nama model (1 model = 1 fail .py di tool_parsers/)
    mod_file = PARSERS_DIR / f"{model_stem}.py"
    if mod_file.exists():
        spec = importlib.util.spec_from_file_location(f"parser_{model_stem}", str(mod_file))
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if hasattr(mod, "parse_model_tool_calls"):
                return mod.parse_model_tool_calls(raw_text, native_calls, step_idx)
    return _fallback_parse(raw_text, native_calls, step_idx)
