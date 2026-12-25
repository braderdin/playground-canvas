"""
Pemuat Turun & Penapis Dokumentasi Luar Talian Pintar (V6 Final)
- Merangkumi kesemua sumber V1-V6 + rujukan lengkap llama-quantize, git-worktree/reflog,
  MDN Subgrid/:has(), cProfile, unicodedata, dan BM25Okapi.
- Pembersihan URL ketat & penapis Bahasa Inggeris sahaja.
- Melangkau fail sedia ada yang sah ([CACHED]) & membina semula SQLite FTS5.
"""
import asyncio
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from urllib.parse import urldefrag, urljoin, urlparse

import httpx

DOCS_DIR = Path(__file__).resolve().parent
SOURCES_DIR = DOCS_DIR / "sources"
if str(DOCS_DIR) not in sys.path:
    sys.path.insert(0, str(DOCS_DIR))

from build_docs_index import build_index

MAX_LINKS_PER_LLMS_TXT = 80
MAX_TOTAL_SOURCES_BYTES = 320 * 1024 * 1024  # Had selamat ~320 MB

NON_ENGLISH_SEGMENTS = {
    "zh", "zh-cn", "zh-tw", "zh-hans", "zh-hant",
    "ko", "kr", "ja", "jp", "es", "fr", "de", "ru", "pt", "it", "vi", "th", "ar", "hi",
}

NON_LATIN_SCRIPT_RE = re.compile(
    r"[\u4e00-\u9fff\u3400-\u4dbf\uac00-\ud7af\u1100-\u11ff\u3040-\u30ff\u0400-\u04ff\u0600-\u06ff]"
)

LLMS_TXT_LINK_RE = re.compile(r"""(?:\]\(\vert{}href=["']\vert{}(?<![a-zA-Z0-9_/-]))((?:https?://\vert{}/)[^\s\)\]\>"'#`]+)""")

