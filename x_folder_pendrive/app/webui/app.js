const $ = (id) => document.getElementById(id);

let state = {
  presets: null,
  models: [],
  hw: null,
  initialized: false,
  pendingImages: [], // [{b64, mime: "image/png", name, size_px, dataUrl}]
  agentMode: "ask",
  activeWorkspace: null,
  modalBrowsePath: "",
  modalParentPath: "",
  currentTemplates: [],
  activeTaskId: null,
};

function updateCtxBadge(used, maxCtx) {
  const badge = $("ctxUsageBadge");
  if (!badge) return;
  const u = Number(used) || 0;
  const m = Math.max(1, Number(maxCtx) || 4096);
  const pct = Math.min(100, Math.round((u / m) * 100));
  badge.textContent = `CTX: ${u} / ${m} (${pct}%)`;
  badge.classList.remove("warn", "crit");
  if (pct >= 90) badge.classList.add("crit");
  else if (pct >= 75) badge.classList.add("warn");
}

async function stopActiveTask() {
  if (!state.activeTaskId) return;
  $("btnStopTask").disabled = true;
  $("btnStopTask").textContent = "Stopping...";
  try {
    await fetch(`/api/chat/stop/${state.activeTaskId}`, { method: "POST" });
  } catch (e) {
    console.error("Stop task error:", e);
  }
}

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
  $("maxStepsInput").addEventListener("input", () => {
    $("maxStepsVal").textContent = $("maxStepsInput").value;
  });
  $("maxToolsInput").addEventListener("input", () => {
    $("maxToolsVal").textContent = $("maxToolsInput").value;
  });
}

function clearActivePresetHighlight() {
  document.querySelectorAll(".preset-btn").forEach((b) => b.classList.remove("active"));
}

function setAgentMode(mode) {
  state.agentMode = mode;
  $("modeBadge").textContent = mode.toUpperCase();
  document.querySelectorAll(".mode-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.mode === mode);
  });

  const box = $("autoApproveBox");
  const stepsBox = $("maxStepsBox");
  const desc = $("modeDesc");
  if (mode === "ask") {
    box.classList.add("hidden");
    stepsBox.classList.add("hidden");
    desc.textContent = "ASK: Sembang biasa & VLM tanpa mengubah sebarang fail.";
  } else if (mode === "plan") {
    box.classList.add("hidden");
    stepsBox.classList.remove("hidden");
    desc.textContent = "PLAN: Model hanya boleh baca fail & merancang. Ubah suai fail disekat.";
  } else {
    box.classList.remove("hidden");
    stepsBox.classList.remove("hidden");
    desc.textContent = "ACT: Model boleh sunting fail & jalankan arahan mengikut kebenaran.";
  }
  syncMaxTokensForModeAndRam();
}

function syncMaxTokensForModeAndRam() {
  if (!state.presets || !state.presets.ram_profiles) return;
  const tier = $("ramTierSelect").value || "8";
  const prof = state.presets.ram_profiles[tier];
  if (!prof) return;
  const targetMax = state.agentMode === "ask"
    ? (prof.max_tokens_ask || 4096)
    : (prof.max_tokens_agent || 6144);
  $("maxTokensInput").value = String(targetMax);
}

function getAutoApproveFlags() {
  return {
    read_files: $("chkApproveRead").checked,
    edit_files: $("chkApproveEdit").checked,
    execute_commands: $("chkApproveExec").checked,
    fetch_web: $("chkApproveWeb").checked,
    use_mcp: $("chkApproveMcp").checked,
  };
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
  syncMaxTokensForModeAndRam();
}

function populatePromptTemplates(modelObj) {
  const sel = $("promptTemplateSelect");
  sel.innerHTML = "";
  const list = (modelObj && modelObj.prompt_templates) || [];
  state.currentTemplates = list;

  if (list.length === 0) {
    const opt = document.createElement("option");
    opt.value = "";
    opt.textContent = "Tiada fail .txt template (Guna System Prompt manual)";
    sel.appendChild(opt);
    return;
  }

  list.forEach((t, idx) => {
    const opt = document.createElement("option");
    opt.value = String(idx);
    opt.textContent = `${t.label} [${t.key}]`;
    sel.appendChild(opt);
  });
  $("systemPromptInput").value = list[0].prompt;
}

