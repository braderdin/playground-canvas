#!/usr/bin/env python3
"""Penjana indeks dokumentasi offline berasaskan Context7 MCP (Fasa Awal <= 50 MB).

Ciri utama:
- Memetakan kesemua 25 kategori daripada fetch_offline_docs.py ke kamus kekal CONTEXT7_TOPICS.
- Menggunakan kunci MCP_CONTEXT7_UPSTASH daripada .env.local (pilihan; tidak pernah mencetak kunci).
- Menyimpan teks penuh respons query-docs (tidak dihadkan kepada 4,000 aksara).
- Mengekalkan skema SQLite FTS5 `docs_fts` yang serasi 100% dengan web_tool.py.
- Menambah jadual `docs_meta` untuk pemangkasan LRU dengan had keras 300 MB (sasaran awal <= 50 MB).
- Membina ke `docs_index.sqlite.tmp` dahulu; tidak memadam fail lama tanpa arahan `--promote`.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
import time
from pathlib import Path
from typing import Any, Optional

import httpx

BASE_DIR = Path(__file__).resolve().parent
REPO_ROOT = BASE_DIR.parent.parent
ENV_LOCAL_PATH = REPO_ROOT / ".env.local"

CONTEXT7_URL = "https://mcp.context7.com/mcp"
CHUNK_SIZE = 1800
DEFAULT_TARGET_MB = 50.0
DEFAULT_MAX_MB = 300.0
DEFAULT_TIMEOUT = 45.0

CACHE_DIR = BASE_DIR / "sources"
TEMP_DB_PATH = BASE_DIR / "docs_index.sqlite.tmp"
PROD_DB_PATH = BASE_DIR / "docs_index.sqlite"

# ---------------------------------------------------------------------------
# Kamus Kekal: 25 Kategori Utama (selaras dengan fetch_offline_docs.py V6)
# Format: "Kategori": [("nama_library_context7", ["subtopik 1", "subtopik 2", ...]), ...]
# Tambah kata kunci baharu di sini dan jalankan semula skrip; item sedia ada akan dilangkau.
# ---------------------------------------------------------------------------
CONTEXT7_TOPICS: dict[str, list[tuple[str, list[str]]]] = {
    "LLMS_Full_Bundles": [
        ("fastapi", ["overview tutorial quickstart"]),
        ("pydantic", ["overview v2 migration guide"]),
        ("httpx", ["overview quickstart async client"]),
    ],
    "Network_WebSockets_Security": [
        ("websockets", ["asyncio server client reconnect", "headers subprotocols ping pong"]),
        ("cryptography", ["fernet symmetric encryption hmac sha256", "rsa ed25519 signing"]),
        ("openssl", ["tls certificate verification command line"]),
    ],
    "Documents_PDF_Office_Pandoc": [
        ("pypdf", ["extract text merge split pdf pages", "metadata bookmarks annotations"]),
        ("python-docx", ["create read edit paragraphs tables docx"]),
        ("openpyxl", ["read write worksheets cells styles xlsx"]),
        ("pandoc", ["convert markdown docx pdf html options"]),
    ],
    "WSL2_Hardware_Systemd_NVENC": [
        ("wsl", ["wsl2 configuration wslconfig mount drvfs usb", "systemd networking interop"]),
        ("systemd", ["service unit file timer journalctl"]),
    ],
    "AI_Inference_Hybrid_Search": [
        ("sentence-transformers", ["embedding encode similarity cosine"]),
        ("faiss", ["indexflatip ivf search save load"]),
        ("rank-bm25", ["bm25okapi tokenize get scores"]),
    ],
    "Windows_PowerShell_Batch": [
        ("powershell", ["cmdlet file operations get-childitem select-string", "json csv error handling try catch"]),
    ],
    "ImageGen_SDCPP_Rembg": [
        ("pillow", ["open resize crop convert save webp png", "draw text filter alpha composite"]),
        ("rembg", ["remove background session cli python"]),
    ],
    "LLM_LlamaCpp_GGUF_HF": [
        ("llama.cpp", ["llama-server flags context ngl threads kv cache", "openai compatible api tool calling"]),
        ("huggingface_hub", ["hf_hub_download snapshot_download gguf"]),
    ],
    "Cloud_HF_Spaces_Gradio": [
        ("gradio", ["blocks interface event handlers file upload", "streaming api client deployment"]),
    ],
    "Social_Auth_ATProto_JWT": [
        ("pyjwt", ["encode decode jwt verify expiration hs256 rs256"]),
        ("authlib", ["oauth2 client token refresh fastapi"]),
        ("atproto", ["client login post feed python"]),
    ],
    "Computer_Vision_ONNX_OCR": [
        ("onnxruntime", ["inference session providers cpu cuda execution", "input output shapes"]),
        ("opencv-python", ["read resize threshold contours ocr preprocessing"]),
        ("rapidocr", ["python inference text detection recognition"]),
    ],
    "Audio_STT_TTS_FFmpeg": [
        ("ffmpeg", ["convert audio video codec bitrate trim", "extract audio loudnorm subtitle"]),
        ("faster-whisper", ["transcribe vad_filter timestamps model size"]),
    ],
    "Web_Scraping_Stealth": [
        ("curl_cffi", ["async session impersonate chrome headers proxy"]),
        ("selectolax", ["lexbor htmlparser css_first css text attributes"]),
        ("beautifulsoup4", ["find find_all css select get_text decompose"]),
        ("playwright", ["python async page goto locator wait_for_selector", "screenshot network intercept"]),
    ],
    "FastAPI_Backend": [
        ("fastapi", ["APIRouter prefix tags dependencies responses", "lifespan events startup shutdown"]),
        ("fastapi", ["StreamingResponse SSE BackgroundTasks UploadFile", "HTTPException middleware CORS"]),
        ("uvicorn", ["run host port workers reload logging"]),
    ],
    "Pydantic_HTTPX_UV": [
        ("pydantic", ["BaseModel Field field_validator model_validator", "model_dump model_validate JSON"]),
        ("pydantic-settings", ["BaseSettings env_file configuration"]),
        ("httpx", ["AsyncClient timeout retry limits streaming", "Client GET POST headers json"]),
        ("uv", ["venv pip install sync lock python version"]),
    ],
    "Cloudflare_Edge_R2": [
        ("cloudflare-workers", ["fetch handler routing kv r2 bindings", "wrangler config env secrets"]),
        ("boto3", ["s3 r2 upload_file download_file presigned url"]),
    ],
    "Agent_Frameworks_AI": [
        ("openai", ["chat completions tool calling streaming base_url", "structured outputs json schema"]),
        ("model-context-protocol", ["streamable http json-rpc initialize tools list call"]),
    ],
    "Modern_Web_JS_Runners": [
        ("nodejs", ["fs path http fetch async await"]),
        ("bun", ["run test build serve sqlite"]),
        ("vite", ["config proxy build env variables"]),
    ],
    "Cloud_DB_DuckDB_LanceDB": [
        ("duckdb", ["connect sql query parquet csv arrow", "python relations dataframes"]),
        ("lancedb", ["connect create_table vector search filter"]),
    ],
    "SQLite_Database": [
        ("sqlite", ["FTS5 virtual table bm25 match tokenize porter", "WAL mode pragma vacuum index"]),
        ("sqlite", ["python sqlite3 row_factory transaction upsert"]),
    ],
    "Python_Stdlib_Diagnostics_Data": [
        ("python", ["pathlib subprocess argparse json asyncio", "logging traceback importlib tempfile"]),
        ("pandas", ["read_csv groupby merge to_json filtering"]),
    ],
    "Compile_Security_Android_Cpp_CSharp": [
        ("nuitka", ["module standalone compile options exclude"]),
        ("cython", ["setup.py pyx pyd compile type annotations"]),
        ("pyinstaller", ["spec onefile onedir add-data hidden-import"]),
    ],
    "Web_Frontend_TS_MDN": [
        ("mdn-web-docs", ["fetch api abortcontroller readable stream sse", "dialog modal details summary"]),
        ("tailwindcss", ["flex grid responsive dark mode spacing"]),
    ],
    "DevOps_Docker_Caddy_Testing": [
        ("docker", ["dockerfile multistage compose volumes healthcheck"]),
        ("caddy", ["Caddyfile reverse_proxy tls static file_server"]),
        ("pytest", ["fixtures parametrize monkeypatch tmp_path asyncio"]),
    ],
    "Linux_Git_Vercel_CICD": [
        ("git", ["branch merge rebase stash log diff cherry-pick"]),
        ("github-actions", ["workflow yaml jobs matrix cache artifacts"]),
        ("vercel", ["vercel.json serverless functions rewrite headers"]),
    ],
}

# ---------------------------------------------------------------------------
# Kata Kunci Tambahan (Digabungkan tanpa memadam CONTEXT7_TOPICS sedia ada)
# ---------------------------------------------------------------------------
CONTEXT7_EXTRA_TOPICS: dict[str, list[tuple[str, list[str]]]] = {
    "LLMS_Full_Bundles": [
        ("starlette", ["overview routing middleware websockets"]),
        ("sqlite", ["overview fts5 json functions"]),
    ],
    "Network_WebSockets_Security": [
        ("websockets", ["ssl tls client server broadcast exception handling"]),
        ("cryptography", ["pbkdf2 scrypt key derivation x509 certificate"]),
        ("paramiko", ["ssh client sftp upload download exec_command"]),
        ("nginx", ["reverse proxy websocket headers ssl rate limit"]),
        ("slowapi", ["Limiter key_func rate limit fastapi"]),
        ("passlib", ["CryptContext bcrypt argon2 hash verify deprecated"]),
        ("urllib3", ["PoolManager Retry Timeout HTTPConnectionPool ssl"]),
        ("dnspython", ["resolver resolve A MX TXT CNAME records"]),
        ("scapy", ["sniff IP TCP UDP DNS packet layers send sr1"]),
        ("asyncssh", ["connect run sftp upload download key auth"]),
    ],
    "Documents_PDF_Office_Pandoc": [
        ("pypdf", ["pdfwriter add page encrypt decrypt rotate watermark"]),
        ("pypdfium2", ["render pdf page to image pillow extract text"]),
        ("reportlab", ["canvas platypus paragraph table styles pdf"]),
        ("markdownify", ["convert html to markdown strip heading style"]),
        ("python-docx", ["styles font color alignment headers footers images"]),
        ("openpyxl", ["formulas charts freeze panes column width number format"]),
    ],
    "WSL2_Hardware_Systemd_NVENC": [
        ("wsl", ["port forwarding mirrored networking memory limits"]),
        ("systemd", ["restart policy environment file socket activation"]),
        ("linux", ["chmod chown lsblk mount umount df du systemd logs"]),
    ],
    "AI_Inference_Hybrid_Search": [
        ("sentence-transformers", ["cross encoder reranker semantic search util"]),
        ("faiss", ["gpu cpu indexivfflat add_with_ids remove_ids"]),
        ("numpy", ["array indexing broadcasting dot linalg norm cosine"]),
        ("scikit-learn", ["tfidfvectorizer cosine_similarity pipeline"]),
        ("tokenizers", ["huggingface bpe encode decode fast tokenizer"]),
    ],
    "Windows_PowerShell_Batch": [
        ("powershell", ["invoke-restmethod invoke-webrequest compress-archive expand-archive"]),
        ("powershell", ["start-process get-process stop-process environment variables path"]),
        ("powershell", ["regex replace split join hashtable pscustomobject"]),
    ],
    "ImageGen_SDCPP_Rembg": [
        ("pillow", ["imageenhance color contrast sharpness brightness exif"]),
        ("pillow", ["bytesio base64 convert rgb rgba transparency"]),
        ("rembg", ["alpha matting bg color onnx session u2net"]),
    ],
    "LLM_LlamaCpp_GGUF_HF": [
        ("llama.cpp", ["sampling temperature top_p top_k repeat_penalty json grammar"]),
        ("llama.cpp", ["speculative decoding draft model embeddings jinja chat template"]),
        ("llama.cpp", ["quantize vulkan cuda flash attention offload layers"]),
        ("huggingface_hub", ["list_repo_files hf_api login upload_file"]),
    ],
    "Cloud_HF_Spaces_Gradio": [
        ("gradio", ["chatbot multimodal messages examples themes css"]),
        ("gradio", ["state timer progress download button queue concurrency"]),
    ],
    "Social_Auth_ATProto_JWT": [
        ("pyjwt", ["jwk rs256 es256 audience issuer decode options"]),
        ("bcrypt", ["hashpw gensalt checkpw password verification"]),
        ("argon2-cffi", ["passwordhasher hash verify needs_rehash"]),
        ("authlib", ["fastapi starlette oauth google login session"]),
    ],
    "Computer_Vision_ONNX_OCR": [
        ("opencv", ["imread resize cvtcolor threshold findcontours boundingrect"]),
        ("opencv", ["gaussianblur canny morphology deskew ocr python"]),
        ("onnxruntime", ["graph optimization session options intra_op inter_op threads"]),
        ("pytesseract", ["image_to_string image_to_data config psm oem"]),
    ],
    "Audio_STT_TTS_FFmpeg": [
        ("ffmpeg", ["concat merge overlay scale crop fps gif webp"]),
        ("ffmpeg", ["nvenc h264 h265 opus wav pcm sample rate channels"]),
        ("faster-whisper", ["batched inference pipeline word timestamps language detection"]),
        ("soundfile", ["read write audio numpy float32 sample rate"]),
    ],
    "Web_Scraping_Stealth": [
        ("curl_cffi", ["session cookies redirect timeout tls fingerprint ja3"]),
        ("selectolax", ["node html traverse parent child decompose replace_with"]),
        ("beautifulsoup4", ["soupstrainer lxml html.parser attrs string regex"]),
        ("playwright", ["storage_state cookies route abort expect browser context"]),
        ("lxml", ["etree xpath cssselect html clean parse"]),
        ("trafilatura", ["extract fetch_url markdown json metadata"]),
    ],
    "FastAPI_Backend": [
        ("fastapi", ["websocket accept send_text receive_json disconnect"]),
        ("fastapi", ["staticfiles jinja2templates redirectresponse htmlresponse"]),
        ("fastapi", ["query path body cookie header form file annotations"]),
        ("fastapi", ["security oauth2 password bearer depends override testclient"]),
        ("fastapi", ["custom exception handler status codes response_model"]),
        ("uvicorn", ["config server ssl proxy_headers timeout_keep_alive"]),
        ("sqlalchemy", ["select Session declarative_base relationship create_engine"]),
        ("sqlalchemy", ["AsyncSession create_async_engine async_sessionmaker asyncio"]),
        ("alembic", ["init revision autogenerate upgrade downgrade env.py"]),
        ("redis", ["redis-py asyncio get set expire hash pipeline pubsub"]),
        ("apscheduler", ["AsyncIOScheduler BackgroundScheduler cron interval job"]),
        ("flask", ["Blueprint app factory request jsonify errorhandler cli"]),
        ("django", ["models queryset views urls migrations settings"]),
        ("litestar", ["get post Controller dependencies guards OpenAPI"]),
        ("strawberry-graphql", ["type Query Mutation Schema fastapi integration"]),
        ("arq", ["create_pool WorkerSettings enqueue_job cron async redis"]),
        ("dramatiq", ["actor send broker middleware redis rabbitmq"]),
        ("diskcache", ["Cache Index Deque expire memoize sqlite local cache"]),
        ("cachetools", ["TTLCache LRUCache cached lock thread safe"]),
        ("python-socketio", ["AsyncServer emit on room namespace fastapi"]),
    ],
    "Pydantic_HTTPX_UV": [
        ("pydantic", ["ConfigDict extra forbid strict frozen alias"]),
        ("pydantic", ["TypeAdapter RootModel computed_field model_serializer"]),
        ("pydantic", ["discriminated union Literal Annotated validationerror"]),
        ("httpx", ["event hooks cookies auth multipart files upload"]),
        ("httpx", ["MockTransport AsyncBaseTransport proxy verify ssl"]),
        ("uv", ["uv run uv add uv tool uv python script metadata"]),
        ("requests", ["Session HTTPAdapter Retry timeout stream auth"]),
        ("aiohttp", ["ClientSession async get post timeout ClientTimeout"]),
        ("orjson", ["dumps loads OPT_INDENT_2 OPT_SERIALIZE_NUMPY bytes"]),
        ("msgpack", ["packb unpackb Unpacker streaming binary serialization"]),
    ],
    "Cloudflare_Edge_R2": [
        ("cloudflare-workers", ["d1 database prepare bind batch exec"]),
        ("cloudflare-workers", ["cron triggers scheduled handler cors headers streaming"]),
        ("boto3", ["s3 list_objects_v2 delete_object head_object endpoint_url r2"]),
        ("libsql-client", ["turso python client execute batch sync embedded replica"]),
        ("@libsql/client", ["turso javascript typescript createClient execute batch"]),
        ("turso", ["cli db create shell tokens replica branch group"]),
        ("b2sdk", ["backblaze b2 python sdk authorize_account upload download bucket"]),
        ("aioboto3", ["async s3 r2 b2 upload_fileobj download_fileobj presigned url"]),
        ("minio", ["python client fput_object fget_object presigned_get_object bucket"]),
        ("cloudflare-pages", ["functions _routes.json _headers _redirects wrangler deploy"]),
        ("cloudinary", ["python upload transform url signed delivery optimize"]),
    ],
    "Agent_Frameworks_AI": [
        ("openai", ["embeddings images vision base64 audio error handling"]),
        ("openai", ["asyncopenai streaming chunks tool_calls function arguments"]),
        ("model-context-protocol", ["resources prompts notifications session id error codes"]),
        ("jsonschema", ["validate draft202012validator error messages schema"]),
        ("celery", ["Celery task delay apply_async beat schedule worker"]),
        ("instructor", ["pydantic structured outputs openai patch response_model"]),
        ("jinja2", ["Environment FileSystemLoader Template filters macros"]),
        ("pydantic-ai", ["Agent RunContext tool result_type structured output"]),
        ("structlog", ["configure processors JSONRenderer bind_contextvars logging"]),
        ("sentry-sdk", ["init capture_exception fastapi integrations tracing"]),
        ("marshmallow", ["Schema fields ValidationError load dump nested"]),
    ],
    "Modern_Web_JS_Runners": [
        ("nodejs", ["child_process spawn exec streams buffer crypto"]),
        ("nodejs", ["url path join resolve fs promises mkdir readdir"]),
        ("bun", ["bun shell file api fetch server websocket"]),
        ("vite", ["plugins build lib rollupoptions define import.meta.env"]),
        ("typescript", ["interface type generics utility types tsconfig.json"]),
        ("esbuild", ["build bundle minify external target sourcemap"]),
        ("eslint", ["flat config eslint.config.js rules plugins ignore"]),
        ("prettier", ["prettierrc config format ignore cli integration"]),
        ("htmx", ["hx-get hx-post hx-target hx-swap hx-trigger attributes"]),
        ("alpinejs", ["x-data x-bind x-on x-show x-for x-model store"]),
        ("zod", ["z.object z.string safeParse refine infer typescript schema"]),
        ("marked", ["parse renderer options markdown html javascript"]),
        ("dompurify", ["sanitize allowed tags attributes xss protection"]),
        ("highlight.js", ["highlight highlightAuto registerLanguage theme css"]),
        ("leaflet", ["L.map tileLayer marker popup geojson bounds"]),
        ("sortablejs", ["drag drop list handle onEnd group animation"]),
        ("lucide", ["icons svg createIcons stroke size javascript"]),
        ("three.js", ["scene camera renderer mesh geometry material animation"]),
        ("vitest", ["describe it expect vi.mock vi.fn coverage config"]),
        ("axios", ["create interceptors timeout AbortController retry headers"]),
    ],
    "Cloud_DB_DuckDB_LanceDB": [
        ("duckdb", ["json read_json_auto window functions cte copy export"]),
        ("duckdb", ["create table insert upsert indexes transactions"]),
        ("lancedb", ["fts full text search hybrid rerank update delete merge_insert"]),
        ("polars", ["read_csv DataFrame LazyFrame filter group_by join write_parquet"]),
        ("pyarrow", ["Table parquet read_table write_table schema ipc"]),
        ("chromadb", ["PersistentClient get_or_create_collection add query where"]),
        ("qdrant-client", ["QdrantClient upsert search filter payload collection"]),
        ("supabase-py", ["create_client auth table select insert rls storage realtime"]),
        ("@supabase/supabase-js", ["createClient auth from select rpc storage channel"]),
        ("@upstash/redis", ["rest redis get set hset expire pipeline ratelimit"]),
        ("@upstash/qstash", ["publishJSON schedule verify signature webhook retry"]),
        ("psycopg", ["psycopg3 connect AsyncConnection row_factory pool copy execute"]),
        ("asyncpg", ["create_pool fetch fetchrow execute transaction json"]),
        ("pymongo", ["MongoClient collection find insert_one update_one aggregate index"]),
    ],
    "SQLite_Database": [
        ("sqlite", ["json_extract json_object json_group_array cte window functions"]),
        ("sqlite", ["fts5 snippet highlight rank prefix trigram optimize"]),
        ("sqlite", ["foreign keys pragma busy_timeout backup api trigger"]),
        ("sqlite-utils", ["Database table insert_all upsert enable_fts query"]),
        ("postgresql", ["joins cte window functions indexes explain analyze jsonb"]),
    ],
    "Python_Stdlib_Diagnostics_Data": [
        ("python", ["typing protocol generic optional union literal typeddict"]),
        ("python", ["dataclasses field asdict enum namedtuple"]),
        ("python", ["re regex compile sub findall named groups"]),
        ("python", ["zipfile tarfile shutil tempfile glob fnmatch"]),
        ("python", ["threading lock queue event concurrent.futures threadpoolexecutor"]),
        ("python", ["hashlib hmac secrets base64 urllib.parse"]),
        ("python", ["datetime timezone timedelta functools lru_cache itertools collections"]),
        ("pandas", ["loc iloc apply pivot_table fillna drop_duplicates to_csv"]),
        ("typer", ["app command Option Argument callbacks cli"]),
        ("click", ["group command option argument echo CliRunner"]),
        ("rich", ["Console Table Progress Panel Traceback syntax"]),
        ("loguru", ["logger add rotation retention catch format"]),
        ("python-dotenv", ["load_dotenv dotenv_values find_dotenv env"]),
        ("pyyaml", ["safe_load safe_dump yaml config Loader Dumper"]),
        ("tomlkit", ["parse dumps document table preserving comments toml"]),
        ("tenacity", ["retry stop_after_attempt wait_exponential before_sleep"]),
        ("psutil", ["cpu_percent virtual_memory disk_usage process_iter kill"]),
        ("watchdog", ["Observer FileSystemEventHandler on_modified on_created"]),
        ("tqdm", ["progress bar trange asyncio rich set_postfix"]),
        ("tabulate", ["tablefmt github grid markdown cli formatting"]),
        ("feedparser", ["parse rss atom entries published links"]),
        ("xmltodict", ["parse unparse attributes force_list xml json"]),
        ("charset-normalizer", ["from_bytes from_path detect encoding best"]),
        ("pendulum", ["parse in_timezone duration diff format datetime"]),
    ],
    "Compile_Security_Android_Cpp_CSharp": [
        ("nuitka", ["pyd extension module plugin include package data dir"]),
        ("cython", ["cdef cpdef memoryview nogil pyproject.toml build"]),
        ("pyinstaller", ["collect-all excludes hooks splash runtime hook"]),
        ("cmake", ["add_executable target_link_libraries find_package build type"]),
        ("go", ["goroutines channels context net/http encoding/json error handling"]),
        ("rust", ["ownership borrowing Result Option serde tokio async"]),
        ("c", ["pointers malloc free stdio stdlib gcc Makefile"]),
        ("cppreference", ["stl vector unordered_map unique_ptr shared_ptr raii cpp20"]),
        ("php", ["php8 match typed properties PDO prepared curl json"]),
    ],
    "Web_Frontend_TS_MDN": [
        ("mdn-web-docs", ["dom queryselector createelement classlist event delegation"]),
        ("mdn-web-docs", ["localstorage sessionstorage clipboard formdata history api"]),
        ("mdn-web-docs", ["css grid flexbox custom properties animations media query"]),
        ("mdn-web-docs", ["eventsource websocket web workers blob download"]),
        ("tailwindcss", ["grid flex responsive dark mode transition shadow border"]),
        ("react", ["useState useEffect useRef useMemo useContext custom hooks"]),
        ("nextjs", ["app router route handlers server actions middleware fetch"]),
        ("chart.js", ["line bar pie chart config datasets responsive options"]),
        ("echarts", ["setOption series tooltip xAxis yAxis responsive resize"]),
        ("d3", ["select scaleLinear axisBottom line svg data join"]),
        ("mdn-web-docs", ["html5 semantic elements constraint validation forms pattern"]),
        ("mdn-web-docs", ["aria accessibility roles labels keyboard focus trap"]),
        ("mdn-web-docs", ["web components customElements shadow dom template slot"]),
        ("mdn-web-docs", ["css container queries at-layer cascade specificity"]),
        ("mdn-web-docs", ["css has is where clamp min max fluid typography"]),
        ("mdn-web-docs", ["css transitions keyframes view transitions api"]),
        ("mdn-web-docs", ["css media print page break pagination stylesheet"]),
        ("mdn-web-docs", ["javascript es modules import export promise allsettled async iterator"]),
        ("mdn-web-docs", ["javascript map set weakmap intl datetimeformat numberformat"]),
        ("mdn-web-docs", ["javascript urlsearchparams regexp named capture groups"]),
        ("mdn-web-docs", ["javascript error handling custom error structuredclone"]),
        ("mdn-web-docs", ["indexeddb open objectstore transaction cursor offline"]),
        ("mdn-web-docs", ["intersectionobserver mutationobserver resizeobserver"]),
        ("mdn-web-docs", ["service worker cache api pwa offline fetch event"]),
        ("mdn-web-docs", ["web crypto api subtle digest sha256 aes-gcm hmac"]),
        ("mdn-web-docs", ["canvas 2d context drawimage path text animation frame"]),
        ("mdn-web-docs", ["html drag and drop api datatransfer draggable events"]),
        ("mdn-web-docs", ["broadcastchannel messagechannel cross tab communication"]),
    ],
    "DevOps_Docker_Caddy_Testing": [
        ("docker", ["docker compose networks depends_on env_file restart logging"]),
        ("docker", ["buildx cache mount non-root user entrypoint cmd"]),
        ("caddy", ["handle route header encode gzip basic_auth file_server"]),
        ("pytest", ["mock patch raises capsys caplog markers skip xfail"]),
        ("ruff", ["pyproject.toml lint rules format ignore check fix"]),
        ("mypy", ["pyproject.toml strict mode type checking disallow_untyped_defs"]),
        ("hypothesis", ["given strategies settings property based testing pytest"]),
        ("locust", ["HttpUser task between wait_time headless load test"]),
        ("prometheus-client", ["Counter Gauge Histogram start_http_server metrics"]),
        ("pytest-asyncio", ["mark.asyncio fixture event_loop asyncio_mode"]),
        ("pytest-cov", ["cov-report term-missing branch fail-under pyproject.toml"]),
        ("respx", ["mock route respond httpx async test pytest"]),
        ("faker", ["Faker seed locale provider dummy test data python"]),
    ],
    "Linux_Git_Vercel_CICD": [
        ("git", ["worktree bisect tag reset revert submodule gitignore"]),
        ("git", ["remote fetch pull push conflict resolve reflog"]),
        ("github-actions", ["secrets permissions concurrency artifact upload download release"]),
        ("vercel", ["edge functions cron jobs environment variables cli deploy"]),
        ("bash", ["arrays loops getopts trap set -euo pipefail parameter expansion"]),
        ("jq", ["filter map select keys raw output slurp update json"]),
        ("tmux", ["new-session attach split-window keybindings tmux.conf"]),
        ("terraform", ["provider resource variable output state plan apply"]),
        ("ansible", ["playbook yaml inventory modules tasks handlers templates"]),
        ("openapi", ["openapi 3.1 paths schemas securitySchemes responses"]),
        ("mermaid", ["flowchart sequenceDiagram erDiagram stateDiagram syntax"]),
        ("gh", ["github cli pr issue workflow run secret release api"]),
        ("curl", ["flags headers json retry cookie jar verbose follow redirect"]),
    ],
}

for _cat, _specs in CONTEXT7_EXTRA_TOPICS.items():
    CONTEXT7_TOPICS.setdefault(_cat, []).extend(_specs)

CONTEXT7_EXTRA_TOPICS_2: dict[str, list[tuple[str, list[str]]]] = {
    "Python_Stdlib_Diagnostics_Data": [
        ("psutil", ["virtual_memory cpu_count cpu_percent disk_usage process"]),
        ("loguru", ["logger add rotation retention enqueue backtrace"]),
        ("tenacity", ["retry stop_after_attempt wait_exponential retry_if_exception_type"]),
        ("python-dotenv", ["load_dotenv dotenv_values find_dotenv override"]),
        ("pyyaml", ["safe_load safe_dump yaml config python"]),
        ("polars", ["read_csv read_parquet lazyframe group_by filter select"]),
        ("matplotlib", ["subplots plot bar savefig agg headless dpi"]),
        ("ruff", ["pyproject.toml lint format rules python"]),
        ("mypy", ["strict type checking annotations pyproject.toml"]),
    ],
    "FastAPI_Backend": [
        ("typer", ["command option argument annotated rich cli"]),
        ("rich", ["console table progress panel syntax traceback"]),
        ("click", ["group command option argument prompt confirm"]),
        ("jinja2", ["environment filesystemloader template render filters autoescape"]),
        ("flask", ["blueprint request jsonify stream_with_context"]),
    ],
    "Pydantic_HTTPX_UV": [
        ("requests", ["session httpadapter retry timeout stream headers"]),
        ("aiohttp", ["clientsession async get post websocket timeout"]),
    ],
    "SQLite_Database": [
        ("sqlalchemy", ["2.0 orm sqlite engine session select insert update"]),
    ],
    "Windows_PowerShell_Batch": [
        ("pywin32", ["win32process below_normal_priority_class win32api handles"]),
    ],
    "Web_Frontend_TS_MDN": [
        ("chart.js", ["line bar chart responsive tooltip dataset canvas"]),
        ("echarts", ["option series tooltip grid responsive resize"]),
    ],
    "DevOps_Docker_Caddy_Testing": [
        ("pytest-asyncio", ["pytest.mark.asyncio fixture event_loop"]),
    ],
}

for _cat, _specs in CONTEXT7_EXTRA_TOPICS_2.items():
    CONTEXT7_TOPICS.setdefault(_cat, []).extend(_specs)

CONTEXT7_CORE_LANG_TOPICS: dict[str, list[tuple[str, list[str]]]] = {
    "Core_Python_Logic": [
        ("python", ["tutorial control flow if for while break continue match case"]),
        ("python", ["functions args kwargs lambda decorators closures scope"]),
        ("python", ["list dict set comprehension generators yield iterators"]),
        ("python", ["classes inheritance __init__ dunder methods properties oop"]),
        ("python", ["exceptions try except else finally raise custom exception"]),
        ("python", ["context manager with statement contextlib asynccontextmanager"]),
        ("python", ["data structures list dict deque heap bisect sorting key"]),
    ],
    "Core_HTML_CSS_JS": [
        ("mdn-web-docs", ["html semantic elements forms input validation accessibility"]),
        ("mdn-web-docs", ["html tables buttons details dialog canvas svg attributes"]),
        ("mdn-web-docs", ["css box model display position z-index overflow units"]),
        ("mdn-web-docs", ["css selectors specificity cascade inheritance variables"]),
        ("mdn-web-docs", ["javascript variables scope hoisting closures prototypes this"]),
        ("mdn-web-docs", ["javascript array map filter reduce find sort spread destructuring"]),
        ("mdn-web-docs", ["javascript promises async await try catch error handling fetch"]),
        ("mdn-web-docs", ["javascript es modules import export classes json map set"]),
        ("mdn-web-docs", ["javascript regex date intl numbers math string methods"]),
    ],
    "Core_TypeScript": [
        ("typescript", ["everyday types annotations union literal type inference"]),
        ("typescript", ["narrowing type guards discriminated unions instanceof in"]),
        ("typescript", ["interfaces types extending generics constraints"]),
        ("typescript", ["utility types partial required pick omit record readonly"]),
        ("typescript", ["async promise typing error handling tsconfig strict mode"]),
    ],
    "Core_Other_Languages": [
        ("go", ["goroutines channels select error handling slices maps structs"]),
        ("rust", ["ownership borrowing lifetimes result option match traits"]),
        ("cppreference", ["smart pointers unique_ptr shared_ptr vector map lambdas raii"]),
        ("bash", ["arrays loops conditionals functions parameter expansion quoting"]),
        ("sql", ["select join group by having order by subquery cte case when"]),
        ("php", ["arrays functions oop pdo prepared statements json error handling"]),
        ("java", ["collections streams optional lambda records exception handling"]),
        ("csharp", ["linq async await records pattern matching nullable reference types"]),
    ],
}

for _cat, _specs in CONTEXT7_CORE_LANG_TOPICS.items():
    CONTEXT7_TOPICS.setdefault(_cat, []).extend(_specs)

CONTEXT7_EXTRA_CATEGORIES_25: dict[str, list[tuple[str, list[str]]]] = {
    "Turso_LibSQL_Edge_DB": [
        ("libsql-client", ["embedded replica sync execute batch transaction python"]),
        ("drizzle-orm", ["libsql turso schema select insert migrate typescript"]),
    ],
    "Supabase_BaaS_RLS": [
        ("supabase-py", ["auth rls policy select insert rpc storage realtime"]),
        ("@supabase/supabase-js", ["ssr cookies auth channel broadcast presence"]),
    ],
    "Redis_Upstash_Queues": [
        ("@upstash/redis", ["ratelimit sliding window hset pipeline ttl"]),
        ("@upstash/qstash", ["publishJSON delay cron signature verify retry"]),
        ("rq", ["queue worker enqueue job retry failed registry python"]),
    ],
    "Postgres_MySQL_Mongo_ORM": [
        ("psycopg", ["connection pool dict_row copy async transaction"]),
        ("pymysql", ["connect dictcursor executemany transaction ssl"]),
        ("motor", ["AsyncIOMotorClient find insert update aggregate index"]),
    ],
    "Cloud_Storage_B2_R2_S3": [
        ("b2sdk", ["authorize_account bucket upload_local_file download_file_by_name"]),
        ("aioboto3", ["async session s3 r2 multipart upload presigned url"]),
        ("minio", ["fput_object fget_object list_objects presigned policy"]),
    ],
    "HTML_CSS_Layout_A11y": [
        ("mdn-web-docs", ["css subgrid minmax auto-fit aspect-ratio container queries"]),
        ("mdn-web-docs", ["html forms aria-live tabindex focus-visible accessibility"]),
    ],
    "Vanilla_JS_Browser_APIs": [
        ("mdn-web-docs", ["web workers postmessage offscreencanvas performance api"]),
        ("mdn-web-docs", ["fetch keepalive abort timeout streams textdecoder"]),
    ],
    "Frontend_NoBuild_HTMX_Alpine": [
        ("htmx", ["hx-swap-oob hx-indicator hx-headers sse extension events"]),
        ("alpinejs", ["x-transition x-teleport x-effect magic properties store"]),
        ("pico-css", ["semantic layout grid modal forms dark theme variables"]),
    ],
    "Data_Viz_Canvas_Maps": [
        ("chart.js", ["mixed chart scales plugins animation update destroy"]),
        ("leaflet", ["markercluster polyline polygon fitbounds custom icon"]),
        ("mermaid", ["gantt pie mindmap gitgraph subgraph styling syntax"]),
    ],
    "Auth_OAuth_Passkeys_RBAC": [
        ("pyjwt", ["rs256 es256 jwks client verify audience issuer leeway"]),
        ("joserfc", ["jws jwe jwk jwt claims validation python"]),
        ("python-jose", ["jwt encode decode jwk error handling fastapi"]),
    ],
    "API_Specs_OpenAPI_GraphQL": [
        ("openapi", ["components parameters requestbody webhook security 3.1"]),
        ("strawberry-graphql", ["subscriptions dataloader context permissions fastapi"]),
        ("graphql-core", ["schema execution ast validation error handling"]),
    ],
    "Python_CLI_TUI_Packaging": [
        ("typer", ["subcommand callback prompt progress testing CliRunner"]),
        ("textual", ["App Screen Widget compose CSS reactive bindings worker"]),
        ("hatchling", ["pyproject.toml build-system packages include exclude"]),
    ],
    "Async_Concurrency_Scheduling": [
        ("anyio", ["create_task_group move_on_after fail_after lock capacity limiter"]),
        ("apscheduler", ["cron trigger interval misfire_grace_time jobstore"]),
        ("python", ["asyncio create_task gather TaskGroup Semaphore Queue timeout"]),
    ],
    "Testing_Mocking_LoadTest": [
        ("pytest-asyncio", ["auto mode async fixture scope event_loop_policy"]),
        ("respx", ["assert_all_called mock side_effect pattern router httpx"]),
        ("locust", ["FastHttpUser task tag shape events csv report"]),
    ],
    "Code_Quality_Lint_Typing": [
        ("ruff", ["select ignore per-file-ignores format line-length isort"]),
        ("mypy", ["overrides warn_return_any typeddict protocol generics"]),
        ("pre-commit", ["yaml config repos hooks autoupdate ci python"]),
    ],
    "Observability_Logging_Tracing": [
        ("structlog", ["contextvars ProcessorFormatter stdlib integration json"]),
        ("opentelemetry-sdk", ["TracerProvider BatchSpanProcessor FastAPIInstrumentor"]),
        ("sentry-sdk", ["before_send set_tag breadcrumbs traces_sample_rate"]),
    ],
    "Search_RAG_Vector_Pipelines": [
        ("chromadb", ["embedding function collection upsert metadata filter query"]),
        ("qdrant-client", ["CollectionConfig PointStruct filter scroll recommend"]),
        ("tiktoken", ["encoding_for_model encode decode token count batching"]),
    ],
    "LLM_Prompting_Structured_JSON": [
        ("instructor", ["from_openai retry validation_context list response_model"]),
        ("pydantic-ai", ["deps_type system_prompt tool_plain output_validator"]),
        ("json-repair", ["repair_json loads return_objects malformed llm json"]),
    ],
    "Automation_Cron_Webhooks": [
        ("python", ["hmac new compare_digest sha256 webhook signature verify"]),
        ("svix", ["webhook verify headers timestamp signature replay protection"]),
        ("watchdog", ["PatternMatchingEventHandler recursive observer debounce"]),
    ],
    "Email_SMTP_Notifications": [
        ("aiosmtplib", ["send SMTP start_tls EmailMessage attachment async"]),
        ("resend", ["Emails.send html attachments batch webhook python"]),
        ("python-telegram-bot", ["Application CommandHandler MessageHandler job_queue"]),
    ],
    "Excel_CSV_Data_Pipelines": [
        ("polars", ["scan_parquet scan_csv join_asof pivot unpivot streaming"]),
        ("duckdb", ["attach sqlite read_csv_auto export parquet sql"]),
        ("xlsxwriter", ["worksheet format chart conditional_format autofilter"]),
    ],
    "Android_ADB_Mobile_Automation": [
        ("adb", ["shell install push pull forward reverse logcat screencap"]),
        ("uiautomator2", ["connect click xpath scroll app_start screenshot"]),
        ("kotlin", ["coroutines flow data class sealed class null safety"]),
    ],
    "Game_Dev_2D_WebGL": [
        ("pygame", ["display surface sprite group clock event loop collision"]),
        ("phaser", ["scene preload create update physics arcade sprite input"]),
        ("three.js", ["orbitcontrols gltfloader light raycaster resize loop"]),
    ],
    "Security_OWASP_Hardening": [
        ("bandit", ["pyproject.toml skip tests severity confidence cli scan"]),
        ("pip-audit", ["requirements vulnerability check fix ignore-vuln json"]),
        ("dompurify", ["addHook ALLOWED_URI_REGEXP sanitize markdown html"]),
    ],
    "Shell_PowerShell_Dev_Tools": [
        ("jq", ["reduce group_by sort_by unique_by walk arg json"]),
        ("ripgrep", ["rg flags glob type multiline replace hidden ignore"]),
        ("curl", ["upload-file form-string write-out fail-with-body connect-timeout"]),
    ],
}

for _cat, _specs in CONTEXT7_EXTRA_CATEGORIES_25.items():
    CONTEXT7_TOPICS.setdefault(_cat, []).extend(_specs)

CONTEXT7_IDE_EXPANSION_120: dict[str, list[tuple[str, list[str]]]] = {
    "IDE_Python_Stdlib_Deep": [
        ("python", ["csv reader writer DictReader DictWriter dialect quoting"]),
        ("python", ["difflib unified_diff SequenceMatcher get_close_matches patch"]),
        ("python", ["ast parse NodeVisitor walk unparse code analysis"]),
        ("python", ["inspect signature getsource getmembers iscoroutinefunction"]),
        ("python", ["abc ABC abstractmethod interface subclass"]),
        ("python", ["unittest TestCase mock patch assertRaises"]),
        ("python", ["decimal Decimal getcontext fractions Fraction precision"]),
        ("python", ["ipaddress ip_network ip_address subnet cidr"]),
        ("python", ["signal SIGINT SIGTERM atexit register graceful shutdown"]),
        ("python", ["io BytesIO StringIO struct pack unpack mmap"]),
        ("python", ["multiprocessing Pool Process Queue Lock Pipe"]),
        ("python", ["urllib.request urlopen Request HTTPError urlencode"]),
        ("python", ["xml.etree.ElementTree parse fromstring findall tostring"]),
        ("python", ["contextlib ExitStack AsyncExitStack suppress redirect_stdout"]),
    ],
    "IDE_Data_Science_ML": [
        ("scipy", ["stats optimize linalg signal sparse interpolate"]),
        ("statsmodels", ["ols regression summary arima tsa statistical tests"]),
        ("lightgbm", ["Dataset train LGBMClassifier LGBMRegressor early stopping"]),
        ("xgboost", ["XGBClassifier XGBRegressor DMatrix train feature importance"]),
        ("pytorch", ["Tensor nn.Module DataLoader optimizer autograd cuda"]),
        ("transformers", ["AutoModel AutoTokenizer pipeline generate Trainer"]),
        ("peft", ["LoraConfig get_peft_model merge_and_unload qlora"]),
        ("datasets", ["load_dataset map filter arrow huggingface streaming"]),
        ("accelerate", ["Accelerator prepare device_map mixed precision"]),
        ("optuna", ["create_study optimize trial suggest_float pruning"]),
        ("umap-learn", ["UMAP fit_transform dimensionality reduction embedding"]),
        ("plotly", ["plotly.express graph_objects figure html interactive chart"]),
    ],
    "IDE_LLM_Agents_Audio_Vision": [
        ("vllm", ["LLM SamplingParams openai compatible server tensor_parallel"]),
        ("ollama", ["python client chat generate embeddings pull create"]),
        ("litellm", ["completion acompletion router fallback proxy cost"]),
        ("langgraph", ["StateGraph node edge conditional_edges checkpointer"]),
        ("llama-index", ["VectorStoreIndex SimpleDirectoryReader QueryEngine"]),
        ("fastmcp", ["FastMCP tool resource prompt transport stdio http"]),
        ("openai-whisper", ["load_model transcribe timestamps language python"]),
        ("librosa", ["load stft melspectrogram mfcc pitch tempo audio"]),
        ("pydub", ["AudioSegment split silence export concat volume"]),
        ("easyocr", ["Reader readtext gpu languages bounding box"]),
        ("paddleocr", ["PaddleOCR ocr text detection recognition python"]),
        ("timm", ["create_model pretrained transforms feature extraction"]),
        ("ultralytics", ["YOLO predict train export onnx tracking"]),
        ("torchvision", ["transforms v2 models datasets image tensors"]),
    ],
    "IDE_Scraping_Docs_PDF": [
        ("scrapy", ["Spider Item Pipeline Middleware Selector settings"]),
        ("httpx-sse", ["connect_sse aconnect_sse iter_sse eventsource"]),
        ("parsel", ["Selector css xpath regex extract get getall"]),
        ("pymupdf", ["fitz open page get_text get_pixmap draw pdf"]),
        ("pdfplumber", ["open extract_tables extract_text chars crop"]),
        ("python-pptx", ["Presentation slide shapes text table chart image"]),
        ("markitdown", ["MarkItDown convert docx pdf pptx xlsx html markdown"]),
        ("readability-lxml", ["Document summary short_title main article html"]),
        ("fake-useragent", ["UserAgent random chrome firefox headers"]),
        ("camoufox", ["python playwright anti-detect browser stealth fingerprint"]),
    ],
    "IDE_Cloud_Serverless_Billing": [
        ("wrangler", ["cli dev deploy d1 r2 kv secret tail wrangler.toml"]),
        ("hono", ["app get post middleware cors validator cloudflare workers"]),
        ("cloudflare-workers-ai", ["env.AI.run text generation embeddings image"]),
        ("firebase", ["firestore auth storage admin sdk python javascript"]),
        ("appwrite", ["Client Account Databases Storage Functions sdk"]),
        ("pocketbase", ["collection auth realtime filter javascript python"]),
        ("clerk", ["auth middleware currentUser webhook nextjs react"]),
        ("authjs", ["next-auth providers callbacks session jwt middleware"]),
        ("stripe", ["checkout session webhook signature customer subscription"]),
        ("lemonsqueezy", ["checkout api webhook license key subscription"]),
        ("railway", ["cli deploy railway.json environment volumes services"]),
        ("flyio", ["flyctl launch deploy fly.toml volumes secrets machine"]),
    ],
    "IDE_DB_Search_Queues": [
        ("neo4j", ["python driver cypher session match merge index"]),
        ("meilisearch", ["index add_documents search filter typo tolerance"]),
        ("typesense", ["collections documents search facet vector python"]),
        ("clickhouse", ["clickhouse-connect query insert merge tree sql"]),
        ("influxdb", ["influxdb-client write_api query_api flux time series"]),
        ("nats", ["nats-py publish subscribe jetstream request reply"]),
        ("pika", ["BlockingConnection channel basic_publish basic_consume rabbitmq"]),
        ("kafka-python", ["KafkaProducer KafkaConsumer topic partition commit"]),
        ("peewee", ["Model SqliteDatabase select insert foreign key migration"]),
        ("sqlmodel", ["SQLModel Field Session Relationship fastapi sqlite"]),
    ],
    "IDE_Web_Editor_Desktop": [
        ("vue", ["composition api ref reactive computed watch component"]),
        ("nuxt", ["app pages composables server api routes useFetch"]),
        ("sveltekit", ["load actions endpoints stores routing svelte5"]),
        ("solidjs", ["createSignal createEffect createResource JSX"]),
        ("astro", ["pages layouts content collections islands mdx"]),
        ("shadcn-ui", ["components dialog table form tailwind radix install"]),
        ("framer-motion", ["motion animate variants scroll layout transitions"]),
        ("recharts", ["ResponsiveContainer LineChart BarChart Tooltip Legend"]),
        ("codemirror", ["EditorView EditorState extensions language theme"]),
        ("monaco-editor", ["editor create model language worker theme"]),
        ("xtermjs", ["Terminal FitAddon websocket pty interactive console"]),
        ("tauri", ["invoke command rust frontend fs dialog build config"]),
        ("electron", ["BrowserWindow ipcMain ipcRenderer preload contextBridge"]),
        ("pywebview", ["create_window js_api evaluate_js events desktop"]),
    ],
    "IDE_Testing_Packaging_Infra": [
        ("playwright-js", ["test expect page locator fixtures trace config"]),
        ("cypress", ["cy.visit cy.get intercept fixtures commands e2e"]),
        ("k6", ["http.get check sleep stages thresholds load test"]),
        ("coveragepy", ["run report html xml pyproject.toml omit branch"]),
        ("nox", ["session install run parametrize python versions"]),
        ("poetry", ["pyproject.toml add lock run build publish env"]),
        ("pdm", ["pyproject.toml add lock run scripts venv"]),
        ("kubernetes", ["kubectl deployment service ingress configmap secret"]),
        ("helm", ["chart values.yaml template install upgrade release"]),
        ("traefik", ["dynamic config router service middleware letsencrypt"]),
        ("grafana", ["dashboard json panels prometheus datasource alerts"]),
        ("loki", ["logql queries promtail labels grafana integration"]),
    ],
    "IDE_Network_Security_VPN": [
        ("mitmproxy", ["addon request response flow http intercept python"]),
        ("tshark", ["capture filter display filter fields json pcap"]),
        ("nmap", ["flags port scan service version script output xml"]),
        ("semgrep", ["rules yaml scan sast ci python javascript"]),
        ("trivy", ["image fs config vulnerability scan json severity"]),
        ("yara", ["rules strings condition match python scan"]),
        ("tailscale", ["up serve funnel ssh acl exit node cli"]),
        ("wireguard", ["wg0.conf wg-quick private key peer allowedips"]),
        ("certbot", ["certonly webroot standalone renew nginx hook"]),
        ("fail2ban", ["jail.local filter regex banaction status cli"]),
    ],
    "IDE_Languages_Build_Protocols": [
        ("kotlin", ["android compose viewmodel coroutines flow retrofit"]),
        ("swift", ["swiftui async await codable actors optionals"]),
        ("ruby", ["blocks modules enumerable rails activerecord"]),
        ("elixir", ["pattern matching genserver pipe phoenix ecto"]),
        ("zig", ["allocators comptime error union struct std"]),
        ("deno", ["permissions kv serve test bundle typescript"]),
        ("gradle", ["build.gradle.kts dependencies tasks plugins wrapper"]),
        ("cargo", ["Cargo.toml build test clippy features workspace"]),
        ("make", ["Makefile targets variables phony pattern rules"]),
        ("protobuf", ["proto3 message enum repeated oneof protoc python"]),
        ("grpc", ["grpcio service stub streaming server python"]),
        ("graphql", ["schema query mutation resolver fragment variables"]),
    ],
}

for _cat, _specs in CONTEXT7_IDE_EXPANSION_120.items():
    CONTEXT7_TOPICS.setdefault(_cat, []).extend(_specs)

CONTEXT7_EXTRA_TOOLS_80: dict[str, list[tuple[str, list[str]]]] = {
    "GUI_Desktop_Python": [
        ("customtkinter", ["CTk CTkButton CTkFrame CTkEntry theme appearance mode"]),
        ("pyside6", ["QMainWindow QVBoxLayout signals slots QThread stylesheet"]),
        ("flet", ["Page TextField ElevatedButton ListView async desktop web"]),
        ("python", ["tkinter ttk Treeview Canvas filedialog messagebox after"]),
        ("pystray", ["Icon Menu MenuItem run detach system tray python"]),
        ("plyer", ["notification notify battery filechooser cross platform"]),
    ],
    "Media_PDF_QR_Archives": [
        ("weasyprint", ["HTML CSS write_pdf page size header footer print"]),
        ("cairosvg", ["svg2png svg2pdf bytestring write_to python"]),
        ("qrcode", ["QRCode add_data make make_image fill_color png svg"]),
        ("segno", ["make save svg png scale border micro qrcode"]),
        ("python-barcode", ["get ImageWriter SVGWriter save code128 ean13"]),
        ("yt-dlp", ["YoutubeDL ydl_opts extract_info download format postprocessors"]),
        ("mutagen", ["File EasyID3 MP3 FLAC MP4 tags duration bitrate"]),
        ("moviepy", ["VideoFileClip AudioFileClip concatenate subclip write_videofile"]),
        ("imageio", ["v3 imread imwrite imiter video gif numpy"]),
        ("zstandard", ["ZstdCompressor ZstdDecompressor stream_writer compress decompress"]),
    ],
    "Validation_Text_Crypto_Utils": [
        ("rapidfuzz", ["fuzz ratio WRatio process extract extractOne"]),
        ("email-validator", ["validate_email check_deliverability EmailNotValidError"]),
        ("phonenumbers", ["parse is_valid_number format_number E164 region"]),
        ("python-dateutil", ["parser parse relativedelta rrule tz datetime"]),
        ("babel", ["format_datetime format_currency format_number locale"]),
        ("regex", ["fuzzy matching lookbehind unicode properties sub finditer"]),
        ("python-magic", ["from_file from_buffer mime type detection"]),
        ("itsdangerous", ["URLSafeTimedSerializer dumps loads SignatureExpired"]),
        ("pynacl", ["SigningKey VerifyKey SecretBox Box Ed25519"]),
        ("blake3", ["blake3 hexdigest update derive_key keyed hash python"]),
    ],
    "Profiling_Debug_Testing_Adv": [
        ("freezegun", ["freeze_time tick move_to pytest datetime mocking"]),
        ("factory-boy", ["Factory Faker SubFactory LazyAttribute build create"]),
        ("vcrpy", ["use_cassette record_mode filter_headers http test"]),
        ("schemathesis", ["from_uri from_asgi openapi fuzz testing pytest"]),
        ("syrupy", ["snapshot assertion pytest update-snapshots"]),
        ("py-spy", ["record top dump flamegraph speedscope python profiler"]),
        ("python", ["cProfile pstats SortKey Stats profile function"]),
        ("python", ["pdb set_trace breakpoint commands inspect stack"]),
        ("memory-profiler", ["profile mprof peak memory usage line by line"]),
        ("mutmut", ["run results show pyproject.toml mutation testing"]),
    ],
    "Workflow_SelfHost_Backup": [
        ("prefect", ["flow task serve deploy schedule retries python"]),
        ("dagster", ["asset job op schedule sensor Definitions python"]),
        ("ray", ["remote get init Actor parallel tasks python"]),
        ("rclone", ["copy sync mount bisync filter exclude config s3 b2 r2"]),
        ("restic", ["init backup snapshots restore forget prune repo"]),
        ("rsync", ["archive compress delete exclude dry-run itemize-changes"]),
        ("supervisor", ["supervisord.conf program autostart autorestart supervisorctl"]),
        ("cloudflared", ["tunnel create route dns ingress config.yml run"]),
        ("crontab", ["cron expression schedule environment variables logging"]),
        ("logrotate", ["config daily rotate compress copytruncate postrotate"]),
    ],
    "Messaging_Bots_MQTT_IoT": [
        ("discord.py", ["Bot commands app_commands slash command on_message"]),
        ("slack-sdk", ["WebClient chat_postMessage SocketModeClient events"]),
        ("twilio", ["Client messages.create sms whatsapp webhook python"]),
        ("livekit", ["AccessToken RoomService rtc audio video python"]),
        ("paho-mqtt", ["Client on_connect on_message subscribe publish tls"]),
        ("pyserial", ["Serial readline write timeout list_ports baudrate"]),
        ("bleak", ["BleakScanner BleakClient read_gatt_char start_notify"]),
        ("zeroconf", ["ServiceBrowser ServiceInfo register_service mdns python"]),
    ],
    "AI_Agent_SDK_Model_Tooling": [
        ("safetensors", ["save_file load_file safe_open torch numpy python"]),
        ("einops", ["rearrange reduce repeat parse_shape tensor"]),
        ("bitsandbytes", ["BitsAndBytesConfig 4bit 8bit nf4 quantize"]),
        ("gguf", ["GGUFReader GGUFWriter metadata tensors python"]),
        ("dspy", ["Signature Module ChainOfThought Predict LM"]),
        ("smolagents", ["CodeAgent ToolCallingAgent tool HfApiModel"]),
        ("crewai", ["Agent Task Crew Process kickoff tool"]),
        ("@modelcontextprotocol/sdk", ["McpServer StdioServerTransport StreamableHTTP tool"]),
        ("langchain-core", ["Runnable ChatPromptTemplate StrOutputParser tool"]),
        ("anthropic", ["Messages create stream tool_use AsyncAnthropic"]),
    ],
    "Web_Browser_SQL_State_JS": [
        ("sql.js", ["initSqlJs Database exec prepare export wasm sqlite"]),
        ("pdf.js", ["getDocument getPage render canvas getTextContent"]),
        ("fuse.js", ["Fuse search keys threshold fuzzy javascript"]),
        ("dayjs", ["format add subtract diff plugin relativeTime utc"]),
        ("date-fns", ["format parseISO addDays differenceInDays interval"]),
        ("zustand", ["create store selector persist middleware react"]),
        ("tanstack-query", ["useQuery useMutation QueryClient invalidateQueries"]),
        ("tanstack-table", ["useReactTable getCoreRowModel getSortedRowModel filter"]),
        ("react-hook-form", ["useForm register handleSubmit watch errors zod"]),
        ("tiptap", ["useEditor StarterKit Extension getHTML getJSON"]),
    ],
    "Graphs_Math_FFI_SQL_Transpile": [
        ("networkx", ["Graph DiGraph add_edge shortest_path pagerank bfs"]),
        ("sympy", ["symbols Eq solve diff integrate simplify lambdify"]),
        ("numba", ["njit prange vectorize cuda nogil python"]),
        ("python", ["ctypes CDLL Structure pointer c_int c_char_p dll"]),
        ("sqlglot", ["parse_one transpile sqlite duckdb postgres ast"]),
        ("sqlparse", ["parse format split tokens identifiers sql python"]),
    ],
}

for _cat, _specs in CONTEXT7_EXTRA_TOOLS_80.items():
    CONTEXT7_TOPICS.setdefault(_cat, []).extend(_specs)

# ---------------------------------------------------------------------------
# Utiliti Konfigurasi & Persekitaran
# ---------------------------------------------------------------------------
def load_env_key(key_name: str = "MCP_CONTEXT7_UPSTASH") -> str:
    """Membaca kunci API daripada persekitaran atau fail .env.local tanpa mencetaknya."""
    env_val = os.environ.get(key_name, "").strip()
    if env_val:
        return env_val
    if ENV_LOCAL_PATH.exists():
        for raw_line in ENV_LOCAL_PATH.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == key_name:
                return v.strip().strip('"').strip("'")
    return ""


def slugify(text: str) -> str:
    """Menukar teks kepada nama fail yang selamat dan ringkas."""
    clean = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower()).strip("_")
    return clean[:80] or "item"


def parse_mcp_payload(resp: httpx.Response) -> dict[str, Any]:
    """Menghurai respons Streamable HTTP MCP (JSON terus atau SSE `data:`)."""
    ctype = (resp.headers.get("content-type") or "").lower()
    raw = resp.text or ""
    if "text/event-stream" in ctype or raw.lstrip().startswith("event:") or raw.lstrip().startswith("data:"):
        last_obj: Optional[dict[str, Any]] = None
        for line in raw.splitlines():
            if line.startswith("data:"):
                data_str = line[5:].strip()
                if not data_str or data_str == "[DONE]":
                    continue
                try:
                    obj = json.loads(data_str)
                    if isinstance(obj, dict):
                        last_obj = obj
                except json.JSONDecodeError:
                    continue
        if last_obj is not None:
            return last_obj
        raise ValueError("Respons SSE tidak mengandungi JSON MCP yang sah.")
    data = resp.json()
    if not isinstance(data, dict):
        raise ValueError("Respons JSON MCP bukan objek dict.")
    return data


def extract_tool_text(payload: dict[str, Any]) -> str:
    """Mengeluarkan teks penuh daripada medan result.content MCP."""
    if "error" in payload and payload["error"]:
        raise RuntimeError(f"Ralat MCP: {payload['error']}")
    result = payload.get("result") or {}
    content = result.get("content")
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(str(item.get("text") or ""))
            elif isinstance(item, str):
                parts.append(item)
        return "\n".join(parts).strip()
    if isinstance(content, str):
        return content.strip()
    return json.dumps(result, ensure_ascii=False)


def parse_library_id(resolve_text: str) -> Optional[str]:
    """Mengambil Context7-compatible library ID terbaik daripada hasil resolve-library-id."""
    patterns = [
        r"Context7-compatible library ID:\s*(/[^\s\)\],]+)",
        r"library ID:\s*(/[^\s\)\],]+)",
        r"^\s*-\s*ID:\s*(/[^\s\)\],]+)",
    ]
    for pat in patterns:
        m = re.search(pat, resolve_text, flags=re.IGNORECASE | re.MULTILINE)
        if m:
            return m.group(1).strip()
    return None


# ---------------------------------------------------------------------------
# Klien Ringan Context7 MCP (HTTPX)
# ---------------------------------------------------------------------------
class Context7Fetcher:
    """Klien HTTPX ringkas untuk Streamable HTTP MCP Context7."""

    def __init__(self, api_key: str, timeout: float = DEFAULT_TIMEOUT) -> None:
        self.api_key = api_key
        self.timeout = timeout
        self.session_id: Optional[str] = None
        self._req_id = 0
        self._client = httpx.Client(timeout=timeout, follow_redirects=True)
        self._lib_id_cache: dict[str, Optional[str]] = {}

    def close(self) -> None:
        self._client.close()

    def _headers(self) -> dict[str, str]:
        hdrs = {
            "Accept": "application/json, text/event-stream",
            "Content-Type": "application/json",
        }
        if self.api_key:
            hdrs["Authorization"] = f"Bearer {self.api_key}"
        if self.session_id:
            hdrs["Mcp-Session-Id"] = self.session_id
        return hdrs

    def _rpc(self, method: str, params: dict[str, Any], retries: int = 3) -> dict[str, Any]:
        self._req_id += 1
        body = {
            "jsonrpc": "2.0",
            "id": self._req_id,
            "method": method,
            "params": params,
        }
        last_err: Optional[Exception] = None
        for attempt in range(1, retries + 1):
            try:
                resp = self._client.post(CONTEXT7_URL, headers=self._headers(), json=body)
                sid = resp.headers.get("mcp-session-id")
                if sid:
                    self.session_id = sid
                if resp.status_code in (429, 502, 503, 504):
                    wait_s = min(2.0 * attempt, 8.0)
                    print(f"    [RETRY {attempt}/{retries}] HTTP {resp.status_code}, tunggu {wait_s:.1f}s...")
                    time.sleep(wait_s)
                    last_err = RuntimeError(f"HTTP {resp.status_code}")
                    continue
                resp.raise_for_status()
                return parse_mcp_payload(resp)
            except Exception as exc:
                last_err = exc
                if attempt < retries:
                    wait_s = min(1.5 * attempt, 6.0)
                    time.sleep(wait_s)
        raise RuntimeError(f"Gagal memanggil {method}: {last_err}")

    def initialize(self) -> None:
        self._rpc(
            "initialize",
            {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "ai-pocket-lab-indexer", "version": "1.0.0"},
            },
        )

    def resolve_library_id(self, library_name: str, query: str) -> Optional[str]:
        if library_name in self._lib_id_cache:
            return self._lib_id_cache[library_name]
        payload = self._rpc(
            "tools/call",
            {
                "name": "resolve-library-id",
                "arguments": {"libraryName": library_name, "query": query},
            },
        )
        text = extract_tool_text(payload)
        lib_id = parse_library_id(text)
        self._lib_id_cache[library_name] = lib_id
        return lib_id

    def query_docs(self, library_id: str, query: str) -> str:
        payload = self._rpc(
            "tools/call",
            {
                "name": "query-docs",
                "arguments": {"libraryId": library_id, "query": query},
            },
        )
        return extract_tool_text(payload)


# ---------------------------------------------------------------------------
# Pembinaan & Pemangkasan SQLite FTS5
# ---------------------------------------------------------------------------
def chunk_text(text: str, size: int = CHUNK_SIZE) -> list[str]:
    """Memecahkan teks panjang kepada potongan ~1,800 aksara (selaras build_docs_index.py)."""
    cleaned = (text or "").strip()
    if not cleaned:
        return []
    if len(cleaned) <= size:
        return [cleaned]
    chunks: list[str] = []
    start = 0
    total = len(cleaned)
    while start < total:
        end = min(start + size, total)
        if end < total:
            cut = cleaned.rfind("\n\n", start, end)
            if cut == -1 or cut < start + size // 2:
                cut = cleaned.rfind("\n", start, end)
            if cut != -1 and cut > start + size // 3:
                end = cut
        piece = cleaned[start:end].strip()
        if piece:
            chunks.append(piece)
        start = max(end, start + 1)
    return chunks


def init_db(db_path: Path) -> sqlite3.Connection:
    """Mencipta pangkalan data FTS5 yang serasi penuh dengan web_tool.py + jadual docs_meta."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA journal_mode=DELETE;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute(
        """
        CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(
            category,
            title,
            source_path,
            content,
            tokenize='porter unicode61',
            detail=column
        );
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS docs_meta (
            source_path TEXT PRIMARY KEY,
            category TEXT NOT NULL,
            query_key TEXT NOT NULL,
            title TEXT NOT NULL,
            last_used_at REAL NOT NULL,
            size_bytes INTEGER NOT NULL
        );
        """
    )
    conn.commit()
    return conn


