const $ = (id) => document.getElementById(id);

let state = {
  presets: null,
  models: [],
  initialized: false,
  pendingImageB64: null,
  pendingImageMime: "image/jpeg",
};

function bindSliders() {
  const pairs = [
    ["threadsInput", "threadsVal"],
    ["tempInput", "tempVal"],
    ["topPInput", "topPVal"],
    ["rpInput", "rpVal"],
    ["ppInput", "ppVal"],
  ];
  pairs.forEach(([inp, out]) => {
    $(inp).addEventListener("input", () => { $(out).textContent = $(inp).value; });
  });
}

function applyRamTierPreset(tierKey, hasGpu) {
  if (!state.presets || !state.presets.ram_profiles[tierKey]) return;
  const p = state.presets.ram_profiles[tierKey];
  $("ctxSelect").value = String(p.ctx_size);
  $("mmapCheck").checked = Boolean(p.use_mmap);
  $("nglInput").value = hasGpu ? p.ngl_gpu : p.ngl_cpu;
  $("mtpCheck").checked = Boolean(p.mtp_default);
}

async function refreshStatus() {
  try {
    const res = await fetch("/api/status");
    const data = await res.json();
    const hw = data.hardware;

    $("hwSummary").textContent = `${hw.cpu_name} • ${hw.os}`;
    $("ramStat").textContent = `${data.live_ram_used_gb} / ${hw.total_ram_gb} GB`;
    $("cpuStat").textContent = `${hw.physical_cores}C / ${hw.logical_threads}T`;
    $("gpuStat").textContent = hw.has_gpu ? hw.gpu_name.split(",")[0] : "CPU AVX2";

    const st = data.engine_status.toUpperCase();
    $("engineStatusText").textContent = st;
    const dot = $("engineDot");
    dot.className = "dot " + (data.engine_status === "ready" ? "ready" : data.engine_status === "starting" ? "starting" : "");

    if (data.active_model) {
      $("activeModelTitle").textContent = `${data.active_model.name} (${data.active_model.size_gb} GB)`;
    } else {
      $("activeModelTitle").textContent = "Tiada model aktif";
    }

    if (!state.initialized) {
      state.presets = data.presets;
      state.models = data.models;
      $("threadsInput").max = String(hw.logical_threads);
      $("threadsInput").value = String(data.runtime_cfg.threads);
      $("threadsVal").textContent = String(data.runtime_cfg.threads);
      $("ramTierSelect").value = data.runtime_cfg.ram_tier;
      $("ctxSelect").value = String(data.runtime_cfg.ctx_size);
      $("nglInput").value = String(data.runtime_cfg.ngl);
      $("mtpCheck").checked = Boolean(data.runtime_cfg.use_mtp);
      $("visionCheck").checked = Boolean(data.runtime_cfg.use_vision);
      $("mmapCheck").checked = Boolean(data.runtime_cfg.use_mmap);

      const sel = $("modelSelect");
      sel.innerHTML = "";
      data.models.forEach((m) => {
        const opt = document.createElement("option");
        opt.value = m.id;
        const tags = [m.has_vision ? "VLM" : "LLM", m.has_mtp ? "MTP" : "", `${m.size_gb}GB`].filter(Boolean).join(" • ");
        opt.textContent = `${m.name} [${tags}]`;
        sel.appendChild(opt);
      });

      $("ramTierSelect").addEventListener("change", () => {
        applyRamTierPreset($("ramTierSelect").value, hw.has_gpu);
      });
      state.initialized = true;
    }

    $("queueCountBadge").textContent = `${data.queue_waiting} / ${data.queue_capacity}`;
    renderQueue(data.recent_tasks || []);
  } catch (e) {
    console.error("Status error:", e);
  }
}

function renderQueue(tasks) {
  const box = $("queueList");
  box.innerHTML = "";
  tasks.slice().reverse().forEach((t) => {
    const div = document.createElement("div");
    div.className = "q-item";
    const tps = t.tokens_per_sec > 0 ? ` • ${t.tokens_per_sec} tok/s` : "";
    div.innerHTML = `
      <div class="q-top">
        <span>${t.task_id}</span>
        <span class="st-${t.status}">${t.status.toUpperCase()}${tps}</span>
      </div>
      <div class="muted">${escapeHtml(t.prompt_preview)}</div>
    `;
    box.appendChild(div);
  });
}