function applySelectedModelProfile(modelId) {
  const m = state.models.find((x) => x.id === modelId);
  if (!m) return;
  populatePromptTemplates(m);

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

function updateWorkspaceHistoryDropdown(paths, activeWs) {
  const sel = $("wsHistorySelect");
  sel.innerHTML = `<option value="">-- Sejarah Folder Tersimpan (${paths.length}) --</option>`;
  paths.forEach((p) => {
    const opt = document.createElement("option");
    opt.value = p;
    opt.textContent = p;
    if (activeWs && p === activeWs) opt.selected = true;
    sel.appendChild(opt);
  });
}

function renderWorkspaceTree(treeItems, wsPath) {
  const box = $("wsTreeList");
  const st = $("wsTreeStatus");
  box.innerHTML = "";
  if (!wsPath) {
    st.textContent = "Tiada folder dibuka (Pendrive dikunci).";
    return;
  }
  st.textContent = `Aktif: ${wsPath} (${treeItems.length} item)`;
  treeItems.forEach((item) => {
    const div = document.createElement("div");
    div.className = `tree-item ${item.type}`;
    const indent = "&nbsp;".repeat(Math.max(0, (item.depth - 1) * 3));
    const icon = item.type === "dir" ? "[DIR]" : "";
    const size = item.type === "file" ? `${item.size_kb}KB` : "";
    div.innerHTML = `<span>${indent}${icon} ${escapeHtml(item.name)}</span><span class="muted">${size}</span>`;
    div.title = "Klik untuk rujuk laluan fail ini dalam arahan";
    div.addEventListener("click", () => {
      const cur = $("promptInput").value;
      const refTag = `@${item.rel_path} `;
      $("promptInput").value = cur ? `${cur} ${refTag}` : `Sila semak fail ${refTag}`;
      $("promptInput").focus();
    });
    box.appendChild(div);
  });
}

async function selectWorkspacePath(rawPath) {
  if (!rawPath || !rawPath.trim()) return;
  try {
    const res = await fetch("/api/workspace/select", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: rawPath.trim() }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal membuka folder.");
    state.activeWorkspace = data.workspace;
    $("wsPathInput").value = data.workspace;
    updateWorkspaceHistoryDropdown(data.saved_workspaces || [], data.workspace);
    renderWorkspaceTree(data.tree || [], data.workspace);
  } catch (err) {
    alert(err.message);
  }
}

async function openFolderBrowser(startPath = "") {
  try {
    const res = await fetch(`/api/workspace/browse?path=${encodeURIComponent(startPath)}`);
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal membaca direktori.");

    state.modalBrowsePath = data.current || "";
    state.modalParentPath = data.parent || "";
    $("modalCurrentPath").textContent = data.current || "Pilih Pemacu / Direktori Asas:";

    const list = $("modalDirList");
    list.innerHTML = "";
    (data.dirs || []).forEach((d) => {
      const div = document.createElement("div");
      div.className = "modal-dir";
      div.textContent = `[DIR] ${d.name}`;
      div.addEventListener("click", () => openFolderBrowser(d.path));
      list.appendChild(div);
    });
    $("folderModal").classList.remove("hidden");
  } catch (err) {
    alert(err.message);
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
    updateCtxBadge(data.ctx_used || 0, data.ctx_max || Number($("ctxSelect").value) || 4096);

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

      $("promptTemplateSelect").addEventListener("change", () => {
        const idx = Number($("promptTemplateSelect").value);
        if (state.currentTemplates[idx]) {
          $("systemPromptInput").value = state.currentTemplates[idx].prompt;
        }
      });

      $("ramTierSelect").addEventListener("change", () => {
        applyRamTierPreset($("ramTierSelect").value, hw.has_gpu);
      });

      document.querySelectorAll(".preset-btn").forEach((btn) => {
        btn.addEventListener("click", () => applyParamPreset(btn.dataset.preset));
      });

      document.querySelectorAll(".mode-btn").forEach((btn) => {
        btn.addEventListener("click", () => setAgentMode(btn.dataset.mode));
      });

      updateWorkspaceHistoryDropdown(data.saved_workspaces || [], data.active_workspace);
      if (data.active_workspace) {
        selectWorkspacePath(data.active_workspace);
      }
      state.initialized = true;
      syncMaxTokensForModeAndRam();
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

function renderTodoHtml(todoItems, isLive = false) {
  if (!todoItems || todoItems.length === 0) return "";
  const doneCnt = todoItems.filter((x) => x.status === "done").length;
  const rows = todoItems.map((it) => {
    const tag = it.status === "done" ? "[OK]" : it.status === "error" ? "[ERR]" : "[RUN]";
    return `<div class="todo-row"><span class="todo-st-${it.status}">${tag}</span><span>Step ${it.step}: ${escapeHtml(it.label)}</span></div>`;
  }).join("");
  const hdr = `<div class="todo-title"><span>To-Do Execution Checklist</span><span>${doneCnt}/${todoItems.length} siap</span></div>`;
  if (isLive) {
    return `<div class="todo-box">${hdr}${rows}</div>`;
  }
  return `<details class="todo-box" open><summary style="cursor:pointer;font-weight:700;color:#93c5fd;">To-Do Execution Checklist (${doneCnt}/${todoItems.length} siap)</summary><div style="margin-top:5px;">${rows}</div></details>`;
}

function renderTerminalConsoleHtml(toolLogs) {
  if (!toolLogs || toolLogs.length === 0) return "";
  const termLogs = toolLogs.filter((l) => l.tool === "run_terminal");
  if (termLogs.length === 0) return "";
  const blocks = termLogs.map((l) => {
    const r = l.result || {};
    const sh = r.shell || "shell";
    const rc = r.returncode !== undefined ? ` (exit ${r.returncode})` : "";
    const out = [r.stdout, r.stderr, r.error].filter(Boolean).join("\n").trim() || "(Tiada output teks)";
    return `<div style="margin-bottom:6px;"><div class="term-head">$ [${escapeHtml(sh)}] ${escapeHtml(l.args.command || "")}${escapeHtml(rc)}</div><div class="term-out">${escapeHtml(out)}</div></div>`;
  }).join("");
  return `<div class="term-console">${blocks}</div>`;
}

function appendMessage(role, text, meta = "", thought = "", imgList = [], extraOpts = {}) {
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
  if (extraOpts.todoItems && extraOpts.todoItems.length > 0) {
    html += renderTodoHtml(extraOpts.todoItems, false);
  }
  if (extraOpts.toolLogs && extraOpts.toolLogs.length > 0) {
    html += renderTerminalConsoleHtml(extraOpts.toolLogs);
    const logsTxt = extraOpts.toolLogs.map((l) => `[${l.tool}] ${JSON.stringify(l.args)} -> ${JSON.stringify(l.result).slice(0, 260)}`).join("\n");
    html += `<details class="thought-box"><summary>Log Terperinci Tools (${extraOpts.toolLogs.length} panggilan)</summary><div>${escapeHtml(logsTxt)}</div></details>`;
  }
  html += `<div class="msg-body">${escapeHtml(text)}</div>`;

  // Jika selesai dalam mod PLAN, sediakan butang pintas manual untuk tukar ke ACT mode
  if (extraOpts.showSwitchToAct) {
    html += `
      <div class="plan-switch-bar">
        <span class="muted">Pelan selesai. Setuju untuk laksana perubahan fail?</span>
        <button type="button" class="btn-primary btn-xs btn-switch-act">Tukar ke ACT Mode</button>
      </div>
    `;
  }

  if (meta) {
    html += `<div class="msg-meta"><span>${escapeHtml(meta)}</span></div>`;
  }
  div.innerHTML = html;

  const switchBtn = div.querySelector(".btn-switch-act");
  if (switchBtn) {
    switchBtn.addEventListener("click", () => {
      setAgentMode("act");
      $("promptInput").value = "Sila laksanakan pelan di atas sekarang.";
      $("promptInput").focus();
    });
  }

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

  const currentMode = state.agentMode;
  const imgsToSend = state.pendingImages.slice(0, 5);
  const metaLabel = `[${currentMode.toUpperCase()}]` + (imgsToSend.length > 0 ? ` (${imgsToSend.length} PNG Lossless)` : "");
  appendMessage("user", prompt, metaLabel, "", imgsToSend);
  $("promptInput").value = "";
  clearImages();

  const payload = {
    prompt,
    system_prompt: $("systemPromptInput").value,
    images: imgsToSend.map(({ b64, mime, name, size_px }) => ({ b64, mime, name, size_px })),
    agent_mode: currentMode,
    auto_approve: getAutoApproveFlags(),
    workspace_path: state.activeWorkspace,
    max_steps: Number($("maxStepsInput").value) || 15,
    max_tools_per_step: Number($("maxToolsInput").value) || 15,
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

  state.activeTaskId = job.task_id;
  $("btnStopTask").disabled = false;
  $("btnStopTask").textContent = "Stop";
  $("btnStopTask").classList.remove("hidden");

  const placeholder = appendMessage("assistant", "Menunggu giliran dalam barisan...", `ID: ${job.task_id}`);
  refreshStatus();

  let renderedApprovalKey = "";
  const poll = setInterval(async () => {
    const r = await fetch(`/api/chat/task/${job.task_id}`);
    const st = await r.json();
    const bodyEl = placeholder.querySelector(".msg-body");
    if (st.ctx_max) updateCtxBadge(st.ctx_used || 0, st.ctx_max);

    if (st.status === "running") {
      renderedApprovalKey = "";
      const stepLabel = currentMode === "ask"
        ? "Sedang berfikir & menjana jawapan..."
        : `Langkah ${st.current_step || 1} / ${st.max_steps || 10} (${currentMode.toUpperCase()})...`;

      let liveHtml = "";
      if (st.thought) {
        liveHtml += `<details class="thought-box" open><summary>Proses Berfikir (Langsung)</summary><div>${escapeHtml(st.thought)}</div></details>`;
      }
      if (st.todo_items && st.todo_items.length > 0) {
        liveHtml += renderTodoHtml(st.todo_items, true);
      }
      if (st.tool_logs && st.tool_logs.length > 0) {
        liveHtml += renderTerminalConsoleHtml(st.tool_logs);
      }
      const liveText = (currentMode === "ask" && st.answer) ? st.answer : stepLabel;
      liveHtml += `<div>${escapeHtml(liveText)}</div>`;
      bodyEl.innerHTML = liveHtml;
      $("chatStream").scrollTop = $("chatStream").scrollHeight;
    } else if (st.status === "awaiting_approval" && st.pending_tool) {
      const key = `${st.pending_tool.name}:${JSON.stringify(st.pending_tool.arguments)}`;
      if (renderedApprovalKey !== key) {
        renderedApprovalKey = key;
        bodyEl.innerHTML = `
          <div class="approval-card">
            <strong>Kelulusan Diperlukan (ACT Mode):</strong> <code>${escapeHtml(st.pending_tool.name)}</code>
            <pre>${escapeHtml(JSON.stringify(st.pending_tool.arguments, null, 2))}</pre>
            <div style="display:flex;gap:8px;">
              <button type="button" class="btn-primary btn-xs" id="btnAppYes_${job.task_id}">Luluskan</button>
              <button type="button" class="btn-danger btn-xs" id="btnAppNo_${job.task_id}">Tolak</button>
            </div>
          </div>
        `;
        $(`btnAppYes_${job.task_id}`).addEventListener("click", async () => {
          await fetch(`/api/chat/approve/${job.task_id}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ approved: true }),
          });
        });
        $(`btnAppNo_${job.task_id}`).addEventListener("click", async () => {
          await fetch(`/api/chat/approve/${job.task_id}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ approved: false }),
          });
        });
      }
    } else if (st.status === "done" || st.status === "stopped") {
      clearInterval(poll);
      if (state.activeTaskId === job.task_id) {
        state.activeTaskId = null;
        $("btnStopTask").classList.add("hidden");
      }
      placeholder.remove();
      const statusTag = st.status === "stopped" ? "DIHENTIKAN • " : "";
      appendMessage(
        "assistant",
        st.answer || "(Tugasan dihentikan.)",
        `${statusTag}${st.tokens_per_sec} tok/s • ${job.task_id}`,
        st.thought,
        [],
        { toolLogs: st.tool_logs || [], todoItems: st.todo_items || [], showSwitchToAct: currentMode === "plan" && st.status === "done" }
      );
      if (state.activeWorkspace && currentMode === "act") {
        selectWorkspacePath(state.activeWorkspace);
      }
      refreshStatus();
    } else if (st.status === "error") {
      clearInterval(poll);
      if (state.activeTaskId === job.task_id) {
        state.activeTaskId = null;
        $("btnStopTask").classList.add("hidden");
      }
      bodyEl.textContent = "Ralat: " + st.error;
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

// Pengikatan acara Zon 1 & Zon 2
$("btnWsSet").addEventListener("click", () => selectWorkspacePath($("wsPathInput").value));
$("wsPathInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    e.preventDefault();
    selectWorkspacePath($("wsPathInput").value);
  }
});
$("wsHistorySelect").addEventListener("change", () => {
  if ($("wsHistorySelect").value) {
    selectWorkspacePath($("wsHistorySelect").value);
  }
});
$("btnRefreshTree").addEventListener("click", () => {
  if (state.activeWorkspace) selectWorkspacePath(state.activeWorkspace);
});
$("btnWsBrowse").addEventListener("click", () => openFolderBrowser(state.activeWorkspace || ""));
$("btnCloseModal").addEventListener("click", () => $("folderModal").classList.add("hidden"));
$("btnModalUp").addEventListener("click", () => openFolderBrowser(state.modalParentPath));
$("btnSelectModalFolder").addEventListener("click", () => {
  if (state.modalBrowsePath) {
    $("folderModal").classList.add("hidden");
    selectWorkspacePath(state.modalBrowsePath);
  }
});

$("btnSaveModelCfg").addEventListener("click", saveCurrentModelSettings);
$("btnLoadModel").addEventListener("click", loadSelectedModel);
$("btnStopModel").addEventListener("click", stopModel);
$("btnResetKv").addEventListener("click", resetContext);
$("btnStopTask").addEventListener("click", stopActiveTask);
$("btnSend").addEventListener("click", sendPrompt);
$("promptInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendPrompt();
  }
});

bindSliders();
setAgentMode("ask");
refreshStatus();
setInterval(refreshStatus, 2500);