def insert_document(
    conn: sqlite3.Connection,
    category: str,
    query_key: str,
    title: str,
    source_path: str,
    content: str,
) -> int:
    """Memasukkan satu dokumen penuh (dipecahkan kepada chunk) dan mengembalikan jumlah chunk."""
    conn.execute("DELETE FROM docs_fts WHERE source_path = ?", (source_path,))
    chunks = chunk_text(content, CHUNK_SIZE)
    rows = [(category, title, source_path, ch) for ch in chunks]
    conn.executemany(
        "INSERT INTO docs_fts (category, title, source_path, content) VALUES (?, ?, ?, ?)",
        rows,
    )
    conn.execute(
        """
        INSERT INTO docs_meta (source_path, category, query_key, title, last_used_at, size_bytes)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(source_path) DO UPDATE SET
            category=excluded.category,
            query_key=excluded.query_key,
            title=excluded.title,
            last_used_at=excluded.last_used_at,
            size_bytes=excluded.size_bytes
        """,
        (source_path, category, query_key, title, time.time(), len(content.encode("utf-8"))),
    )
    conn.commit()
    return len(chunks)


def enforce_db_limit(conn: sqlite3.Connection, db_path: Path, max_bytes: int) -> int:
    """Memadam dokumen paling lama (LRU) jika saiz fail melebihi had keras."""
    removed = 0
    if not db_path.exists():
        return removed
    while db_path.stat().st_size > max_bytes:
        oldest = conn.execute(
            "SELECT source_path FROM docs_meta ORDER BY last_used_at ASC LIMIT 5"
        ).fetchall()
        if not oldest:
            break
        paths = [row[0] for row in oldest]
        for sp in paths:
            conn.execute("DELETE FROM docs_fts WHERE source_path = ?", (sp,))
            conn.execute("DELETE FROM docs_meta WHERE source_path = ?", (sp,))
            removed += 1
        conn.commit()
        conn.execute("VACUUM;")
    return removed


