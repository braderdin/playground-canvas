const $ = (id) => document.getElementById(id);

let state = {
  presets: null,
  models: [],
  hw: null,
  initialized: false,
  pendingImages: [], // [{b64, mime: "image/png", name, size_px, dataUrl}]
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
    $(inp).addEventListener("input", () => {
      $(out).textContent = $(inp).value;
      clearActivePresetHighlight();
    });
  });
}

function clearActivePresetHighlight() {
  document.querySelectorAll(".preset-btn").forEach((b) => b.classList.remove("active"));
}

function applyParamPreset(presetKey) {
  if (!state.presets || !state.presets.param_presets[presetKey]) return;
  const p = state.presets.param_presets[presetKey];
  $("tempInput").value = String(p.temperature);
  $("tempVal").textContent = String(p.temperature);
  $("topPInput").value = String(p.top_p);
  $("topPVal").textContent = String(p.top_p);
  $("topKInput").value = String(p.top_k);
  $("rpInput").value = String(p.repeat_penalty);
  $("rpVal").textContent = String(p.repeat_penalty);
  $("ppInput").value = String(p.presence_penalty);
  $("ppVal").textContent = String(p.presence_penalty);
  $("maxTokensInput").value = String(p.max_tokens);
  $("thinkingCheck").checked = Boolean(p.thinking_mode);

  document.querySelectorAll(".preset-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.preset === presetKey);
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

function applySelectedModelProfile(modelId) {
  const m = state.models.find((x) => x.id === modelId);
  if (!m) return;
  if (m.saved_profile) {
    const rc = m.saved_profile.runtime_cfg || {};
    const lp = m.saved_profile.llm_params || {};
    if (rc.ram_tier) $("ramTierSelect").value = String(rc.ram_tier);
    if (rc.threads) {
      $("threadsInput").value = String(rc.threads);
      $("threadsVal").textContent = String(rc.threads);
    }
    if (rc.ctx_size) $("ctxSelect").value = String(rc.ctx_size);
    if (rc.ngl !== undefined) $("nglInput").value = String(rc.ngl);
    if (rc.use_mtp !== undefined) $("mtpCheck").checked = Boolean(rc.use_mtp);
    if (rc.use_vision !== undefined) $("visionCheck").checked = Boolean(rc.use_vision);
    if (rc.use_mmap !== undefined) $("mmapCheck").checked = Boolean(rc.use_mmap);

    if (lp.temperature !== undefined) {
      $("tempInput").value = String(lp.temperature);
      $("tempVal").textContent = String(lp.temperature);
    }
    if (lp.top_p !== undefined) {
      $("topPInput").value = String(lp.top_p);
      $("topPVal").textContent = String(lp.top_p);
    }
    if (lp.top_k !== undefined) $("topKInput").value = String(lp.top_k);
    if (lp.repeat_penalty !== undefined) {
      $("rpInput").value = String(lp.repeat_penalty);
      $("rpVal").textContent = String(lp.repeat_penalty);
    }
    if (lp.presence_penalty !== undefined) {
      $("ppInput").value = String(lp.presence_penalty);
      $("ppVal").textContent = String(lp.presence_penalty);
    }
    if (lp.max_tokens !== undefined) $("maxTokensInput").value = String(lp.max_tokens);
    if (lp.thinking_mode !== undefined) $("thinkingCheck").checked = Boolean(lp.thinking_mode);
  } else {
    applyParamPreset("sampling_default");
  }
}

async function refreshStatus() {
  try {
    const res = await fetch("/api/status");
    const data = await res.json();
    const hw = data.hardware;
    state.hw = hw;
    state.models = data.models || [];

    const mhzNote = hw.ram_mhz ? ` (${hw.ram_mhz} MHz)` : "";
    $("hwSummary").textContent = `${hw.cpu_name} • ${hw.os}`;
    $("ramStat").textContent = `${data.live_ram_used_gb} / ${hw.total_ram_gb} GB${mhzNote}`;
    $("cpuStat").textContent = `${hw.physical_cores}C / ${hw.logical_threads}T`;
    $("gpuStat").textContent = hw.has_gpu ? hw.gpu_name.split(",")[0] : "CPU AVX2";
    if (data.db_stats && data.db_stats.db_size_kb !== undefined) {
      $("dbStat").textContent = `${data.db_stats.db_size_kb} KB`;
    }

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

      sel.addEventListener("change", () => applySelectedModelProfile(sel.value));
      if (data.models.length > 0) {
        applySelectedModelProfile(data.models[0].id);
      }

      $("ramTierSelect").addEventListener("change", () => {
        applyRamTierPreset($("ramTierSelect").value, hw.has_gpu);
      });

      document.querySelectorAll(".preset-btn").forEach((btn) => {
        btn.addEventListener("click", () => applyParamPreset(btn.dataset.preset));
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
    const vlm = t.image_count > 0 ? ` [${t.image_count} PNG]` : "";
    div.innerHTML = `
      <div class="q-top">
        <span>${t.task_id}${vlm}</span>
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

function appendMessage(role, text, meta = "", thought = "", imgList = []) {
  const stream = $("chatStream");
  const empty = stream.querySelector(".empty-state");
  if (empty) empty.remove();

  const div = document.createElement("div");
  div.className = `msg ${role}`;
  let html = "";
  if (imgList && imgList.length > 0) {
    html += `<div class="msg-imgs">` + imgList.map((im) => `<img src="${im.dataUrl}" title="${escapeHtml(im.name)} (${im.size_px}px PNG)" />`).join("") + `</div>`;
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

async function saveCurrentModelSettings() {
  const modelId = $("modelSelect").value;
  if (!modelId) return;
  const payload = {
    model_id: modelId,
    runtime_cfg: {
      ram_tier: $("ramTierSelect").value,
      threads: Number($("threadsInput").value),
      ctx_size: Number($("ctxSelect").value),
      ngl: Number($("nglInput").value),
      use_mtp: $("mtpCheck").checked,
      use_vision: $("visionCheck").checked,
      use_mmap: $("mmapCheck").checked,
    },
    llm_params: {
      temperature: Number($("tempInput").value),
      top_p: Number($("topPInput").value),
      top_k: Number($("topKInput").value),
      repeat_penalty: Number($("rpInput").value),
      presence_penalty: Number($("ppInput").value),
      max_tokens: Number($("maxTokensInput").value),
      thinking_mode: $("thinkingCheck").checked,
    },
  };
  const res = await fetch("/api/model/save_config", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (res.ok) {
    $("btnSaveModelCfg").textContent = "Tersimpan!";
    setTimeout(() => { $("btnSaveModelCfg").textContent = "Simpan Model"; }, 1500);
    refreshStatus();
  }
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

// Tukar mana-mana fail gambar kepada PNG Lossless (quality=1.0) + skala sisi terpanjang (512px atau 384px)
function convertImageToLosslessPng(file, maxDim) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onerror = () => reject(new Error("Gagal membaca fail gambar."));
    reader.onload = () => {
      const img = new Image();
      img.onerror = () => reject(new Error("Format gambar tidak sah."));
      img.onload = () => {
        let w = img.naturalWidth || img.width;
        let h = img.naturalHeight || img.height;
        if (w > maxDim || h > maxDim) {
          if (w >= h) {
            h = Math.max(1, Math.round((h * maxDim) / w));
            w = maxDim;
          } else {
            w = Math.max(1, Math.round((w * maxDim) / h));
            h = maxDim;
          }
        }
        const canvas = document.createElement("canvas");
        canvas.width = w;
        canvas.height = h;
        const ctx = canvas.getContext("2d");
        ctx.imageSmoothingEnabled = true;
        ctx.imageSmoothingQuality = "high";
        ctx.drawImage(img, 0, 0, w, h);

        // PNG Lossless (quality = 1.0)
        const pngDataUrl = canvas.toDataURL("image/png", 1.0);
        const pngName = file.name.replace(/\.[^.]+$/, "") + `_${w}x${h}.png`;
        resolve({
          b64: pngDataUrl.split(",")[1],
          mime: "image/png",
          name: pngName,
          size_px: maxDim,
          dataUrl: pngDataUrl,
        });
      };
      img.src = reader.result;
    };
    reader.readAsDataURL(file);
  });
}

function renderPendingImages() {
  const bar = $("imagePreviewBar");
  $("vlmCountLabel").textContent = `${state.pendingImages.length} / 5 gambar`;
  if (state.pendingImages.length === 0) {
    bar.classList.add("hidden");
    bar.innerHTML = "";
    return;
  }
  bar.classList.remove("hidden");
  bar.innerHTML = "";
  state.pendingImages.forEach((item, idx) => {
    const chip = document.createElement("div");
    chip.className = "thumb-chip";
    chip.innerHTML = `
      <img src="${item.dataUrl}" />
      <span>${escapeHtml(item.name)}</span>
      <button type="button" data-idx="${idx}">x</button>
    `;
    chip.querySelector("button").addEventListener("click", () => {
      state.pendingImages.splice(idx, 1);
      renderPendingImages();
    });
    bar.appendChild(chip);
  });
}

function clearImages() {
  state.pendingImages = [];
  $("imageFileInput").value = "";
  renderPendingImages();
}

async function sendPrompt() {
  const prompt = $("promptInput").value.trim();
  if (!prompt) return;

  const imgsToSend = state.pendingImages.slice(0, 5);
  const metaLabel = imgsToSend.length > 0 ? `Dihantar (${imgsToSend.length} PNG Lossless)` : "Dihantar ke giliran";
  appendMessage("user", prompt, metaLabel, "", imgsToSend);
  $("promptInput").value = "";
  clearImages();

  const payload = {
    prompt,
    system_prompt: $("systemPromptInput").value,
    images: imgsToSend.map(({ b64, mime, name, size_px }) => ({ b64, mime, name, size_px })),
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

$("imageFileInput").addEventListener("change", async (e) => {
  const files = Array.from(e.target.files || []);
  if (!files.length) return;
  const maxDim = Number($("vlmResSelect").value) || 512;
  const slotsLeft = 5 - state.pendingImages.length;
  if (slotsLeft <= 0) {
    alert("Maksimum 5 gambar sahaja per muat naik.");
    e.target.value = "";
    return;
  }
  const selected = files.slice(0, slotsLeft);
  if (files.length > slotsLeft) {
    alert(`Hanya ${slotsLeft} gambar pertama diambil (had maksimum 5 gambar).`);
  }
  for (const f of selected) {
    try {
      const converted = await convertImageToLosslessPng(f, maxDim);
      state.pendingImages.push(converted);
    } catch (err) {
      alert(`Gagal memproses ${f.name}: ${err.message}`);
    }
  }
  e.target.value = "";
  renderPendingImages();
});

$("btnSaveModelCfg").addEventListener("click", saveCurrentModelSettings);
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
