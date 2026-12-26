import json
import re
from typing import Any, Dict, List, Tuple

# Parser terasing khas untuk Qwen2.5-Coder-3B-Instruct-Q4_K_M
# Menyokong native_calls, <tool_call> JSON rasmi Qwen2.5, dan sandaran blok kod ```json (1 atau lebih objek JSON)
QWEN25_3B_TOOL_CALL_RE = re.compile(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", re.DOTALL)
QWEN25_3B_FENCE_JSON_RE = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.DOTALL)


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


def _extract_calls_from_json_blob(blob: str, step_idx: int, prefix: str) -> List[Dict[str, Any]]:
    text = (blob or "").strip()
    if not text.startswith("{") and not text.startswith("["):
        return []
    candidates = [text]
    if text.startswith("{") and "}," in text:
        candidates.append(f"[{text}]")
    for cand in candidates:
        try:
            loaded = json.loads(cand)
        except Exception:
            continue
        items = loaded if isinstance(loaded, list) else [loaded]
        out: List[Dict[str, Any]] = []
        for idx, obj in enumerate(items):
            if not isinstance(obj, dict):
                continue
            fn_name = str(obj.get("name", "")).strip()
            has_args_key = ("arguments" in obj) or ("parameters" in obj)
            if fn_name and has_args_key:
                raw_args = obj.get("arguments")
                if raw_args is None:
                    raw_args = obj.get("parameters", {})
                out.append({
                    "id": f"call_{prefix}_{step_idx}_{idx}",
                    "name": fn_name,
                    "arguments": _normalize_call_args(raw_args),
                })
        if out:
            return out
    return []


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
                "id": tc.get("id") or f"call_qwen25c3b_{step_idx}_{idx}",
                "name": fn_name,
                "arguments": _normalize_call_args(fn.get("arguments", "{}")),
            })
        return parsed, (raw_text or "").strip()

    text = raw_text or ""

    # 2. Format rasmi Qwen2.5-Instruct: <tool_call>{"name": "...", "arguments": {...}}</tool_call>
    for idx, m in enumerate(QWEN25_3B_TOOL_CALL_RE.finditer(text)):
        parsed.extend(_extract_calls_from_json_blob(m.group(1), step_idx, f"qwen25c3b_tag_{idx}"))

    cleaned = QWEN25_3B_TOOL_CALL_RE.sub("", text)

    # 3. Sandaran selamat: blok ```json ... ``` (menyokong 1 objek atau beberapa objek dipisahkan koma)
    if not parsed:
        removed_spans: List[Tuple[int, int]] = []
        for idx, m in enumerate(QWEN25_3B_FENCE_JSON_RE.finditer(cleaned)):
            found = _extract_calls_from_json_blob(m.group(1), step_idx, f"qwen25c3b_fence_{idx}")
            if found:
                parsed.extend(found)
                removed_spans.append((m.start(), m.end()))
        if removed_spans:
            parts: List[str] = []
            cursor = 0
            for start, end in removed_spans:
                parts.append(cleaned[cursor:start])
                cursor = end
            parts.append(cleaned[cursor:])
            cleaned = "".join(parts)

    return parsed, cleaned.strip()