def build_index_from_cache(db_path: Path, max_bytes: int) -> dict[str, Any]:
    """Membina semula docs_index.sqlite.tmp daripada semua fail markdown di sources_context7/."""
    if db_path.exists():
        db_path.unlink()
    conn = init_db(db_path)
    total_docs = 0
    total_chunks = 0
    total_raw_bytes = 0

    for md_path in sorted(CACHE_DIR.rglob("*.md")):
        raw = md_path.read_text(encoding="utf-8", errors="ignore").strip()
        if len(raw) < 40:
            continue
        rel = md_path.relative_to(CACHE_DIR)
        category = rel.parts[0] if len(rel.parts) > 1 else "General"
        # Baris pertama berbentuk "# Tajuk" jika wujud
        lines = raw.splitlines()
        title = lines[0].lstrip("#").strip() if lines and lines[0].startswith("#") else md_path.stem
        source_path = f"context7/{rel.as_posix()}"
        total_chunks += insert_document(
            conn=conn,
            category=category,
            query_key=md_path.stem,
            title=title,
            source_path=source_path,
            content=raw,
        )
        total_docs += 1
        total_raw_bytes += len(raw.encode("utf-8"))

    conn.execute("INSERT INTO docs_fts(docs_fts) VALUES('optimize');")
    conn.commit()
    conn.execute("VACUUM;")
    pruned = enforce_db_limit(conn, db_path, max_bytes)
    conn.close()
    db_bytes = db_path.stat().st_size if db_path.exists() else 0
    return {
        "docs": total_docs,
        "chunks": total_chunks,
        "raw_mb": round(total_raw_bytes / (1024 * 1024), 2),
        "db_mb": round(db_bytes / (1024 * 1024), 2),
        "pruned_docs": pruned,
    }


