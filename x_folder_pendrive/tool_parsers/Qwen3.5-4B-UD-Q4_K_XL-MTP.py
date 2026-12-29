import json
import re
from typing import Any, Dict, List, Tuple

# Parser terasing khas untuk format tool calling Qwen3.5-2B (<tool_call> JSON & XML <function=...>)
QWEN_JSON_CALL_RE = re.compile(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", re.DOTALL)
QWEN_XML_BLOCK_RE = re.compile(r"<tool_call>\s*<function=([a-zA-Z0-9_]+)>(.*?)</function>\s*</tool_call>", re.DOTALL)
QWEN_PARAM_RE = re.compile(r"<parameter=([a-zA-Z0-9_]+)>\s*(.*?)\s*</parameter>", re.DOTALL)


def _coerce_param_value(raw_val: str) -> Any:
    val = raw_val.strip()
    if (val.startswith("{") and val.endswith("}")) or (val.startswith("[") and val.endswith("]")):
        try:
            return json.loads(val)
        except Exception:
            return raw_val
    if val.lower() == "true":
        return True
    if val.lower() == "false":
        return False
    if re.fullmatch(r"-?\d+", val):
        try:
            return int(val)
        except Exception:
            return raw_val
    return raw_val


def parse_model_tool_calls(
    raw_text: str,
    native_calls: List[Dict[str, Any]],
    step_idx: int = 1,
) -> Tuple[List[Dict[str, Any]], str]:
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
                "id": tc.get("id") or f"call_qwen_{step_idx}_{idx}",
                "name": fn.get("name", ""),
                "arguments": args_dict,
            })
        return parsed, (raw_text or "").strip()

    text = raw_text or ""

    # 1. Sokong format standard Qwen3.5: <tool_call>{"name": "...", "arguments": {...}}</tool_call>
    for idx, m in enumerate(QWEN_JSON_CALL_RE.finditer(text)):
        try:
            obj = json.loads(m.group(1))
            fn_name = obj.get("name", "")
            args = obj.get("arguments") or obj.get("parameters") or {}
            if isinstance(args, str):
                try:
                    args = json.loads(args)
                except Exception:
                    args = {"raw": args}
            if fn_name:
                parsed.append({
                    "id": f"call_qwen_json_{step_idx}_{idx}",
                    "name": fn_name,
                    "arguments": args,
                })
        except Exception:
            pass

    cleaned = QWEN_JSON_CALL_RE.sub("", text)

    # 2. Sokong format XML Qwen3/3.5: <tool_call><function=nama><parameter=kunci>nilai</parameter></function></tool_call>
    for idx, m in enumerate(QWEN_XML_BLOCK_RE.finditer(cleaned)):
        fn_name = m.group(1)
        inner = m.group(2)
        args_dict: Dict[str, Any] = {}
        for pm in QWEN_PARAM_RE.finditer(inner):
            args_dict[pm.group(1)] = _coerce_param_value(pm.group(2))
        parsed.append({
            "id": f"call_qwen_xml_{step_idx}_{idx}",
            "name": fn_name,
            "arguments": args_dict,
        })

    cleaned = QWEN_XML_BLOCK_RE.sub("", cleaned).strip()
    return parsed, cleaned
