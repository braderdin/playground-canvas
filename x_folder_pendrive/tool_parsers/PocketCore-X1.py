import json
import re
from typing import Any, Dict, List, Optional, Tuple

TOOL_CALL_TAG_RE = re.compile(r"<tool_call>\s*(.*?)\s*</tool_call>", re.DOTALL)


def parse_tool_calls(
    raw_text: str, native_calls: Optional[List[Dict[str, Any]]] = None
) -> Tuple[List[Dict[str, Any]], str]:
    calls: List[Dict[str, Any]] = []
    if native_calls:
        for nc in native_calls:
            fn = nc.get("function") or {}
            name = str(fn.get("name", "")).strip()
            raw_args = fn.get("arguments", "{}")
            try:
                args = json.loads(raw_args) if isinstance(raw_args, str) else (raw_args or {})
            except Exception:
                args = {}
            if name:
                calls.append({"name": name, "arguments": args})

    txt = raw_text or ""
    for m in TOOL_CALL_TAG_RE.finditer(txt):
        block = m.group(1).strip()
        try:
            obj = json.loads(block)
            if isinstance(obj, dict) and obj.get("name"):
                args = obj.get("arguments")
                if isinstance(args, str):
                    try:
                        args = json.loads(args)
                    except Exception:
                        args = {}
                calls.append({"name": str(obj["name"]).strip(), "arguments": args if isinstance(args, dict) else {}})
        except Exception:
            continue

    clean_text = TOOL_CALL_TAG_RE.sub("", txt)
    clean_text = re.sub(r"<\|\"\|>.*", "", clean_text, flags=re.DOTALL)
    clean_text = re.sub(r"<tool_call>\s*$", "", clean_text).strip()
    return calls, clean_text