function escapeHtml(str) {
  return String(str).replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function appendMessage(role, text, meta = "", thought = "", imgSrc = null) {
  const stream = $("chatStream");
  const empty = stream.querySelector(".empty-state");
  if (empty) empty.remove();

  const div = document.createElement("div");
  div.className = `msg ${role}`;
  let html = "";
  if (imgSrc) {
    html += `<img src="${imgSrc}" style="max-height:140px;border-radius:6px;display:block;margin-bottom:6px;" />`;
  }
  if (thought) {
    html += `<details class="thought-box"><summary>Proses Berfikir</summary><div>${escapeHtml(thought)}</div></details>`;
  }
  html += `<div>${escapeHtml(text)}</div>`;
  if (meta) {
    html += `<div class="msg-meta"><span>${escapeHtml(meta)}</span></div>`;
  }
  div.innerHTML = html;
  stream.appendChild(div);
  stream.scrollTop = stream.scrollHeight;
  return div;
}

async function loadSelectedModel() {
  const modelId = $("modelSelect").value;
  if (!modelId) return alert("Tiada model GGUF ditemui.");
  $("btnLoadModel").disabled = true;
  $("btnLoadModel").textContent = "Memuatkan...";
  try {
    const body = {
      model_id: modelId,
      ram_tier: $("ramTierSelect").value,
      threads: Number($("threadsInput").value),
      ctx_size: Number($("ctxSelect").value),
      ngl: Number($("nglInput").value),
      use_mtp: $("mtpCheck").checked,
      use_vision: $("visionCheck").checked,
      use_mmap: $("mmapCheck").checked,
    };
    const res = await fetch("/api/model/load", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal memuatkan model");
    appendMessage("assistant", `Model siap sedia: ${data.model.name}`, "KV Cache aktif • Parallel=1");
  } catch (err) {
    alert("Ralat: " + err.message);
  } finally {
    $("btnLoadModel").disabled = false;
    $("btnLoadModel").textContent = "Muatkan Model";
    refreshStatus();
  }
}

async function stopModel() {
  await fetch("/api/model/stop", { method: "POST" });
  refreshStatus();
}

async function resetContext() {
  const res = await fetch("/api/llm_reset", { method: "POST" });
  const data = await res.json();
  $("chatStream").innerHTML = `<div class="empty-state">Konteks & KV Cache telah dikosongkan (<code>${JSON.stringify(data)}</code>). Sedia untuk tugasan baharu.</div>`;
}

async function sendPrompt() {
  const prompt = $("promptInput").value.trim();
  if (!prompt) return;

  const imgB64 = state.pendingImageB64;
  const imgMime = state.pendingImageMime;
  const previewSrc = imgB64 ? `data:${imgMime};base64,${imgB64}` : null;

  appendMessage("user", prompt, "Dihantar ke giliran", "", previewSrc);
  $("promptInput").value = "";
  clearImage();

  const payload = {
    prompt,
    system_prompt: $("systemPromptInput").value,
    image_b64: imgB64,
    image_mime: imgMime,
    temperature: Number($("tempInput").value),
    top_p: Number($("topPInput").value),
    top_k: Number($("topKInput").value),
    repeat_penalty: Number($("rpInput").value),
    presence_penalty: Number($("ppInput").value),
    max_tokens: Number($("maxTokensInput").value),
    thinking_mode: $("thinkingCheck").checked,
  };

  const res = await fetch("/api/chat/enqueue", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const job = await res.json();
  if (!res.ok) {
    appendMessage("assistant", "Ralat barisan: " + (job.detail || "Penuh"));
    return;
  }

  const placeholder = appendMessage("assistant", "Menunggu giliran dalam barisan...", `ID: ${job.task_id}`);
  refreshStatus();

  const poll = setInterval(async () => {
    const r = await fetch(`/api/chat/task/${job.task_id}`);
    const st = await r.json();
    if (st.status === "running") {
      placeholder.querySelector("div").textContent = "Sedang menjana jawapan...";
    } else if (st.status === "done") {
      clearInterval(poll);
      placeholder.remove();
      appendMessage("assistant", st.answer || "(Tiada teks output)", `${st.tokens_per_sec} tok/s • ${job.task_id}`, st.thought);
      refreshStatus();
    } else if (st.status === "error") {
      clearInterval(poll);
      placeholder.querySelector("div").textContent = "Ralat: " + st.error;
      refreshStatus();
    }
  }, 450);
}

function clearImage() {
  state.pendingImageB64 = null;
  $("imageFileInput").value = "";
  $("imagePreviewBar").classList.add("hidden");
}

$("imageFileInput").addEventListener("change", (e) => {
  const file = e.target.files[0];
  if (!file) return;
  state.pendingImageMime = file.type || "image/jpeg";
  const reader = new FileReader();
  reader.onload = () => {
    const dataUrl = reader.result;
    state.pendingImageB64 = dataUrl.split(",")[1];
    $("imagePreviewImg").src = dataUrl;
    $("imageFileName").textContent = file.name;
    $("imagePreviewBar").classList.remove("hidden");
  };
  reader.readAsDataURL(file);
});

$("btnClearImg").addEventListener("click", clearImage);
$("btnLoadModel").addEventListener("click", loadSelectedModel);
$("btnStopModel").addEventListener("click", stopModel);
$("btnResetKv").addEventListener("click", resetContext);
$("btnSend").addEventListener("click", sendPrompt);
$("promptInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendPrompt();
  }
});

bindSliders();
refreshStatus();
setInterval(refreshStatus, 2500);