def verify_bm25(db_path: Path) -> None:
    """Menguji carian BM25 FTS5 pada pangkalan data sasaran."""
    if not db_path.exists():
        print(f"[RALAT] Fail tidak ditemui: {db_path}")
        return
    conn = sqlite3.connect(str(db_path))
    test_queries = [
        "FastAPI APIRouter",
        "Pydantic BaseModel",
        "SQLite FTS5",
        "httpx AsyncClient",
        "Playwright locator",
    ]
    print(f"\n=== UJIAN BM25: {db_path.name} ({db_path.stat().st_size / (1024 * 1024):.2f} MB) ===")
    for q in test_queries:
        rows = conn.execute(
            """
            SELECT category, title, source_path, bm25(docs_fts) AS score
            FROM docs_fts
            WHERE docs_fts MATCH ?
            ORDER BY score
            LIMIT 3
            """,
            (q,),
        ).fetchall()
        print(f"[BM25] '{q}' -> {len(rows)} hasil teratas")
        for cat, title, sp, score in rows:
            print(f"   - [{cat}] {title} ({sp}) skor={score:.2f}")
    conn.close()


# ---------------------------------------------------------------------------
# Aliran Utama CLI
# ---------------------------------------------------------------------------
def main() -> int:
    parser = argparse.ArgumentParser(description="Bina indeks dokumentasi offline daripada Context7 MCP.")
    parser.add_argument("--target-mb", type=float, default=DEFAULT_TARGET_MB, help="Sasaran lembut saiz fasa awal (MB).")
    parser.add_argument("--max-mb", type=float, default=DEFAULT_MAX_MB, help="Had keras LRU (MB).")
    parser.add_argument("--delay", type=float, default=0.35, help="Jeda antara panggilan API (saat).")
    parser.add_argument("--force", action="store_true", help="Muat turun semula walaupun sudah dicache.")
    parser.add_argument("--rebuild-only", action="store_true", help="Bina semula .tmp daripada cache sahaja.")
    parser.add_argument("--verify-only", action="store_true", help="Uji carian BM25 pada fail .tmp sahaja.")
    parser.add_argument("--promote", action="store_true", help="Gantikan docs_index.sqlite lama dengan .tmp selepas disahkan.")
    parser.add_argument("--db-out", type=str, default=str(PROD_DB_PATH), help="Laluan output SQLite (lalai: docs_index.sqlite).")
    args = parser.parse_args()

    out_path = Path(args.db_out).resolve()
    max_bytes = int(args.max_mb * 1024 * 1024)
    target_raw_bytes = int(args.target_mb * 1024 * 1024 * 0.80)

    if args.promote:
        if not TEMP_DB_PATH.exists():
            print(f"[RALAT] Tiada fail {TEMP_DB_PATH} untuk dipromosikan.")
            return 1
        TEMP_DB_PATH.replace(PROD_DB_PATH)
        print(f"[OK] {PROD_DB_PATH.name} dikemas kini ({PROD_DB_PATH.stat().st_size / (1024 * 1024):.2f} MB).")
        return 0

    if args.verify_only:
        verify_bm25(out_path)
        return 0

    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    if not args.rebuild_only:
        api_key = load_env_key("MCP_CONTEXT7_UPSTASH")
        print(f"[ENV] MCP_CONTEXT7_UPSTASH ditemui: {bool(api_key)} (panjang: {len(api_key)})")

        existing_raw_bytes = sum(p.stat().st_size for p in CACHE_DIR.rglob("*.md"))
        fetched = 0
        skipped = 0
        failed = 0

        fetcher = Context7Fetcher(api_key=api_key)
        try:
            fetcher.initialize()
            print("[MCP] Context7 initialize berjaya.")
            for category, lib_specs in CONTEXT7_TOPICS.items():
                cat_dir = CACHE_DIR / category
                cat_dir.mkdir(parents=True, exist_ok=True)
                for lib_name, queries in lib_specs:
                    for q in queries:
                        slug = slugify(f"{lib_name}_{q}")
                        md_file = cat_dir / f"{slug}.md"
                        if md_file.exists() and not args.force:
                            skipped += 1
                            continue
                        if existing_raw_bytes >= target_raw_bytes:
                            print(f"[HAD] Sasaran fasa awal dicapai ({existing_raw_bytes / (1024 * 1024):.2f} MB teks mentah).")
                            break
                        try:
                            lib_id = fetcher.resolve_library_id(lib_name, q)
                            if not lib_id:
                                print(f"  [SKIP] {category}/{lib_name}: library ID tidak ditemui untuk '{q}'")
                                failed += 1
                                continue
                            doc_text = fetcher.query_docs(lib_id, q)
                            if not doc_text or len(doc_text) < 40:
                                print(f"  [EMPTY] {category}/{lib_name}: respons kosong untuk '{q}'")
                                failed += 1
                                continue
                            header = (
                                f"# {lib_name} — {q}\n\n"
                                f"- Category: {category}\n"
                                f"- Library ID: {lib_id}\n"
                                f"- Source: Context7 MCP\n\n"
                            )
                            full_md = header + doc_text.strip() + "\n"
                            md_file.write_text(full_md, encoding="utf-8")
                            b_len = len(full_md.encode("utf-8"))
                            existing_raw_bytes += b_len
                            fetched += 1
                            print(f"  [OK] {category}/{md_file.name} ({b_len:,} B) id={lib_id}")
                            if args.delay > 0:
                                time.sleep(args.delay)
                        except Exception as exc:
                            failed += 1
                            print(f"  [ERR] {category}/{lib_name} ({q}): {exc}")
        finally:
            fetcher.close()

        print(f"\n[RINGKASAN MUAT TURUN] baharu={fetched} | cached={skipped} | gagal={failed} | mentah={existing_raw_bytes / (1024 * 1024):.2f} MB")

    stats = build_index_from_cache(out_path, max_bytes=max_bytes)
    print(
        f"[RINGKASAN INDEKS] docs={stats['docs']} | chunks={stats['chunks']} | "
        f"mentah={stats['raw_mb']} MB | saiz_db={stats['db_mb']} MB | pruned={stats['pruned_docs']}"
    )
    verify_bm25(out_path)
    print("\n[INFO] Fail lama docs_index.sqlite belum disentuh.")
    print("Jika hasil BM25 di atas memuaskan, jalankan: python3 x_folder_pendrive/docs_offline/fetch_context7_docs.py --promote")
    return 0


if __name__ == "__main__":
    sys.exit(main())