CURATED_SOURCES: Dict[str, List[str]] = {
    "LLMS_Full_Bundles": [
        "https://supabase.com/llms-full.txt",
        "https://developers.cloudflare.com/workers/llms-full.txt",
        "https://svelte.dev/llms-full.txt",
    ],
    "Network_WebSockets_Security": [
        "https://websockets.readthedocs.io/",
        "https://websockets.readthedocs.io/en/stable/intro/index.html",
        "https://fastapi.tiangolo.com/advanced/websockets/",
        "https://websocket.org/guides/frameworks/fastapi/",
        "https://docs.authlib.org/en/v1.2.0/client/oauth2.html",
        "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy",
    ],
    "Documents_PDF_Office_Pandoc": [
        "https://pymupdf.readthedocs.io/",
        "https://github.com/pymupdf/pymupdf",
        "https://github.com/jsvine/pdfplumber",
        "https://python-docx.readthedocs.io/",
        "https://openpyxl.readthedocs.io/",
        "https://pandoc.org/MANUAL.html",
    ],
    "WSL2_Hardware_Systemd_NVENC": [
        "https://learn.microsoft.com/en-us/windows/dev-environment/wsl-interop",
        "https://learn.microsoft.com/en-us/windows/wsl/filesystems",
        "https://learn.microsoft.com/en-us/powershell/module/cimcmdlets/get-ciminstance?view=powershell-7.6",
        "https://learn.microsoft.com/en-us/powershell/scripting/samples/getting-wmi-objects--get-ciminstance-?view=powershell-7.6",
        "https://docs.python.org/3/library/winreg.html",
        "https://www.freedesktop.org/software/systemd/man/247/journalctl.html",
        "https://trac.ffmpeg.org/wiki/HWAccelIntro",
    ],
    "AI_Inference_Hybrid_Search": [
        "https://sbert.net/",
        "https://onnxruntime.ai/docs/execution-providers/",
        "https://fs-eire.github.io/onnxruntime/docs/build/eps.html",
        "https://docs.nvidia.com/deploy/nvidia-smi/index.html",
        "https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md",
        "https://github.com/ggml-org/llama.cpp/blob/master/examples/speculative/README.md",
        "https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md",
        "https://github.com/dorianbrown/rank_bm25/blob/master/README.md",
    ],
    "Windows_PowerShell_Batch": [
        "https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-7.6",
        "https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/select-string?view=powershell-7.6",
        "https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands",
        "https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/call",
    ],
    "ImageGen_SDCPP_Rembg": [
        "https://github.com/leejet/stable-diffusion.cpp",
        "https://github.com/leejet/stable-diffusion.cpp/blob/master/README.md",
        "https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/flux.md",
        "https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/models/flux2.md",
        "https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/guides/edit.md",
        "https://github.com/danielgatis/rembg/blob/main/README.md",
    ],
    "LLM_LlamaCpp_GGUF_HF": [
        "https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md",
        "https://huggingface.co/docs/transformers/quantization/gguf",
        "https://huggingface.co/docs/huggingface_hub/guides/download",
        "https://huggingface.co/docs/huggingface_hub/package_reference/file_download",
        "https://pypi.org/project/huggingface-hub/",
        "https://jinja.palletsprojects.com/en/stable/templates/",
        "https://jinja.palletsprojects.com/",
        "https://github.com/ollama/ollama/blob/main/docs/api.md",
        "https://github.com/lloydchang/ollama-ollama/blob/main/docs/modelfile.md",
        "https://github.com/ollama/ollama/blob/main/docs/README.md",
        "https://hex.pm/packages/llama_cpp_ex/0.8.11/files/README.md",
    ],
    "Cloud_HF_Spaces_Gradio": [
        "https://huggingface.co/docs/hub/spaces-sdks-docker",
        "https://huggingface.co/docs/hub/spaces-config-reference",
        "https://gradio.app/guides/quickstart",
        "https://gradio.app/docs",
    ],
    "Social_Auth_ATProto_JWT": [
        "https://atproto.blue/",
        "https://atproto.blue/getting-started/quickstart/",
        "https://pyjwt.readthedocs.io/",
    ],
    "Computer_Vision_ONNX_OCR": [
        "https://onnxruntime.ai/docs/api/python/index.html",
        "https://pillow.readthedocs.io/",
        "https://realpython.com/image-processing-with-the-python-pillow-library/",
        "https://docs.opencv.org/4.5.4/d1/d79/group__photo__denoise.html",
        "https://forum.opencv.org/t/opencv-python-api-docs/17519",
        "https://numpy.org/doc/stable/",
        "https://numpy.org/doc/",
        "https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan",
        "https://github.com/tesseract-ocr/tessdoc",
        "https://github.com/PADDLEPADDLE/PADDLEOCR",
        "https://github.com/jaidedai/easyocr",
        "https://www.jaided.ai/easyocr/install/",
    ],
    "Audio_STT_TTS_FFmpeg": [
        "https://ffmpeg.org/ffmpeg.html",
        "https://librosa.org/doc/0.11.0/generated/librosa.load.html",
        "https://github.com/SYSTRAN/faster-whisper",
        "https://raw.githubusercontent.com/SYSTRAN/faster-whisper/master/README.md",
        "https://github.com/ggml-org/whisper.cpp",
        "https://github.com/OHF-voice/piper1-gpl",
        "https://github.com/hexgrad/kokoro",
        "https://huggingface.co/hexgrad/Kokoro-82M",
        "https://github.com/rany2/edge-tts",
        "https://elevenlabs.io/docs/llms.txt",
    ],
    "Web_Scraping_Stealth": [
        "https://playwright.dev/python/docs/api/class-playwright",
        "https://crawlee.dev/python/docs/0.6/examples/playwright-crawler-with-camoufox",
        "https://github.com/feder-cr/invisible_playwright/wiki/vs-curl-cffi",
        "https://trafilatura.readthedocs.io/",
    ],
    "FastAPI_Backend": [
        "https://github.com/fastapi/fastapi",
        "https://fastapi.tiangolo.com/tutorial/",
        "https://fastapi.tiangolo.com/tutorial/body/",
        "https://fastapi.tiangolo.com/tutorial/dependencies/",
        "https://github.com/fastapi/fastapi/blob/master/docs/en/docs/tutorial/dependencies/index.md",
        "https://fastapi.tiangolo.com/advanced/lifespan/",
        "https://fastapi.tiangolo.com/advanced/stream-data/",
        "https://fastapi.tiangolo.com/deployment/server-workers/",
        "https://fastapi.tiangolo.com/reference/fastapi/",
        "https://github.com/encode/uvicorn/blob/master/docs/settings.md",
        "https://realpython.com/build-a-python-url-shortener-with-fastapi/",
        "https://dev.to/fonyuygita/building-a-production-ready-medical-ai-assistant-with-python-fastapi-tavili-gemini-langchain-5693",
        "https://docsearch.algolia.com/mcp/docs/repo/fastapi/fastapi",
        "https://tenacity.readthedocs.io/",
        "https://rich.readthedocs.io/",
        "https://rich.readthedocs.io/en/latest/introduction.html",
        "https://typer.tiangolo.com/",
    ],
    "Pydantic_HTTPX_UV": [
        "https://pydantic.dev/docs/llms.txt",
        "https://docs.astral.sh/uv/llms.txt",
        "https://llmstxt.org/",
        "https://www.mintlify.com/blog/real-llms-txt-examples",
        "https://github.com/pydantic/pydantic/blob/main/docs/concepts/models.md",
        "https://github.com/pydantic/pydantic/blob/main/docs/concepts/fields.md",
        "https://pydantic.dev/docs/validation/dev/concepts/models/",
        "https://pydantic.dev/docs/validation/dev/api/pydantic/base_model/",
        "https://pydantic.dev/docs/validation/2.7/concepts/pydantic_settings/",
        "https://raw.githubusercontent.com/pydantic/pydantic-ai/main/docs/deferred-tools.md",
        "https://raw.githubusercontent.com/pydantic/pydantic-ai/main/AGENTS.md",
        "https://github.com/encode/httpx",
        "https://raw.githubusercontent.com/encode/httpx/b5addb64f0161ff6bfe94c124ef76f6a1fba5254/README.md",
        "https://github.com/encode/httpx/blob/master/docs/api.md",
        "https://raw.githubusercontent.com/encode/httpx/0.28.0/docs/api.md",
        "https://www.python-httpx.org/async/",
        "https://github.com/encode/requests-async/blob/master/README.md",
    ],
    "Cloudflare_Edge_R2": [
        "https://developers.cloudflare.com/r2/llms.txt",
        "https://developers.cloudflare.com/workers-ai/llms.txt",
        "https://developers.cloudflare.com/workers/llms.txt",
        "https://developers.cloudflare.com/d1/llms.txt",
        "https://developers.cloudflare.com/kv/llms.txt",
        "https://developers.cloudflare.com/agents/llms.txt",
        "https://developers.cloudflare.com/style-guide/how-we-docs/ai-consumability/",
        "https://developers.cloudflare.com/agent-setup/claude-code/",
        "https://developers.cloudflare.com/r2/",
        "https://developers.cloudflare.com/r2/api/workers/",
        "https://developers.cloudflare.com/workers/runtime-apis/",
        "https://developers.cloudflare.com/workers/wrangler/api/",
        "https://developers.cloudflare.com/workers-ai/get-started/rest-api/",
        "https://www.backblaze.com/apidocs/introduction-to-the-s3-compatible-api",
        "https://docs.aws.amazon.com/boto3/latest/reference/services/s3.html",
    ],
    "Agent_Frameworks_AI": [
        "https://langchain-ai.github.io/langgraph/llms.txt",
        "https://langchain-ai.github.io/langgraphjs/llms.txt",
        "https://docs.crewai.com/llms.txt",
        "https://mastra.ai/llms.txt",
        "https://docs.fireworks.ai/llms.txt",
        "https://docs.langchain.com/",
        "https://docs.langchain.com/oss/python/integrations/providers/huggingface",
        "https://github.com/CartographAI/atlas-docs-mcp",
    ],
    "Modern_Web_JS_Runners": [
        "https://bun.sh/llms.txt",
        "https://hono.dev/llms.txt",
        "https://orm.drizzle.team/llms.txt",
        "https://svelte.dev/llms.txt",
        "https://trigger.dev/docs/llms.txt",
    ],
    "Cloud_DB_DuckDB_LanceDB": [
        "https://supabase.com/docs/guides/storage",
        "https://supabase.com/docs/guides/functions",
        "https://supabase.com/docs/guides/functions/auth",
        "https://supabase.com/docs/guides/functions/ai-models",
        "https://supabase.com/docs/reference/javascript/v1",
        "https://redis.io/docs/latest/develop/data-types/",
        "https://redis.io/docs/latest/develop/clients/redis-py/",
        "https://docs.turso.tech/sdk/python/quickstart",
        "https://www.postgresql.org/docs/current/indexes.html",
        "https://duckdb.org/docs/2.0/",
        "https://duckdb.org/docs/2.0/core_extensions/httpfs/s3api",
        "https://docs.lancedb.com/enterprise/v1-16-1/integrations/data/duckdb",
    ],
    "SQLite_Database": [
        "https://www.sqlite.org/fts5.html",
        "https://www.sqlite.org/wal.html",
        "https://www.sqlite.org/pragma.html",
    ],
    "Python_Stdlib_Diagnostics_Data": [
        "https://docs.python.org/3/library/ast.html",
        "https://docs.python.org/3/library/inspect.html",
        "https://docs.python.org/3/library/profile.html",
        "https://docs.python.org/3/library/tracemalloc.html",
        "https://www.red-gate.com/simple-talk/development/python/memory-profiling-in-python-with-tracemalloc/",
        "https://docs.python.org/3/library/unicodedata.html",
        "https://rapidfuzz.github.io/RapidFuzz/",
        "https://charset-normalizer.readthedocs.io/",
        "https://docs.python.org/3/library/re.html",
        "https://docs.python.org/3/library/json.html",
        "https://docs.python.org/3/library/logging.html",
        "https://docs.python.org/3/library/shutil.html",
        "https://docs.python.org/3/library/hashlib.html",
        "https://docs.python.org/3/library/sqlite3.html",
        "https://docs.python.org/3/library/dataclasses.html",
        "https://docs.python.org/3/library/urllib.html",
        "https://docs.python.org/3/library/urllib.request.html",
        "https://docs.python.org/3/library/urllib.error.html",
        "https://docs.python.org/3/library/asyncio.html",
        "https://docs.python.org/3/library/asyncio-task.html",
        "https://docs.python.org/3/library/asyncio-subprocess.html",
        "https://docs.python.org/3/library/subprocess.html",
        "https://docs.python.org/3/library/pathlib.html",
        "https://docs.python.org/3/library/os.path.html",
        "https://psutil.readthedocs.io/",
        "https://python-watchdog.readthedocs.io/",
        "https://cython.readthedocs.io/",
    ],
    "Compile_Security_Android_Cpp_CSharp": [
        "https://nuitka.net/user-documentation/",
        "https://cryptography.io/en/stable/",
        "https://github.com/openatx/uiautomator2",
        "https://github.com/openatx/uiautomator2/blob/master/DEVELOP.md",
        "https://appium.github.io/appium.io/docs/en/drivers/android-uiautomator2/",
        "https://learn.microsoft.com/en-us/cpp/?view=msvc-180",
        "https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/",
        "https://learn.microsoft.com/llms.txt",
    ],
    "Web_Frontend_TS_MDN": [
        "https://nodejs.org/api/test.html",
        "https://nodejs.org/learn/test-runner/introduction",
        "https://www.typescriptlang.org/docs/",
        "https://www.typescriptlang.org/docs/handbook/intro.html",
        "https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/Reference",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout/Basic_concepts_of_flexbox",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Basic_concepts",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries",
        "https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:has",
        "https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API",
        "https://developer.mozilla.org/en-US/docs/Web/API/CacheStorage",
        "https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API",
        "https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers",
        "https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API",
        "https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel",
        "https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API",
        "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch",
        "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API",
        "https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch",
        "https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events",
        "https://developer.mozilla.org/en-US/docs/Web/API/EventSource",
        "https://developer.mozilla.org/en-US/docs/Web/API/Streams_API",
        "https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Using_readable_streams",
        "https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream",
        "https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream",
        "https://developer.mozilla.org/en-US/docs/Web/API/TextDecoderStream/TextDecoderStream",
        "https://github.com/mdn/content/blob/main/files/en-us/web/api/textdecoderstream/textdecoderstream/index.md",
        "https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API",
        "https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB",
        "https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial",
        "https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D",
        "https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API",
        "https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog",
        "https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/show",
    ],
    "DevOps_Docker_Caddy_Testing": [
        "https://docs.docker.com/reference/compose-file/",
        "https://docs.docker.com/compose/intro/compose-application-model/",
        "https://docs.docker.com/compose/gettingstarted/",
        "https://caddyserver.com/docs/quick-starts/reverse-proxy",
        "https://caddyserver.com/docs/caddyfile/directives/reverse_proxy",
        "https://docs.pytest.org/",
        "https://ast-grep.github.io/llms.txt",
    ],
    "Linux_Git_Vercel_CICD": [
        "https://vercel.com/docs/cli",
        "https://vercel.com/docs/project-configuration/vercel-json",
        "https://vercel.com/academy/agent-friendly-apis/add-llms-txt",
        "https://docs.github.com/actions/guides/creating-postgresql-service-containers",
        "https://cheatsheets.jiapan.me/bash",
        "https://git-scm.com/docs",
        "https://git-scm.com/docs/git",
        "https://git-scm.com/docs/git-bisect",
        "https://git-scm.com/docs/git-worktree",
        "https://git-scm.com/docs/git-reflog",
        "https://github.com/rstacruz/cheatsheets/blob/master/git-branch.md",
    ],
}


