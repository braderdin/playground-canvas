import json
import re
from typing import Any, Dict, List, Tuple

# Parser terasing khas untuk Qwen2.5-Coder-1.5B-Instruct-Q4_K_M
# Menyokong native_calls, <tool_call> JSON rasmi Qwen2.5, dan sandaran blok kod ```json
QWEN25_TOOL_CALL_RE = re.compile(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", re.DOTALL)
QWEN25_FENCE_JSON_RE = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL)


def _normalize_call_args(raw_args: Any) -> Dict[str, Any]:
    if isinstance(raw_args, dict):
        return raw_args
    if isinstance(raw_args, str):
        val = raw_args.strip()
        if not val:
            return {}
        try:
            loaded = json.loads(val)
            return loaded if isinstance(loaded, dict) else {"raw": raw_args}
        except Exception:
            return {"raw": raw_args}
    return {}


def parse_model_tool_calls(
    raw_text: str,
    native_calls: List[Dict[str, Any]],
    step_idx: int = 1,
) -> Tuple[List[Dict[str, Any]], str]:
    parsed: List[Dict[str, Any]] = []

    # 1. Keutamaan utama: native_calls daripada llama-server (OpenAI tool calling)
    if native_calls:
        for idx, tc in enumerate(native_calls):
            fn = tc.get("function", {})
            fn_name = str(fn.get("name", "")).strip()
            if not fn_name:
                continue
            parsed.append({
                "id": tc.get("id") or f"call_qwen25c15b_{step_idx}_{idx}",
                "name": fn_name,
                "arguments": _normalize_call_args(fn.get("arguments", "{}")),
            })
        return parsed, (raw_text or "").strip()

    text = raw_text or ""

    # 2. Format rasmi Qwen2.5-Instruct: <tool_call>{"name": "...", "arguments": {...}}</tool_call>
    for idx, m in enumerate(QWEN25_TOOL_CALL_RE.finditer(text)):
        try:
            obj = json.loads(m.group(1))
            if not isinstance(obj, dict):
                continue
            fn_name = str(obj.get("name", "")).strip()
            raw_args = obj.get("arguments")
            if raw_args is None:
                raw_args = obj.get("parameters", {})
            if fn_name:
                parsed.append({
                    "id": f"call_qwen25c15b_tag_{step_idx}_{idx}",
                    "name": fn_name,
                    "arguments": _normalize_call_args(raw_args),
                })
        except Exception:
            pass

    cleaned = QWEN25_TOOL_CALL_RE.sub("", text)

    # 3. Sandaran selamat: blok ```json {"name": "...", "arguments": {...}} ``` (jika tiada tag <tool_call>)
    if not parsed:
        removed_spans: List[Tuple[int, int]] = []
        for idx, m in enumerate(QWEN25_FENCE_JSON_RE.finditer(cleaned)):
            try:
                obj = json.loads(m.group(1))
                if not isinstance(obj, dict):
                    continue
                fn_name = str(obj.get("name", "")).strip()
                has_args_key = ("arguments" in obj) or ("parameters" in obj)
                if fn_name and has_args_key:
                    raw_args = obj.get("arguments")
                    if raw_args is None:
                        raw_args = obj.get("parameters", {})
                    parsed.append({
                        "id": f"call_qwen25c15b_fence_{step_idx}_{idx}",
                        "name": fn_name,
                        "arguments": _normalize_call_args(raw_args),
                    })
                    removed_spans.append((m.start(), m.end()))
            except Exception:
                pass
        if removed_spans:
            parts: List[str] = []
            cursor = 0
            for start, end in removed_spans:
                parts.append(cleaned[cursor:start])
                cursor = end
            parts.append(cleaned[cursor:])
            cleaned = "".join(parts)

    return parsed, cleaned.strip()
