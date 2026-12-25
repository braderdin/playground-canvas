import json
import re
from typing import Any, Dict, List, Tuple

# Parser khusus untuk format tool calling Gemma 4 (<|tool_call>call:nama{...}<tool_call|> & JSON)
GEMMA_TOOL_CALL_RE = re.compile(r"<\|tool_call>call:([a-zA-Z0-9_]+)\{(.*?)\}<tool_call\|>", re.DOTALL)


def parse_model_tool_calls(raw_text: str, native_calls: List[Dict[str, Any]], step_idx: int = 1) -> Tuple[List[Dict[str, Any]], str]:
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

    for idx, m in enumerate(GEMMA_TOOL_CALL_RE.finditer(raw_text or "")):
        fn_name = m.group(1)
        body = "{" + m.group(2) + "}"
        jsonified = re.sub(r'([{\s,])([a-zA-Z0-9_]+)\s*:', r'\1"\2":', body)
        try:
            args = json.loads(jsonified)
        except Exception:
            args = {"raw": m.group(2)}
        parsed.append({
            "id": f"call_gemma_{step_idx}_{idx}",
            "name": fn_name,
            "arguments": args,
        })
    cleaned = GEMMA_TOOL_CALL_RE.sub("", raw_text or "").strip()
    return parsed, cleaned