def sanitize_url(raw_url: str) -> str:
    cleaned = raw_url.strip().rstrip("`.,);]")
    cleaned, _ = urldefrag(cleaned)
    return cleaned.strip().rstrip("`.,);]")


class StructuredHtmlToMarkdown(HTMLParser):
    """Penukar HTML dokumentasi kepada Markdown bersih tanpa kebergantungan luar."""

    SKIP_TAGS = {"script", "style", "nav", "header", "footer", "aside", "noscript", "svg", "form", "button"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_lang: str = ""
        self.skip_depth: int = 0
        self.in_pre: bool = False
        self.in_code: bool = False
        self.heading_level: int = 0
        self.in_table_cell: bool = False
        self.parts: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t == "html" and attr_map.get("lang"):
            self.html_lang = attr_map["lang"].strip().lower()

        if t in self.SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return

        if t in ("h1", "h2", "h3", "h4"):
            self.heading_level = int(t[1])
            hashes = "#" * min(3, self.heading_level)
            self.parts.append(f"\n\n{hashes} ")
        elif t == "pre":
            self.in_pre = True
            self.parts.append("\n\n```\n")
        elif t == "code":
            self.in_code = True
            if not self.in_pre:
                self.parts.append("`")
        elif t in ("p", "div", "section", "article", "blockquote"):
            if not self.in_pre:
                self.parts.append("\n\n")
        elif t == "br":
            self.parts.append("\n")
        elif t == "li":
            self.parts.append("\n- ")
        elif t == "tr":
            self.parts.append("\n| ")
        elif t in ("td", "th"):
            self.in_table_cell = True

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self.SKIP_TAGS:
            if self.skip_depth > 0:
                self.skip_depth -= 1
            return
        if self.skip_depth > 0:
            return

        if t in ("h1", "h2", "h3", "h4"):
            self.heading_level = 0
            self.parts.append("\n")
        elif t == "pre":
            self.in_pre = False
            self.parts.append("\n```\n\n")
        elif t == "code":
            if not self.in_pre and self.in_code:
                self.parts.append("`")
            self.in_code = False
        elif t in ("td", "th") and self.in_table_cell:
            self.in_table_cell = False
            self.parts.append(" | ")

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        if self.in_pre:
            self.parts.append(data)
            return
        cleaned = re.sub(r"\s+", " ", data)
        if self.heading_level > 0:
            cleaned = cleaned.replace("¶", "").replace("#", "")
        self.parts.append(cleaned)

    def get_markdown(self) -> str:
        raw = "".join(self.parts)
        raw = html.unescape(raw)
        lines = [ln.rstrip() for ln in raw.splitlines()]
        out_lines: List[str] = []
        for ln in lines:
            if ln.strip() == "|":
                continue
            out_lines.append(ln)
        text = "\n".join(out_lines)
        text = re.sub(r"\n{3,}", "\n\n", text).strip()
        return text


def is_non_english_url(url: str) -> bool:
    parsed = urlparse(url)
    segs = [s.lower() for s in parsed.path.split("/") if s]
    return any(seg in NON_ENGLISH_SEGMENTS for seg in segs)


def resolve_fetch_candidates(url: str) -> List[str]:
    clean_url = sanitize_url(url)
    parsed = urlparse(clean_url)
    host = parsed.netloc.lower()

    if host == "github.com":
        parts = [p for p in parsed.path.split("/") if p]
        if len(parts) == 2:
            owner, repo = parts
            return [
                f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.md",
                f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.md",
            ]
        if len(parts) >= 5 and parts[2] == "blob":
            owner, repo, _, branch = parts[:4]
            subpath = "/".join(parts[4:])
            return [f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{subpath}"]

    if host == "supabase.com" and parsed.path.startswith("/docs/") and not parsed.path.endswith(".md"):
        trimmed = clean_url.rstrip("/")
        return [f"{trimmed}.md", clean_url]

    return [clean_url]


def check_english_content(text: str, html_lang: str = "") -> Tuple[bool, str]:
    if html_lang and not html_lang.startswith("en"):
        return False, f"html lang='{html_lang}'"

    sample = text[:80000]
    prose_only = re.sub(r"```[\s\S]*?```", " ", sample)
    letters = re.findall(r"[^\W\d_]", prose_only, flags=re.UNICODE)
    if not letters:
        return False, "tiada teks huruf dikesan"

    non_latin_hits = len(NON_LATIN_SCRIPT_RE.findall(prose_only))
    ratio = non_latin_hits / max(1, len(letters))
    if ratio > 0.05:
        return False, f"aksara bukan Inggeris ({ratio:.1%})"
    return True, "en"


def url_to_safe_filename(url: str) -> str:
    clean_url = sanitize_url(url)
    parsed = urlparse(clean_url)
    host = re.sub(r"^www\.", "", parsed.netloc.lower())
    host_slug = re.sub(r"[^a-z0-9]+", "_", host).strip("_")
    path_slug = re.sub(r"[^a-zA-Z0-9]+", "_", parsed.path).strip("_")
    stem = f"{host_slug}_{path_slug}" if path_slug else host_slug
    stem = re.sub(r"_+(md|html|htm|txt|rst)$", "", stem, flags=re.IGNORECASE)
    return f"{stem[:95]}.md"


def current_sources_bytes() -> int:
    if not SOURCES_DIR.exists():
        return 0
    return sum(p.stat().st_size for p in SOURCES_DIR.rglob("*") if p.is_file())


async def expand_llms_txt_links(
    client: httpx.AsyncClient,
    sem: asyncio.Semaphore,
    category: str,
    llms_url: str,
) -> List[Tuple[str, str]]:
    """Muat turun fail llms.txt dan ekstrak pautan .md atau laluan dokumentasi pada domain sama."""
    extracted: List[Tuple[str, str]] = []
    base_parsed = urlparse(llms_url)
    base_host = base_parsed.netloc.lower()
    skip_exts = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico", ".zip", ".tar", ".gz", ".pdf", ".css", ".js")

    async with sem:
        try:
            resp = await client.get(llms_url)
            if resp.status_code != 200:
                print(f"  [LLMS_TXT GAGAL] {llms_url} -> HTTP {resp.status_code}")
                return extracted
            raw_txt = resp.text
            matches = LLMS_TXT_LINK_RE.findall(raw_txt)
            seen_local: Set[str] = set()
            for m in matches:
                cleaned_m = m.strip().rstrip("`.,);]")
                abs_url = sanitize_url(urljoin(llms_url, cleaned_m))
                p = urlparse(abs_url)
                if p.scheme not in ("http", "https"):
                    continue
                if any(p.path.lower().endswith(ext) for ext in skip_exts):
                    continue
                is_md = p.path.lower().endswith(".md")
                is_same_host_doc = (
                    p.netloc.lower() == base_host
                    and len(p.path.strip("/")) > 2
                    and not p.path.endswith("/llms.txt")
                )
                if not (is_md or is_same_host_doc):
                    continue

                key = abs_url.rstrip("/")
                if key in seen_local or key == llms_url.rstrip("/") or is_non_english_url(abs_url):
                    continue
                seen_local.add(key)
                extracted.append((category, abs_url))
                if len(extracted) >= MAX_LINKS_PER_LLMS_TXT:
                    break
            print(f"  [LLMS_TXT] {llms_url} -> {len(extracted)} pautan dokumentasi ditemui")
        except Exception as exc:
            print(f"  [LLMS_TXT RALAT] {llms_url} -> {exc}")
    return extracted


async def fetch_and_save_one(
    client: httpx.AsyncClient,
    sem: asyncio.Semaphore,
    category: str,
    url: str,
    budget_state: Dict[str, int],
) -> Tuple[str, str, str]:
    url = sanitize_url(url)
    if is_non_english_url(url):
        return ("TOLAK_BAHASA", url, "laluan URL bahasa bukan Inggeris")

    cat_dir = SOURCES_DIR / category
    fname = url_to_safe_filename(url)
    out_file = cat_dir / fname

    existing_anywhere = next((p for p in SOURCES_DIR.rglob(fname) if p.is_file() and p.stat().st_size > 300), None)
    if existing_anywhere is not None:
        kb = round(existing_anywhere.stat().st_size / 1024, 1)
        return ("CACHED", url, f"{existing_anywhere.relative_to(SOURCES_DIR)} ({kb} KB)")

    if budget_state["bytes"] >= MAX_TOTAL_SOURCES_BYTES:
        return ("HAD_SAIZ", url, "mencapai had selamat 320 MB")

    candidates = resolve_fetch_candidates(url)
    async with sem:
        last_err = "gagal sambungan"
        for target in candidates:
            target = sanitize_url(target)
            req_headers = {}
            if "developers.cloudflare.com" in target:
                req_headers["Accept"] = "text/markdown, text/plain;q=0.9, text/html;q=0.8"

            for _attempt in range(2):
                try:
                    resp = await client.get(target, headers=req_headers)
                    if resp.status_code != 200:
                        last_err = f"HTTP {resp.status_code}"
                        continue

                    ctype = resp.headers.get("content-type", "").lower()
                    body = resp.text
                    html_lang = ""

                    if "text/markdown" in ctype or target.endswith((".md", ".txt", ".rst")):
                        md_text = body.strip()
                    elif "text/html" in ctype or "<html" in body[:500].lower():
                        parser = StructuredHtmlToMarkdown()
                        parser.feed(body)
                        html_lang = parser.html_lang
                        md_text = parser.get_markdown()
                    else:
                        md_text = body.strip()

                    is_en, lang_note = check_english_content(md_text, html_lang)
                    if not is_en:
                        return ("TOLAK_BAHASA", url, lang_note)

                    if len(md_text) < 250:
                        return ("LANGKAU_MINIMA", url, f"kandungan terlalu pendek ({len(md_text)} aksara)")

                    cat_dir.mkdir(parents=True, exist_ok=True)
                    header = (
                        f"# Reference: {fname[:-3]}\n"
                        f"> Source: {url} | Category: {category}\n\n"
                    )
                    full_payload = header + md_text + "\n"
                    out_file.write_text(full_payload, encoding="utf-8")
                    written = out_file.stat().st_size
                    budget_state["bytes"] += written
                    kb = round(written / 1024, 1)
                    return ("OK", url, f"{category}/{fname} ({kb} KB)")
                except Exception as exc:
                    last_err = str(exc)
        return ("GAGAL", url, last_err)


async def main() -> None:
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AI-Pocket-Lab-DocsFetcher/6.0"}
    sem = asyncio.Semaphore(10)

    seen_urls: Set[str] = set()
    jobs: List[Tuple[str, str]] = []
    llms_feeds: List[Tuple[str, str]] = []

    for cat, urls in CURATED_SOURCES.items():
        for raw_u in urls:
            norm = sanitize_url(raw_u)
            norm_key = norm.rstrip("/")
            if not norm_key or norm_key in seen_urls:
                continue
            seen_urls.add(norm_key)
            jobs.append((cat, norm))
            if norm_key.endswith("/llms.txt"):
                llms_feeds.append((cat, norm))

    async with httpx.AsyncClient(timeout=30.0, follow_redirects=True, headers=headers) as client:
        if llms_feeds:
            print(f"Mengimbas {len(llms_feeds)} indeks llms.txt untuk pautan dokumentasi tambahan...")
            expanded_groups = await asyncio.gather(
                *(expand_llms_txt_links(client, sem, cat, u) for cat, u in llms_feeds)
            )
            for grp in expanded_groups:
                for cat, doc_u in grp:
                    clean_doc = sanitize_url(doc_u)
                    k = clean_doc.rstrip("/")
                    if k and k not in seen_urls:
                        seen_urls.add(k)
                        jobs.append((cat, clean_doc))

        budget_state = {"bytes": current_sources_bytes()}
        print(f"Memulakan pemprosesan pintar untuk {len(jobs)} pautan unik (V6 Final: English-only)...")
        tasks = [fetch_and_save_one(client, sem, cat, u, budget_state) for cat, u in jobs]
        results = await asyncio.gather(*tasks)

    ok_list = [r for r in results if r[0] == "OK"]
    cached_list = [r for r in results if r[0] == "CACHED"]
    rej_lang = [r for r in results if r[0] == "TOLAK_BAHASA"]
    skip_min = [r for r in results if r[0] == "LANGKAU_MINIMA"]
    cap_list = [r for r in results if r[0] == "HAD_SAIZ"]
    fail_list = [r for r in results if r[0] == "GAGAL"]

    total_mb = round(current_sources_bytes() / (1024 * 1024), 2)
    print("\n=== LAPORAN MUAT TURUN DOKUMENTASI LUAR TALIAN (V6 FINAL) ===")
    print(f"[OK] Fail baharu dimuat turun     : {len(ok_list)} fail")
    print(f"[CACHED] Fail sedia ada dikekal  : {len(cached_list)} fail")
    print(f"[SAIZ] Jumlah sumber di disk     : {total_mb} MB")
    for _, u, detail in ok_list[:65]:
        print(f"  + {detail}")
    if len(ok_list) > 65:
        print(f"  ... dan {len(ok_list) - 65} fail baharu lain!")

    if rej_lang:
        print(f"\n[TOLAK_BAHASA] Digugurkan (Bukan English) : {len(rej_lang)} pautan")
    if skip_min:
        print(f"[LANGKAU_MINIMA] Halaman kosong / login JS : {len(skip_min)} pautan")
    if cap_list:
        print(f"[HAD_SAIZ] Dihentikan pada had 320 MB      : {len(cap_list)} pautan")
    if fail_list:
        print(f"[GAGAL] Tidak dapat dicapai              : {len(fail_list)} pautan")
        for _, u, reason in fail_list[:15]:
            print(f"  ! {u} -> {reason}")

    print("\nMembina semula pangkalan data SQLite FTS5 (detail=column + Chunk ~1800 aksara)...")
    build_index()


if __name__ == "__main__":
    asyncio.run(main())
