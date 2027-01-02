// @ts-check
/**
 * Pembantu DOM pantas untuk Vanilla JS (tanpa ralat null/HTMLElement dalam checkJs)
 * @param {string} id
 * @returns {any}
 */
const $ = (id) => document.getElementById(id);

/** @type {any} */
let state = {
  presets: null,
  models: [],
  hw: null,
  initialized: false,
  pendingImages: [],
  agentMode: "ask",
  activeWorkspace: null,
  modalBrowsePath: "",
  modalParentPath: "",
  currentTemplates: [],
  activeTaskId: null,
  sessionLog: [],
  previewFile: null,
  lastDiagData: null,
  lowRamWarnedModels: {},
  pendingLoadBypassWarn: false,
};

/** @type {Record<string, string>} */
const QUICK_PROMPTS = {
  audit: "Sila audit kod dalam workspace aktif ini, senaraikan sebarang ralat sintaks, bug logik, atau kelemahan keselamatan secara terperinci tanpa mengubah fail dahulu.",
  fix: "Sila semak ralat yang berlaku dalam workspace aktif, baca fail berkaitan, baiki punca sebenar secara bersih, dan jalankan ujian pengesahan.",
  translate: "Terjemahkan dan ringkaskan kandungan berikut ke dalam Bahasa Melayu yang jelas, padat, dan tersusun dalam bentuk poin utama:",
  vision: "Baca semua teks, metrik, ralat, dan elemen penting dalam gambar yang dilampirkan secara terperinci dan tersusun.",
};

/**
 * @param {number} used
 * @param {number} maxCtx
 */
function updateCtxBadge(used, maxCtx) {
  const badge = $("ctxUsageBadge");
  if (!badge) return;
  const u = Number(used) || 0;
  const m = Math.max(1, Number(maxCtx) || 4096);
  const pct = Math.min(100, Math.round((u / m) * 100));
  badge.textContent = `CTX: ${u.toLocaleString("en-US")} / ${m.toLocaleString("en-US")} (${pct}%)`;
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
      updateParamSummaryBar();
    });
  });
  ["topKInput", "maxTokensInput", "thinkingCheck"].forEach((id) => {
    $(id).addEventListener("change", () => {
      clearActivePresetHighlight();
      updateParamSummaryBar();
    });
  });
  $("maxStepsInput").addEventListener("input", () => {
    $("maxStepsVal").textContent = $("maxStepsInput").value;
  });
  $("maxToolsInput").addEventListener("input", () => {
    $("maxToolsVal").textContent = $("maxToolsInput").value;
  });
}

function updateParamSummaryBar() {
  const bar = $("paramSummaryBar");
  if (!bar) return;
  const t = $("tempInput").value;
  const p = $("topPInput").value;
  const k = $("topKInput").value;
  const pp = $("ppInput").value;
  const th = $("thinkingCheck").checked ? "Th:ON" : "Th:OFF";
  bar.textContent = `T:${t} | P:${p} | K:${k} | PP:${pp} | ${th}`;
}

function clearActivePresetHighlight() {
  document.querySelectorAll(".preset-btn").forEach((b) => b.classList.remove("active"));
}

/** @param {string} mode */
function setAgentMode(mode) {
  state.agentMode = mode;
  $("modeBadge").textContent = mode.toUpperCase();
  document.querySelectorAll(".mode-btn").forEach((/** @type {any} */ btn) => {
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

/** @param {any} [modelObj] */
function getActiveModelPresetsMap(modelObj) {
  const m = modelObj || state.models.find((/** @type {any} */ x) => x.id === $("modelSelect").value);
  if (m && m.model_presets && m.model_presets.presets && Object.keys(m.model_presets.presets).length > 0) {
    return m.model_presets.presets;
  }
  return (state.presets && state.presets.param_presets) ? state.presets.param_presets : {};
}

/** @param {any} modelObj */
function renderModelPresetButtons(modelObj) {
  const box = $("presetButtons");
  const lbl = $("presetOwnerLabel");
  if (!box) return;
  box.innerHTML = "";

  const mp = (modelObj && modelObj.model_presets) ? modelObj.model_presets : {};
  const shortName = mp.short_name || (modelObj ? modelObj.name : "Model");
  if (lbl) lbl.textContent = `Preset Pantas (${shortName})`;

  const pmap = getActiveModelPresetsMap(modelObj);
  Object.entries(pmap).forEach(([key, cfg]) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "preset-btn";
    btn.dataset.preset = key;
    btn.textContent = String(/** @type {any} */ (cfg).label || key);
    btn.addEventListener("click", () => applyParamPreset(key, modelObj));
    box.appendChild(btn);
  });
}

/**
 * @param {string} presetKey
 * @param {any} [modelObj]
 */
function applyParamPreset(presetKey, modelObj) {
  const targetModel = modelObj || (state.activeEngineTab === "cloud"
    ? state.models.find((/** @type {any} */ x) => x.is_cloud_hybrid)
    : undefined);
  const pmap = getActiveModelPresetsMap(targetModel);
  const p = pmap[presetKey];
  if (!p) return;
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

  document.querySelectorAll(".preset-btn").forEach((/** @type {any} */ btn) => {
    btn.classList.toggle("active", btn.dataset.preset === presetKey);
  });
  updateParamSummaryBar();
}

/**
 * @param {string} tierKey
 * @param {boolean} hasGpu
 */
/**
 * Kira bilangan thread CPU mengikut mod dropdown ('auto' | '50' | '75' | '90' | '100' | 'custom')
 * @param {string} mode
 * @param {boolean} gpuOn
 */
function computeThreadsForMode(mode, gpuOn) {
  const hw = state.hw || { physical_cores: 4, logical_threads: 4 };
  const phys = Math.max(1, Number(hw.physical_cores) || 4);
  const logi = Math.max(phys, Number(hw.logical_threads) || phys);
  if (mode === "50") return phys;
  if (mode === "75") return Math.max(1, Math.min(logi, Math.round(logi * 0.75)));
  if (mode === "90") return Math.max(1, Math.min(logi, Math.round(logi * 0.90)));
  if (mode === "100") return logi;
  if (mode === "auto") {
    return phys;
  }
  return Math.max(1, Math.min(logi, Number($("threadsInput").value) || phys));
}

/**
 * Kira nilai pratonton GPU Layers (-ngl) mengikut VRAM (>=3000MB) dan saiz fail model
 * @param {boolean} gpuOn
 * @param {string} nglMode
 * @param {any} modelObj
 */
function computeNglForMode(gpuOn, nglMode, modelObj) {
  if (!gpuOn) return 0;
  if (nglMode === "auto") {
    const hw = state.hw || { vram_mb: 0 };
    const vramMb = Number(hw.vram_mb) || 0;
    if (vramMb < 3000) return 0;
    const sizeGb = modelObj ? Number(modelObj.size_gb) || 2.5 : 2.5;
    const effCtx = Number($("ctxSelect").value) || 4096;
    const weightMb = sizeGb * 1024;
    const kvPer1k = sizeGb < 2.5 ? 18 : (sizeGb < 4.0 ? 32 : 48);
    const kvEstMb = (effCtx / 1024) * kvPer1k;
    const freeForWeightsMb = vramMb - 750 - kvEstMb;
    if (freeForWeightsMb < 400) return 0;
    if (freeForWeightsMb >= weightMb) return 99;
    const estLayers = sizeGb >= 3.8 ? 28 : 36;
    const ratio = Math.max(0.20, Math.min(0.70, freeForWeightsMb / Math.max(1024, weightMb)));
    return Math.max(6, Math.round(estLayers * ratio));
  }
  if (nglMode === "custom") {
    return Math.max(0, Number($("nglInput").value) || 0);
  }
  return Math.max(0, Number(nglMode) || 0);
}

/** @param {any} [modelObj] */
function syncHardwareControlsUI(modelObj) {
  const gpuOn = $("gpuEnabledCheck").checked;
  $("gpuToggleLabel").textContent = gpuOn ? "Aktif" : "Tak Aktif";
  $("nglPresetSelect").disabled = !gpuOn;
  $("nglInput").disabled = !gpuOn;

  const nglMode = $("nglPresetSelect").value || "auto";
  const calcNgl = computeNglForMode(gpuOn, nglMode, modelObj);
  $("nglInput").value = String(calcNgl);

  const tMode = $("threadsPresetSelect").value || "auto";
  if (tMode !== "custom") {
    const calcT = computeThreadsForMode(tMode, gpuOn);
    $("threadsInput").value = String(calcT);
    $("threadsVal").textContent = String(calcT);
  } else {
    $("threadsVal").textContent = String($("threadsInput").value);
  }
}

/**
 * Semak sama ada komputer RAM <= 8GB dan model berat (>=7B / >3.8GB)
 * @param {any} modelObj
 */
function isHeavyModelOnLowRam(modelObj) {
  if (!modelObj || !state.hw) return false;
  const totalRam = Number(state.hw.total_ram_gb) || 16;
  if (totalRam > 9.0) return false;
  const nm = String(modelObj.name || "").toLowerCase();
  const sz = Number(modelObj.size_gb) || 0;
  return sz > 3.8 || /(7b|8b|9b|12b|13b|14b)/.test(nm);
}

/**
 * Tetapkan semula kawalan perkakasan & parameter ke profil lalai perkakasan khas untuk model ini
 * @param {any} modelObj
 */
function resetControlsToHardwareDefault(modelObj) {
  const hw = state.hw || { recommended_ram_tier: "8", has_gpu: false };
  const tierKey = String(hw.recommended_ram_tier || "8");
  const mp = (modelObj && modelObj.model_presets) ? modelObj.model_presets : {};
  const supportsMtp = mp.supports_mtp !== undefined ? Boolean(mp.supports_mtp) : Boolean(modelObj && modelObj.has_mtp);

  $("ramTierSelect").value = tierKey;
  if (state.presets && state.presets.ram_profiles[tierKey]) {
    const p = state.presets.ram_profiles[tierKey];
    const maxCtx = Number(mp.max_ctx || 0);
    const targetCtx = (maxCtx > 0 && Number(p.ctx_size) > maxCtx) ? maxCtx : Number(p.ctx_size);
    $("ctxSelect").value = String(targetCtx);
    $("mmapCheck").checked = Boolean(p.use_mmap);
    $("mtpCheck").disabled = !supportsMtp;
    $("mtpCheck").checked = supportsMtp ? Boolean(p.mtp_default) : false;
  }
  const supportsVision = mp.supports_vision !== false;
  const isBuiltinMtp = isBuiltinMtpModel(modelObj);
  if (isBuiltinMtp) {
    $("mtpCheck").disabled = false;
    $("mtpCheck").checked = true;
    $("visionCheck").checked = false;
    $("visionCheck").disabled = !supportsVision;
  } else {
    $("visionCheck").checked = supportsVision;
    $("visionCheck").disabled = !supportsVision;
  }
  $("gpuEnabledCheck").checked = Boolean(hw.has_gpu);
  $("nglPresetSelect").value = "auto";
  $("threadsPresetSelect").value = "auto";
  syncHardwareControlsUI(modelObj);

  const pmap = getActiveModelPresetsMap(modelObj);
  const firstKey = Object.keys(pmap)[0] || "sampling_default";
  const defPreset = (mp.default_preset && pmap[mp.default_preset]) ? mp.default_preset : firstKey;
  applyParamPreset(defPreset);
  syncMaxTokensForModeAndRam();
  updateParamSummaryBar();
}

/**
 * @param {string} tierKey
 * @param {boolean} hasGpu
 */
function applyRamTierPreset(tierKey, hasGpu) {
  if (!state.presets || !state.presets.ram_profiles[tierKey]) return;
  const p = state.presets.ram_profiles[tierKey];
  const curModel = state.models.find((/** @type {any} */ x) => x.id === $("modelSelect").value);
  const curMp = (curModel && curModel.model_presets) ? curModel.model_presets : {};
  const maxCtx = Number(curMp.max_ctx || 0);
  const targetCtx = (maxCtx > 0 && Number(p.ctx_size) > maxCtx) ? maxCtx : Number(p.ctx_size);
  $("ctxSelect").value = String(targetCtx);
  $("mmapCheck").checked = Boolean(p.use_mmap);
  $("mtpCheck").checked = Boolean(p.mtp_default);
  if (!hasGpu) {
    $("gpuEnabledCheck").checked = false;
  }
  syncHardwareControlsUI(curModel);
  syncMaxTokensForModeAndRam();
}

/** @param {any} modelObj
 *  @param {string} [preserveVal] */
function populatePromptTemplates(modelObj, preserveVal) {
  const sel = $("promptTemplateSelect");
  sel.innerHTML = "";
  const list = (modelObj && modelObj.prompt_templates) || [];
  state.currentTemplates = list;
  const customList = Array.isArray(state.customTemplates) ? state.customTemplates : [];

  if (list.length === 0 && customList.length === 0) {
    const opt = document.createElement("option");
    opt.value = "";
    opt.textContent = "Tiada fail .txt template (Guna System Prompt manual)";
    sel.appendChild(opt);
    return;
  }

  if (list.length > 0) {
    const gBase = document.createElement("optgroup");
    gBase.label = "Template Asas (.txt Model)";
    list.forEach((/** @type {any} */ t, /** @type {number} */ idx) => {
      const opt = document.createElement("option");
      opt.value = String(idx);
      opt.textContent = `${t.label} [${t.key}]`;
      gBase.appendChild(opt);
    });
    sel.appendChild(gBase);
  }

  if (customList.length > 0) {
    const gUser = document.createElement("optgroup");
    gUser.label = `Template Pengguna (${customList.length}/10)`;
    customList.forEach((/** @type {any} */ c) => {
      const opt = document.createElement("option");
      opt.value = `custom:${c.id}`;
      opt.textContent = `★ ${c.title}`;
      gUser.appendChild(opt);
    });
    sel.appendChild(gUser);
  }

  if (preserveVal) {
    sel.value = preserveVal;
  }
  if (sel.value && sel.value.startsWith("custom:")) {
    const cid = Number(sel.value.slice(7));
    const found = customList.find((/** @type {any} */ x) => Number(x.id) === cid);
    if (found) {
      $("systemPromptInput").value = found.prompt;
      return;
    }
  }
  if (list.length > 0 && !preserveVal) {
    $("systemPromptInput").value = list[0].prompt;
  }
}

/** @param {string} modelId */
function applySelectedModelProfile(modelId) {
  const m = state.models.find((/** @type {any} */ x) => x.id === modelId);
  if (!m) return;
  const mp = m.model_presets || {};
  const supportsThinking = mp.supports_thinking !== false;
  const supportsVision = mp.supports_vision !== false;
  const allowedModes = Array.isArray(mp.allowed_modes) && mp.allowed_modes.length > 0
    ? mp.allowed_modes.map((/** @type {any} */ x) => String(x).toLowerCase())
    : ["ask", "plan", "act"];
  const thinkTag = mp.think_tag || "<|think|>";
  const supportsMtp = mp.supports_mtp !== undefined ? Boolean(mp.supports_mtp) : Boolean(m.has_mtp);

  if ($("thinkingToggleLabel")) {
    $("thinkingToggleLabel").textContent = supportsThinking
      ? `Aktifkan Thinking Mode (${thinkTag})`
      : "Thinking Mode tidak disokong (Model Teks Sahaja)";
  }
  $("thinkingCheck").disabled = !supportsThinking;
  if (!supportsThinking) $("thinkingCheck").checked = false;

  $("mtpCheck").disabled = !supportsMtp;
  if (!supportsMtp) $("mtpCheck").checked = false;

  $("visionCheck").disabled = !supportsVision;
  if (!supportsVision) $("visionCheck").checked = false;
  const imgInput = $("imageFileInput");
  if (imgInput) {
    imgInput.disabled = !supportsVision;
    const attachLbl = imgInput.closest(".btn-attach");
    if (attachLbl) attachLbl.classList.toggle("hidden", !supportsVision);
  }
  const qpVision = document.querySelector('.qp-btn[data-qp="vision"]');
  if (qpVision) qpVision.classList.toggle("hidden", !supportsVision);
  ["vlmLabelSpan", "vlmResSelect", "vlmCountLabel"].forEach((id) => {
    const el = $(id);
    if (el) el.classList.toggle("hidden", !supportsVision);
  });
  if (!supportsVision && typeof clearImages === "function") clearImages();

  document.querySelectorAll(".mode-btn").forEach((/** @type {any} */ btn) => {
    const mKey = String(btn.dataset.mode || "").toLowerCase();
    const ok = allowedModes.includes(mKey);
    btn.disabled = !ok;
    btn.classList.toggle("hidden", !ok);
  });
  if (!allowedModes.includes(String(state.agentMode || "").toLowerCase())) {
    const fallbackMode = (mp.default_mode && allowedModes.includes(String(mp.default_mode).toLowerCase()))
      ? String(mp.default_mode).toLowerCase()
      : allowedModes[0];
    setAgentMode(fallbackMode);
  }

  const maxCtxLimit = Number(mp.max_ctx || 0);
  const ctxSel = $("ctxSelect");
  if (ctxSel) {
    Array.from(ctxSel.options).forEach((opt) => {
      const v = Number(opt.value || 0);
      opt.disabled = maxCtxLimit > 0 && v > maxCtxLimit;
    });
    if (maxCtxLimit > 0 && Number(ctxSel.value || 0) > maxCtxLimit) {
      ctxSel.value = String(maxCtxLimit);
    }
  }

  renderModelPresetButtons(m);
  populatePromptTemplates(m);

  // Pengasingan 100% per model: muatkan profil tersimpan khas model ini, atau reset bersih ke lalai perkakasan
  if (m.saved_profile) {
    const rc = m.saved_profile.runtime_cfg || {};
    const lp = m.saved_profile.llm_params || {};
    if (rc.ram_tier) $("ramTierSelect").value = String(rc.ram_tier);
    $("gpuEnabledCheck").checked = rc.gpu_enabled !== undefined ? Boolean(rc.gpu_enabled) : (Number(rc.ngl) > 0);
    $("nglPresetSelect").value = rc.ngl_mode ? String(rc.ngl_mode) : (rc.ngl !== undefined ? "custom" : "auto");
    if (rc.ngl !== undefined) $("nglInput").value = String(rc.ngl);

    $("threadsPresetSelect").value = rc.threads_mode ? String(rc.threads_mode) : (rc.threads ? "custom" : "auto");
    if (rc.threads) {
      $("threadsInput").value = String(rc.threads);
      $("threadsVal").textContent = String(rc.threads);
    }
    syncHardwareControlsUI(m);

    if (rc.ctx_size) { const cv = Number(rc.ctx_size); $("ctxSelect").value = String(maxCtxLimit > 0 && cv > maxCtxLimit ? maxCtxLimit : cv); }
    if (rc.use_mtp !== undefined) $("mtpCheck").checked = Boolean(rc.use_mtp);
    if (rc.use_vision !== undefined) $("visionCheck").checked = supportsVision ? Boolean(rc.use_vision) : false;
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
    if (lp.thinking_mode !== undefined) $("thinkingCheck").checked = supportsThinking ? Boolean(lp.thinking_mode) : false;
    updateParamSummaryBar();
  } else {
    resetControlsToHardwareDefault(m);
  }

  // Paparkan popup amaran lembut jika RAM <= 8GB dan pengguna memilih model berat (>=7B)
  if (isHeavyModelOnLowRam(m) && !state.lowRamWarnedModels[m.id]) {
    state.lowRamWarnedModels[m.id] = true;
    $("lowRamModalMsg").textContent =
      `Model "${m.name}" (${m.size_gb} GB) tergolong dalam model berat (7B ke atas) dan kurang serasi pada komputer dengan ${state.hw.total_ram_gb} GB RAM. Sila tambah RAM jika ingin mencubanya, atau pilih model ringan (4B ke bawah) untuk prestasi stabil.`;
    $("lowRamModal").classList.remove("hidden");
  }
}

/**
 * @param {string[]} paths
 * @param {string | null} activeWs
 */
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

// 1. PRATONTON FAIL WORKSPACE & LIVE HTML PREVIEW
/** @param {string} relPath */
async function openWorkspaceFilePreview(relPath) {
  try {
    const res = await fetch(`/api/workspace/file?rel_path=${encodeURIComponent(relPath)}`);
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal membaca fail.");

    state.previewFile = data;
    $("previewFileTitle").textContent = data.rel_path;
    const kb = (data.size_bytes / 1024).toFixed(1);
    $("previewFileMeta").textContent = `${kb} KB` + (data.truncated ? " (Dipaparkan 256KB pertama)" : "");
    renderCodeMirror6Preview($("previewRawBox"), data.content || "", data.rel_path || data.name || "", data.size_bytes || 0);

    const btnHtml = $("btnTabHtml");
    const btnRaw = $("btnTabRaw");
    const rawBox = $("previewRawBox");
    const iframe = $("previewHtmlFrame");

    rawBox.classList.remove("hidden");
    iframe.classList.add("hidden");
    btnRaw.classList.add("active");
    btnHtml.classList.remove("active");

    const btnPrevRefresh = $("btnPreviewRefresh");
    const btnPrevNewTab = $("btnPreviewNewTab");
    const sizeGroup = $("previewSizeGroup");
    const vpWrap = $("previewViewportWrap");
    if (typeof /** @type {any} */ (window).__resetPreviewErrors === "function") /** @type {any} */ (window).__resetPreviewErrors();
    if (vpWrap) vpWrap.classList.add("hidden");
    if (data.is_html) {
      const safeRel = String(data.rel_path || "").replace(/\\/g, "/").replace(/^\/+/, "");
      const previewUrl = "/preview/" + safeRel.split("/").map(encodeURIComponent).join("/");
      state.previewUrl = previewUrl;
      btnHtml.classList.remove("hidden");
      if (btnPrevRefresh) btnPrevRefresh.classList.remove("hidden");
      if (btnPrevNewTab) btnPrevNewTab.classList.remove("hidden");
      if (sizeGroup) sizeGroup.classList.remove("hidden");
      iframe.removeAttribute("srcdoc");
      iframe.src = previewUrl;
    } else {
      state.previewUrl = "";
      btnHtml.classList.add("hidden");
      if (btnPrevRefresh) btnPrevRefresh.classList.add("hidden");
      if (btnPrevNewTab) btnPrevNewTab.classList.add("hidden");
      if (sizeGroup) sizeGroup.classList.add("hidden");
      iframe.src = "about:blank";
    }
    $("filePreviewModal").classList.remove("hidden");
  } catch (/** @type {any} */ err) {
    alert(err.message || String(err));
  }
}

/** @type {Set<string>} */
const wsExpandedDirs = new Set();
/** @type {any[]} */
let wsLastTreeItems = [];
/** @type {string | null} */
let wsLastRootPath = null;
/** @type {string | null} */
let wsSelectedRelPath = null;

/**
 * @param {string} wsPath
 * @param {string} relPath
 * @returns {string}
 */
function joinFullWorkspacePath(wsPath, relPath) {
  const base = String(wsPath || "").replace(/[\\/]+$/, "");
  const isWin = /^[a-zA-Z]:/.test(base) || base.includes("\\");
  const cleanRel = String(relPath || "").replace(/^[\\/]+/, "");
  if (!cleanRel) return base;
  return isWin
    ? `${base}\\${cleanRel.replace(/\//g, "\\")}`
    : `${base}/${cleanRel.replace(/\\/g, "/")}`;
}

/**
 * @param {string} text
 * @param {string} toastMsg
 */
async function copyTextWithToast(text, toastMsg) {
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(text);
    } else {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    if (typeof showVscodeToast === "function") showVscodeToast(toastMsg);
  } catch (_) {
    if (typeof showVscodeToast === "function") showVscodeToast("Gagal menyalin ke papan keratan.");
  }
}

/**
 * @param {string} name
 * @param {string} type
 * @returns {{label: string, cls: string}}
 */
function getTreeFileIcon(name, type) {
  if (type === "dir") return { label: "▸", cls: "ico-dir" };
  const low = String(name || "").toLowerCase();
  if (low.endsWith(".html") || low.endsWith(".htm")) return { label: "<>", cls: "ico-html" };
  if (low.endsWith(".css")) return { label: "#", cls: "ico-css" };
  if (low.endsWith(".js") || low.endsWith(".mjs")) return { label: "JS", cls: "ico-js" };
  if (low.endsWith(".py")) return { label: "PY", cls: "ico-py" };
  if (low.endsWith(".json")) return { label: "{}", cls: "ico-json" };
  if (low.endsWith(".md") || low.endsWith(".txt")) return { label: "MD", cls: "ico-md" };
  if (/\.(png|jpg|jpeg|webp|gif|svg)$/.test(low)) return { label: "IMG", cls: "ico-img" };
  return { label: "·", cls: "ico-file" };
}

/**
 * @param {string} relPath
 * @param {string} type
 */
function addItemToChatPrompt(relPath, type) {
  const cur = $("promptInput").value;
  const refTag = `@${relPath} `;
  $("promptInput").value = cur
    ? `${cur} ${refTag}`
    : (type === "dir" ? `Sila semak folder ${refTag}` : `Sila semak fail ${refTag}`);
  $("promptInput").focus();
}

/** @param {string} relDir */
function openFolderInTerminal(relDir) {
  const modal = document.getElementById("userTerminalModal");
  const inp = /** @type {HTMLInputElement | null} */ (document.getElementById("userTerminalInput"));
  const sel = /** @type {HTMLSelectElement | null} */ (document.getElementById("termShellSelect"));
  if (!modal) return;
  modal.classList.remove("hidden");
  if (typeof /** @type {any} */ (window).__syncTermShellUI === "function") {
    /** @type {any} */ (window).__syncTermShellUI();
  }
  if (inp) {
    if (relDir) {
      const isBash = sel && sel.value === "bash";
      inp.value = isBash ? `cd "${relDir}" && ls -la` : `cd "${relDir}" && ls`;
    }
    inp.focus();
  }
}

function hideWsContextMenu() {
  const menu = document.getElementById("wsContextMenu");
  if (menu) menu.classList.add("hidden");
}

/**
 * @param {number} x
 * @param {number} y
 * @param {any} item
 * @param {string} wsPath
 */
function showWsContextMenu(x, y, item, wsPath) {
  const menu = document.getElementById("wsContextMenu");
  if (!menu) return;
  const fullPath = joinFullWorkspacePath(wsPath, item.rel_path);
  const relDir = item.type === "dir"
    ? item.rel_path
    : (item.rel_path.includes("/") ? item.rel_path.slice(0, item.rel_path.lastIndexOf("/")) : "");

  /** @type {Array<{sep?: boolean, label?: string, kbd?: string, action?: () => void}>} */
  const actions = [];
  if (item.type === "dir") {
    const isOpen = wsExpandedDirs.has(item.rel_path);
    actions.push({
      label: isOpen ? "Tutup Folder" : "Buka Folder",
      action: () => {
        if (isOpen) wsExpandedDirs.delete(item.rel_path);
        else wsExpandedDirs.add(item.rel_path);
        renderWorkspaceTree(wsLastTreeItems, wsLastRootPath);
      },
    });
  } else {
    actions.push({
      label: "Pratonton Fail",
      action: () => openWorkspaceFilePreview(item.rel_path),
    });
  }
  actions.push({
    label: item.type === "dir" ? "Rujuk Folder di Chat (@)" : "Rujuk Fail di Chat (@)",
    action: () => addItemToChatPrompt(item.rel_path, item.type),
  });
  actions.push({
    label: "Buka di Terminal",
    action: () => openFolderInTerminal(relDir),
  });
  actions.push({ sep: true });
  actions.push({
    label: "Copy Path",
    kbd: "Shift+Alt+C",
    action: () => copyTextWithToast(fullPath, `Disalin: ${fullPath}`),
  });
  actions.push({
    label: "Copy Relative Path",
    kbd: "Relatif",
    action: () => copyTextWithToast(item.rel_path, `Disalin relatif: ${item.rel_path}`),
  });

  menu.innerHTML = "";
  actions.forEach((act) => {
    if (act.sep) {
      const sep = document.createElement("div");
      sep.className = "ws-ctx-sep";
      menu.appendChild(sep);
      return;
    }
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "ws-ctx-item";
    btn.innerHTML = `<span>${escapeHtml(act.label || "")}</span>${act.kbd ? `<span class="ws-ctx-kbd">${escapeHtml(act.kbd)}</span>` : ""}`;
    btn.addEventListener("click", (ev) => {
      ev.stopPropagation();
      hideWsContextMenu();
      if (act.action) act.action();
    });
    menu.appendChild(btn);
  });

  menu.classList.remove("hidden");
  const mw = menu.offsetWidth || 220;
  const mh = menu.offsetHeight || 180;
  const left = Math.min(x, window.innerWidth - mw - 8);
  const top = Math.min(y, window.innerHeight - mh - 8);
  menu.style.left = `${Math.max(8, left)}px`;
  menu.style.top = `${Math.max(8, top)}px`;
}

/**
 * @param {any[]} treeItems
 * @param {string | null} wsPath
 */
function renderWorkspaceTree(treeItems, wsPath) {
  const box = $("wsTreeList");
  const st = $("wsTreeStatus");
  box.innerHTML = "";

  if (wsPath !== wsLastRootPath) {
    wsExpandedDirs.clear();
    wsSelectedRelPath = null;
    const fReset = /** @type {HTMLInputElement | null} */ (document.getElementById("wsTreeFilter"));
    if (fReset && fReset.value) fReset.value = "";
  }
  wsLastTreeItems = Array.isArray(treeItems) ? treeItems : [];
  wsLastRootPath = wsPath || null;

  if (!wsPath) {
    st.textContent = "Tiada folder dibuka (Pendrive dikunci).";
    return;
  }

  const filterEl = /** @type {HTMLInputElement | null} */ (document.getElementById("wsTreeFilter"));
  const filterQ = filterEl ? filterEl.value.trim().toLowerCase() : "";

  /** @param {string} rel */
  const isVisibleInTree = (rel) => {
    if (filterQ) return true;
    const parts = rel.split("/");
    if (parts.length <= 1) return true;
    let acc = "";
    for (let i = 0; i < parts.length - 1; i++) {
      acc = acc ? `${acc}/${parts[i]}` : parts[i];
      if (!wsExpandedDirs.has(acc)) return false;
    }
    return true;
  };

  const filtered = wsLastTreeItems.filter((item) => {
    if (filterQ) {
      return String(item.rel_path || "").toLowerCase().includes(filterQ)
        || String(item.name || "").toLowerCase().includes(filterQ);
    }
    return isVisibleInTree(String(item.rel_path || ""));
  });

  st.textContent = filterQ
    ? `Tapis: ${filtered.length} / ${wsLastTreeItems.length} item`
    : `Aktif: ${wsPath} (${wsLastTreeItems.length} item)`;

  filtered.forEach((item) => {
    const div = document.createElement("div");
    const isDir = item.type === "dir";
    const isOpen = isDir && (Boolean(filterQ) || wsExpandedDirs.has(item.rel_path));
    div.className = `tree-item ${item.type}` + (wsSelectedRelPath === item.rel_path ? " is-selected" : "");
    const depthPx = Math.max(0, (Number(item.depth || 1) - 1) * 14);
    const ico = getTreeFileIcon(item.name, item.type);
    const size = item.type === "file" ? `${item.size_kb}KB` : "";

    div.innerHTML = `
      <span class="tree-main" style="padding-left:${depthPx}px;">
        <span class="tree-chev">${isDir ? (isOpen ? "▾" : "▸") : ""}</span>
        <span class="tree-ico ${ico.cls}">${isDir ? (isOpen ? "📂" : "📁") : escapeHtml(ico.label)}</span>
        <span class="tree-name">${escapeHtml(item.name)}</span>
      </span>
      <span class="tree-actions">
        <span class="tree-size">${size}</span>
        <button type="button" class="tree-ref-btn" title="Rujuk @${escapeHtml(item.rel_path)} di prompt">@</button>
        <button type="button" class="tree-more-btn" title="Menu tindakan (Klik kanan)">&#8943;</button>
      </span>
    `;
    div.title = isDir
      ? `${item.rel_path} — Klik untuk buka/tutup · Klik kanan untuk Copy Path / Terminal`
      : `${item.rel_path} — Klik untuk pratonton · Klik kanan untuk Copy Path / @Chat`;

    const refBtn = div.querySelector(".tree-ref-btn");
    if (refBtn) {
      refBtn.addEventListener("click", (ev) => {
        ev.stopPropagation();
        addItemToChatPrompt(item.rel_path, item.type);
      });
    }

    const moreBtn = div.querySelector(".tree-more-btn");
    if (moreBtn) {
      moreBtn.addEventListener("click", (ev) => {
        ev.stopPropagation();
        wsSelectedRelPath = item.rel_path;
        const rect = moreBtn.getBoundingClientRect();
        showWsContextMenu(rect.left - 140, rect.bottom + 4, item, wsPath);
      });
    }

    div.addEventListener("contextmenu", (ev) => {
      ev.preventDefault();
      ev.stopPropagation();
      wsSelectedRelPath = item.rel_path;
      showWsContextMenu(ev.clientX, ev.clientY, item, wsPath);
    });

    div.addEventListener("click", () => {
      wsSelectedRelPath = item.rel_path;
      if (isDir) {
        if (wsExpandedDirs.has(item.rel_path)) wsExpandedDirs.delete(item.rel_path);
        else wsExpandedDirs.add(item.rel_path);
        renderWorkspaceTree(wsLastTreeItems, wsLastRootPath);
      } else {
        openWorkspaceFilePreview(item.rel_path);
        renderWorkspaceTree(wsLastTreeItems, wsLastRootPath);
      }
    });
    box.appendChild(div);
  });
}

(function initWsTreeControls() {
  function bind() {
    const filterEl = /** @type {HTMLInputElement | null} */ (document.getElementById("wsTreeFilter"));
    const btnExp = document.getElementById("btnExpandAllDirs");
    const btnCol = document.getElementById("btnCollapseAllDirs");
    if (filterEl) {
      filterEl.value = "";
      filterEl.readOnly = true;
      const unlockFilter = () => { filterEl.readOnly = false; };
      filterEl.addEventListener("pointerdown", unlockFilter);
      filterEl.addEventListener("focus", unlockFilter);
      filterEl.addEventListener("blur", () => {
        if (!filterEl.value.trim()) filterEl.readOnly = true;
      });
      filterEl.addEventListener("input", () => {
        if (wsLastRootPath) renderWorkspaceTree(wsLastTreeItems, wsLastRootPath);
      });
    }
    if (btnExp) {
      btnExp.addEventListener("click", () => {
        wsLastTreeItems.forEach((it) => { if (it.type === "dir") wsExpandedDirs.add(it.rel_path); });
        if (wsLastRootPath) renderWorkspaceTree(wsLastTreeItems, wsLastRootPath);
      });
    }
    if (btnCol) {
      btnCol.addEventListener("click", () => {
        wsExpandedDirs.clear();
        if (wsLastRootPath) renderWorkspaceTree(wsLastTreeItems, wsLastRootPath);
      });
    }
    document.addEventListener("click", () => hideWsContextMenu());
    window.addEventListener("scroll", () => hideWsContextMenu(), true);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bind);
  else bind();
})();

/** @param {string} rawPath */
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
  } catch (/** @type {any} */ err) {
    alert(err.message || String(err));
  }
}

/** @param {string} [startPath] */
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
    (data.dirs || []).forEach((/** @type {any} */ d) => {
      const div = document.createElement("div");
      div.className = "modal-dir";
      div.textContent = `[DIR] ${d.name}`;
      div.addEventListener("click", () => openFolderBrowser(d.path));
      list.appendChild(div);
    });
    $("folderModal").classList.remove("hidden");
  } catch (/** @type {any} */ err) {
    alert(err.message || String(err));
  }
}

// 2. CARIAN PANTAS DOCS OFFLINE (FTS5)
async function runOfflineDocsSearch() {
  const q = $("docsSearchInput").value.trim();
  if (!q) return;
  const box = $("docsResultsList");
  box.innerHTML = `<p class="muted">Mencari dalam pangkalan data FTS5...</p>`;
  try {
    const res = await fetch(`/api/docs/search?q=${encodeURIComponent(q)}`);
    const data = await res.json();
    const hits = data.results || [];
    if (hits.length === 0) {
      box.innerHTML = `<p class="muted">${escapeHtml(data.message || "Tiada padanan ditemui untuk kata kunci tersebut.")}</p>`;
      return;
    }
    box.innerHTML = "";
    hits.forEach((/** @type {any} */ h) => {
      const card = document.createElement("div");
      card.className = "doc-hit";
      card.innerHTML = `
        <div class="doc-hit-title">${escapeHtml(h.title || "Dokumen")} <span class="muted">(${escapeHtml(h.source || "")})</span></div>
        <div class="doc-hit-snip">${escapeHtml(h.snippet || "")}</div>
      `;
      box.appendChild(card);
    });
  } catch (/** @type {any} */ err) {
    box.innerHTML = `<p class="muted">Ralat carian: ${escapeHtml(err.message || String(err))}</p>`;
  }
}

// 5. STATUS LESEN USB & DIAGNOSTIK PENDRIVE (PAPARAN KAD BERSIH)
async function openDiagnosticsModal() {
  $("diagModal").classList.remove("hidden");
  const box = $("diagContentBox");
  box.innerHTML = `<p class="muted">Mengesahkan lesen perkakasan USB...</p>`;
  try {
    const res = await fetch("/api/diagnostics");
    const data = await res.json();
    state.lastDiagData = data;

    const usb = data.usb_info || {};
    const lic = data.license || {};
    const hw = data.hardware || {};
    const statusText = lic.licensed ? "AKTIF & SAH (UNLOCKED)" : "MOD PEMBANGUNAN";
    const statusColor = lic.licensed ? "var(--ok)" : "var(--warn)";

    box.innerHTML = `
      <div class="lic-grid">
        <div class="lic-card">
          <span>Status Lesen</span>
          <strong style="color:${statusColor};">${escapeHtml(statusText)}</strong>
        </div>
        <div class="lic-card">
          <span>Jenis Aktivasi</span>
          <strong>${escapeHtml(lic.license_type || "Kunci Cip Perkakasan USB")}</strong>
        </div>
        <div class="lic-card">
          <span>Peranti USB Berdaftar</span>
          <strong>${escapeHtml(usb.device || lic.device_model || "-")}</strong>
        </div>
        <div class="lic-card">
          <span>Nombor Siri Cip USB</span>
          <strong style="font-family:monospace;color:#93c5fd;">${escapeHtml(usb.serial || "DEV-SANDBOX")}</strong>
        </div>
        <div class="lic-card">
          <span>Perkakasan Host Semasa</span>
          <strong>${escapeHtml(hw.cpu_name || "-")} (${hw.total_ram_gb || "-"} GB RAM)</strong>
        </div>
        <div class="lic-card">
          <span>Pemecut Grafik & Enjin</span>
          <strong>${escapeHtml(hw.has_gpu ? (hw.gpu_name || "").split(",")[0] : "CPU AVX2")} • ${escapeHtml((data.engine_status || "").toUpperCase())}</strong>
        </div>
      </div>
      <div class="lic-notice-box">
        <strong style="color:#fff;">AI Pocket Lab™ — Copyright © 2026 braderdin. All Rights Reserved.</strong><br/>
        Licensed solely for operation on the authorized physical USB drive upon which it was activated. Copying, extracting, reverse-engineering, decompiling, or redistributing any part of the software, compiled modules, or system prompts to another drive or system is strictly prohibited without explicit permission from <strong>braderdin</strong>.
      </div>
    `;
  } catch (/** @type {any} */ err) {
    box.innerHTML = `<p class="muted">Gagal mendapatkan maklumat lesen: ${escapeHtml(err.message || String(err))}</p>`;
  }
}

function downloadDiagnosticsReport() {
  if (!state.lastDiagData) return;
  const blob = new Blob([JSON.stringify(state.lastDiagData, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `ai_pocket_lab_diagnostics_${Date.now()}.json`;
  a.click();
  URL.revokeObjectURL(url);
}

// 3. EKSPORT SESI KE FAIL MARKDOWN (.MD)
function buildSessionMarkdown() {
  const lines = [
    "# AI Pocket Lab — Laporan Sesi Luar Talian",
    `- Tarikh Eksport: ${new Date().toLocaleString()}`,
    `- Workspace: ${state.activeWorkspace || "Tiada"}`,
    "",
    "---",
    "",
  ];
  state.sessionLog.forEach((/** @type {any} */ entry) => {
    lines.push(`## ${entry.role === "user" ? "Pengguna" : "AI Assistant"} ${entry.meta ? `(${entry.meta})` : ""}`);
    if (entry.thought) {
      lines.push("<details><summary>Proses Berfikir</summary>\n\n" + entry.thought + "\n\n</details>\n");
    }
    if (entry.toolLogs && entry.toolLogs.length > 0) {
      lines.push("### Log Panggilan Alat");
      entry.toolLogs.forEach((/** @type {any} */ l) => {
        lines.push(`- \`${l.tool}\`: \`${JSON.stringify(l.args)}\``);
      });
      lines.push("");
    }
    lines.push(entry.text);
    lines.push("\n---\n");
  });
  return lines.join("\n");
}

function exportSessionMarkdown() {
  if (state.sessionLog.length === 0) {
    alert("Tiada sejarah perbualan dalam sesi ini untuk dieksport.");
    return;
  }
  const blob = new Blob([buildSessionMarkdown()], { type: "text/markdown;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `ai_pocket_session_${Date.now()}.md`;
  a.click();
  URL.revokeObjectURL(url);
}

async function copySessionMarkdown() {
  if (state.sessionLog.length === 0) {
    alert("Tiada sejarah perbualan dalam sesi ini untuk disalin.");
    return;
  }
  const md = buildSessionMarkdown();
  try {
    await navigator.clipboard.writeText(md);
  } catch {
    const ta = document.createElement("textarea");
    ta.value = md;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
  }
  const btn = $("btnCopyChat");
  if (btn) {
    const orig = btn.textContent;
    btn.textContent = "Disalin!";
    setTimeout(() => { btn.textContent = orig; }, 1600);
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
      const titleEl = $("activeModelTitle");
      if (data.active_model.is_cloud_hybrid) {
        titleEl.textContent = `⚡ ${data.active_model.name}`;
        titleEl.title = `${data.active_model.name} • Cloud Hybrid • 0 MB VRAM`;
      } else {
        titleEl.textContent = data.active_model.name;
        titleEl.title = `${data.active_model.name} (${data.active_model.size_gb} GB)`;
      }
    } else {
      const titleEl = $("activeModelTitle");
      titleEl.textContent = "Tiada model aktif";
      titleEl.title = "";
    }
    updateCtxBadge(data.ctx_used || 0, data.ctx_max || Number($("ctxSelect").value) || 4096);
    const scBadge = $("safetyCapBadge");
    if (scBadge) {
      const caps = Array.isArray(data.safety_caps) ? data.safety_caps : [];
      if (caps.length > 0) {
        scBadge.style.display = "inline-flex";
        scBadge.textContent = caps.length > 1 ? `[SAFETY-CAP x${caps.length}]` : "[SAFETY-CAP]";
        scBadge.title = caps.join("\n");
      } else {
        scBadge.style.display = "none";
        scBadge.title = "";
      }
    }

    if (!state.initialized) {
      state.presets = data.presets;
      $("threadsInput").max = String(hw.logical_threads);
      $("threadsInput").value = String(data.runtime_cfg.threads);
      $("threadsVal").textContent = String(data.runtime_cfg.threads);
      $("threadsPresetSelect").value = data.runtime_cfg.threads_mode || "auto";
      $("gpuEnabledCheck").checked = data.runtime_cfg.gpu_enabled !== undefined ? Boolean(data.runtime_cfg.gpu_enabled) : Boolean(hw.has_gpu);
      $("nglPresetSelect").value = data.runtime_cfg.ngl_mode || "auto";
      $("ramTierSelect").value = data.runtime_cfg.ram_tier;
      { const _m = data.active_model; const _mc = Number((_m && _m.model_presets && _m.model_presets.max_ctx) || 0); const _cv = Number(data.runtime_cfg.ctx_size); $("ctxSelect").value = String(_mc > 0 && _cv > _mc ? _mc : _cv); }
      $("nglInput").value = String(data.runtime_cfg.ngl);
      $("mtpCheck").checked = Boolean(data.runtime_cfg.use_mtp);
      $("visionCheck").checked = Boolean(data.runtime_cfg.use_vision);
      $("mmapCheck").checked = Boolean(data.runtime_cfg.use_mmap);

      const formatShortModelLabel = (/** @type {any} */ m) => {
        const mp = m.model_presets || {};
        let base = mp.short_name || String(m.name || "")
          .replace(/-(it|instruct|qat|UD|GGUF)/gi, "")
          .replace(/-(IQ|Q)[0-9]_[A-Z0-9_]+/gi, "")
          .replace(/[-_]+/g, " ")
          .trim();
        const cap = m.has_vision && m.has_mtp ? "VLM+MTP" : (m.has_vision ? "VLM" : "LLM");
        return `${base} [${cap} • ${m.size_gb}G]`;
      };

      const sel = $("modelSelect");
      sel.innerHTML = "";
      const localModels = data.models.filter((/** @type {any} */ m) => !m.is_cloud_hybrid);
      const cloudModel = data.models.find((/** @type {any} */ m) => m.is_cloud_hybrid);
      localModels.forEach((/** @type {any} */ m) => {
        const opt = document.createElement("option");
        opt.value = m.id;
        opt.title = `${m.name} (${m.size_gb} GB)`;
        opt.textContent = formatShortModelLabel(m);
        sel.appendChild(opt);
      });

      // Kemas kini lencana lesen PocketCore-X1 & cadangan pintar PC spek rendah
      const pcBadge = $("pcLicenseBadge");
      if (pcBadge && cloudModel && cloudModel.model_server) {
        const ms = cloudModel.model_server;
        const okUsb = ms.license_state === "USB_LICENSE_VERIFIED";
        pcBadge.textContent = okUsb
          ? "🛡️ Sambungan Disulitkan • Enjin Awan Rasmi"
          : "🛡️ Mod Pembangunan • Enjin Awan Rasmi";
      }
      const lowHint = $("lowSpecCloudHint");
      if (lowHint && cloudModel) {
        const isLowSpec = (!hw.has_gpu) || Number(hw.total_ram_gb || 16) <= 9.0;
        lowHint.classList.toggle("hidden", !isLowSpec);
        lowHint.addEventListener("click", () => switchEngineTab("cloud"));
      }
      if ($("tabEngineOffline")) $("tabEngineOffline").addEventListener("click", () => switchEngineTab("offline"));
      if ($("tabEngineCloud")) $("tabEngineCloud").addEventListener("click", () => switchEngineTab("cloud"));
      if ($("btnLoadPocketCore")) $("btnLoadPocketCore").addEventListener("click", activatePocketCoreX1);
      if ($("btnStopPocketCore")) $("btnStopPocketCore").addEventListener("click", stopModel);
      if (!cloudModel && $("tabEngineCloud")) $("tabEngineCloud").classList.add("hidden");

      sel.addEventListener("change", () => applySelectedModelProfile(sel.value));
      if (localModels.length > 0) {
        applySelectedModelProfile(localModels[0].id);
      }

      $("promptTemplateSelect").addEventListener("change", () => {
        const val = String($("promptTemplateSelect").value || "");
        if (val.startsWith("custom:")) {
          const cid = Number(val.slice(7));
          const customList = Array.isArray(state.customTemplates) ? state.customTemplates : [];
          const found = customList.find((/** @type {any} */ x) => Number(x.id) === cid);
          if (found) $("systemPromptInput").value = found.prompt;
          return;
        }
        const idx = Number(val);
        if (state.currentTemplates[idx]) {
          $("systemPromptInput").value = state.currentTemplates[idx].prompt;
        }
      });

      $("ramTierSelect").addEventListener("change", () => {
        applyRamTierPreset($("ramTierSelect").value, hw.has_gpu);
      });

      document.querySelectorAll(".preset-btn").forEach((/** @type {any} */ btn) => {
        btn.addEventListener("click", () => applyParamPreset(btn.dataset.preset));
      });

      document.querySelectorAll(".mode-btn").forEach((/** @type {any} */ btn) => {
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

/** @param {any[]} tasks */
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

/** @param {any} str */
function escapeHtml(str) {
  /** @type {Record<string, string>} */
  const htmlMap = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
  return String(str ?? "").replace(/[&<>"']/g, (m) => htmlMap[m] || m);
}

/** @param {string} rawText */
function formatMessageWithCodeCopy(rawText) {
  const text = String(rawText || "");
  const fenceRe = /```([a-zA-Z0-9_+-]*)\n([\s\S]*?)```/g;
  let lastIdx = 0;
  let out = "";
  let match;
  while ((match = fenceRe.exec(text)) !== null) {
    if (match.index > lastIdx) {
      out += escapeHtml(text.slice(lastIdx, match.index));
    }
    const lang = match[1] || "code";
    const codeBody = match[2];
    out += `<div class="code-block-wrap"><div class="code-block-head"><span>${escapeHtml(lang)}</span><button type="button" class="btn-mini btn-copy-code">Copy</button></div><pre class="code-block-pre">${escapeHtml(codeBody)}</pre></div>`;
    lastIdx = fenceRe.lastIndex;
  }
  if (lastIdx < text.length) {
    out += escapeHtml(text.slice(lastIdx));
  }
  return out;
}

/**
 * @param {string} thought
 * @param {boolean} [isLive]
 */
function renderThoughtWithDebug(thought, isLive = false) {
  let mainThought = thought || "";
  let dbgPromptHtml = "";
  const dbgMatch = mainThought.match(/\[\[DEBUG_BG_PROMPT_START\]\]\s*([\s\S]*?)\s*\[\[DEBUG_BG_PROMPT_END\]\](?:\s*---\s*)?/);
  if (dbgMatch) {
    const dbgLines = dbgMatch[1].split("\n");
    const dbgMeta = (dbgLines[0] || "").trim();
    const dbgBody = dbgLines.slice(1).join("\n").replace(/^---\s*/, "").trim();
    dbgPromptHtml = `<details class="thought-box dbg-prompt-box" style="margin:0 0 8px 0;border-color:#d4a017;background:rgba(74,56,0,0.22);"><summary style="font-size:11px;color:#ffd166;font-weight:600;">Debug: Prompt Latar Belakang (${escapeHtml(dbgMeta)})</summary><div style="font-family:monospace;font-size:11px;white-space:pre-wrap;opacity:0.9;">${escapeHtml(dbgBody)}</div></details>`;
    mainThought = mainThought.replace(dbgMatch[0], "").trim();
  }
  const title = isLive ? "Proses Berfikir (Langsung)" : "Proses Berfikir";
  const openAttr = isLive ? " open" : "";
  const liveCls = isLive ? " is-live" : "";
  return `<details class="thought-box${liveCls}"${openAttr}><summary>${title}</summary><div class="thought-body">${dbgPromptHtml}${escapeHtml(mainThought)}</div></details>`;
}

/**
 * @param {any[]} todoItems
 * @param {boolean} [isLive]
 */
function renderTodoHtml(todoItems, isLive = false) {
  if (!todoItems || todoItems.length === 0) return "";
  const normStatus = (/** @type {any} */ it) => {
    const raw = String((it && it.status) || (it && it.done ? "done" : "pending")).toLowerCase();
    if (raw === "ok" || raw === "done") return "done";
    if (raw === "err" || raw === "error") return "error";
    if (raw === "in_progress" || raw === "running") return "in_progress";
    if (raw === "deferred") return "deferred";
    return "pending";
  };
  const doneCnt = todoItems.filter((x) => normStatus(x) === "done").length;
  const rows = todoItems.map((it, idx) => {
    const _st = normStatus(it);
    const labelTxt = String(it.label || it.text || it.title || "").trim();
    const noteTxt = String(it.note || "").trim();
    const _chk = _st === "done"
      ? `<span style="color:#22c55e;font-weight:700;font-family:monospace;">[&#10003;]</span>`
      : _st === "error"
        ? `<span style="color:#ef4444;font-weight:700;font-family:monospace;">[x]</span>`
        : _st === "deferred"
          ? `<span style="color:#f59e0b;font-weight:700;font-family:monospace;">[!]</span>`
          : _st === "in_progress"
            ? `<span style="color:#38bdf8;font-weight:700;font-family:monospace;">[~]</span>`
            : `<span style="color:#94a3b8;font-family:monospace;">[ ]</span>`;
    const tag = _st === "done" ? "[OK]" : _st === "error" ? "[ERR]" : _st === "deferred" ? "[TUNDA]" : _st === "in_progress" ? "[RUN]" : "";
    const tagHtml = tag ? `<span class="todo-st-${_st}" style="margin-left:4px;">${tag}</span>` : "";
    const num = it.step ? `${it.step}. ` : `${idx + 1}. `;
    const noteHtml = noteTxt ? ` <span class="muted" style="font-size:10.5px;">— ${escapeHtml(noteTxt)}</span>` : "";
    return `<div class="todo-row">${_chk}${tagHtml}<span style="margin-left:4px;">${num}${escapeHtml(labelTxt)}${noteHtml}</span></div>`;
  }).join("");
  const hdr = `<div class="todo-title"><span>Senarai To-Do (Plan)</span><span>${doneCnt}/${todoItems.length} siap</span></div>`;
  if (isLive) {
    return `<div class="todo-box">${hdr}${rows}</div>`;
  }
  return `<details class="todo-box" open><summary style="cursor:pointer;font-weight:700;color:#93c5fd;">Senarai To-Do (Plan) — ${doneCnt}/${todoItems.length} siap</summary><div style="margin-top:5px;">${rows}</div></details>`;
}

/** @param {any[]} toolLogs */
function renderLiveToolsHtml(toolLogs) {
  if (!toolLogs || toolLogs.length === 0) return "";
  const rows = toolLogs.map((l) => {
    const r = l.result || {};
    const isErr = Boolean(r.error) || (typeof r.returncode === "number" && r.returncode !== 0);
    const cls = isErr ? "live-tool-err" : "live-tool-ok";
    const tag = isErr ? "[ERR]" : "[OK]";
    const arg = l.args ? (l.args.file_path || l.args.dir_path || l.args.path || l.args.command || l.args.query || "") : "";
    const shortArg = arg ? `(${String(arg).slice(0, 48)})` : "";
    return `<div class="live-tool-row"><span class="${cls}">${tag}</span> ${escapeHtml(String(l.tool || "tool"))}${escapeHtml(shortArg)}</div>`;
  }).join("");
  return `<div class="live-tools-box"><div class="live-tools-title">Tools Calling (${toolLogs.length} panggilan)</div>${rows}</div>`;
}

/** @param {any[]} toolLogs */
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

/**
 * @param {string} role
 * @param {string} text
 * @param {string} [meta]
 * @param {string} [thought]
 * @param {any[]} [imgList]
 * @param {any} [extraOpts]
 */
function appendMessage(role, text, meta = "", thought = "", imgList = [], extraOpts = {}) {
  if (!extraOpts.isPlaceholder) {
    state.sessionLog.push({
      role,
      text,
      meta,
      thought,
      toolLogs: extraOpts.toolLogs || [],
    });
  }

  const stream = $("chatStream");
  const empty = stream.querySelector(".empty-state");
  if (empty) empty.remove();

  const div = document.createElement("div");
  div.className = `msg ${role}`;
  let html = "";
  if (imgList && imgList.length > 0) {
    html += `<div class="msg-imgs">` + imgList.map((im) => `<img src="${im.dataUrl}" title="${escapeHtml(im.name)} (${im.size_px}px PNG)" />`).join("") + `</div>`;
  }
  if (extraOpts.todoItems && extraOpts.todoItems.length > 0) {
    html += renderTodoHtml(extraOpts.todoItems, false);
  }
  if (thought) {
    html += renderThoughtWithDebug(thought, false);
  }
  if (extraOpts.toolLogs && extraOpts.toolLogs.length > 0) {
    if (typeof /** @type {any} */ (window).__syncTodoFromToolLogs === "function") {
      try { /** @type {any} */ (window).__syncTodoFromToolLogs(extraOpts.toolLogs); } catch (_) {}
    }
    html += renderTerminalConsoleHtml(extraOpts.toolLogs);
    const logsTxt = extraOpts.toolLogs.map((/** @type {any} */ l) => `[${l.tool}] ${JSON.stringify(l.args)} -> ${JSON.stringify(l.result).slice(0, 260)}`).join("\n");
    html += `<details class="thought-box"><summary>Log Terperinci Tools (${extraOpts.toolLogs.length} panggilan)</summary><div>${escapeHtml(logsTxt)}</div></details>`;
  }
  html += `<div class="msg-body">${role === "assistant" && !extraOpts.isPlaceholder ? formatMessageWithCodeCopy(text) : escapeHtml(text)}</div>`;

  const hasPlanTodoList = /(?:^|\n)\s*[-*]\s*\[[ xX]\]\s+/.test(text || "");
  if (extraOpts.showSwitchToAct && hasPlanTodoList && typeof /** @type {any} */ (window).__capturePlanTodos === "function") {
    try { /** @type {any} */ (window).__capturePlanTodos(text || ""); } catch (_) {}
  }
  if (extraOpts.showSwitchToAct && hasPlanTodoList) {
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

  div.querySelectorAll(".btn-copy-code").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const wrap = btn.closest(".code-block-wrap");
      const pre = wrap ? wrap.querySelector("pre") : null;
      if (!pre) return;
      try {
        await navigator.clipboard.writeText(pre.textContent || "");
        btn.textContent = "Copied!";
        setTimeout(() => { btn.textContent = "Copy"; }, 1400);
      } catch (_) {
        btn.textContent = "Gagal";
      }
    });
  });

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
      threads_mode: $("threadsPresetSelect").value,
      gpu_enabled: $("gpuEnabledCheck").checked,
      ngl_mode: $("nglPresetSelect").value,
      ctx_size: Number($("ctxSelect").value),
      ngl: $("gpuEnabledCheck").checked ? Number($("nglInput").value) : 0,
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
  const mObj = state.models.find((/** @type {any} */ x) => x.id === modelId);

  if (!state.pendingLoadBypassWarn && isHeavyModelOnLowRam(mObj)) {
    $("lowRamModalMsg").textContent =
      `Model "${mObj.name}" (${mObj.size_gb} GB) tergolong dalam model berat (7B ke atas) dan kurang serasi pada komputer dengan ${state.hw.total_ram_gb} GB RAM. Sila tambah RAM jika ingin mencubanya, atau pilih model ringan (4B ke bawah) untuk prestasi stabil.`;
    $("lowRamModal").classList.remove("hidden");
    return;
  }
  state.pendingLoadBypassWarn = false;

  $("btnLoadModel").disabled = true;
  $("btnLoadModel").textContent = "Memuatkan...";
  try {
    const gpuOn = $("gpuEnabledCheck").checked;
    const body = {
      model_id: modelId,
      ram_tier: $("ramTierSelect").value,
      threads: Number($("threadsInput").value),
      threads_mode: $("threadsPresetSelect").value,
      gpu_enabled: gpuOn,
      ngl_mode: $("nglPresetSelect").value,
      ctx_size: Number($("ctxSelect").value),
      ngl: gpuOn ? Number($("nglInput").value) : 0,
      use_mtp: $("mtpCheck").checked,
      use_vision: $("visionCheck").checked,
      use_mmap: $("mmapCheck").checked,
      kv_cache_type: $("kvCacheSelect") ? $("kvCacheSelect").value : "auto",
    };
    const res = await fetch("/api/model/load", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal memuatkan model");
    if (data.effective_ngl !== undefined && $("nglInput")) {
      $("nglInput").value = String(data.effective_ngl);
    }
    const caps = Array.isArray(data.safety_caps) ? data.safety_caps : [];
    const metaParts = ["KV Cache aktif", `ngl=${data.effective_ngl ?? "-"}`, "Parallel=1"];
    if (caps.length > 0) metaParts.push(caps.join(" | "));
    appendMessage("assistant", `Model siap sedia: ${data.model.name}`, metaParts.join(" • "));
    if (data.fallback_cpu) {
      alert("Amaran: GPU tidak mencukupi memori untuk tetapan ini. Enjin telah beralih ke mod CPU (-ngl 0).\n\nSila turunkan nilai Context (ctx) atau GPU Layers (-ngl) dan klik Muatkan Model semula.");
    }
  } catch (/** @type {any} */ err) {
    alert("Ralat: " + (err.message || String(err)));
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

/** @param {"offline"|"cloud"} tabName */
function switchEngineTab(tabName) {
  state.activeEngineTab = tabName;
  const isCloud = tabName === "cloud";
  if ($("tabEngineOffline")) $("tabEngineOffline").classList.toggle("active", !isCloud);
  if ($("tabEngineCloud")) $("tabEngineCloud").classList.toggle("active", isCloud);
  if ($("offlineModelPane")) $("offlineModelPane").classList.toggle("hidden", isCloud);
  if ($("cloudModelPane")) $("cloudModelPane").classList.toggle("hidden", !isCloud);
  if (isCloud) {
    applySelectedModelProfile("PocketCore-X1");
  } else if ($("modelSelect") && $("modelSelect").value) {
    applySelectedModelProfile($("modelSelect").value);
  }
}

async function activatePocketCoreX1() {
  const btn = $("btnLoadPocketCore");
  if (btn) {
    btn.disabled = true;
    btn.textContent = "Menyambung PocketCore-X1...";
  }
  try {
    const cloudMode = $("pcCloudModeSelect") ? $("pcCloudModeSelect").value : "model";
    const res = await fetch("/api/model/load", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model_id: "PocketCore-X1",
        ctx_size: 32768,
        use_vision: true,
        use_mtp: true,
        cloud_mode: cloudMode,
      }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal mengaktifkan PocketCore-X1");
    appendMessage(
      "assistant",
      "Model siap sedia: ⚡ PocketCore-X1",
      `Cloud Hybrid • 0 MB VRAM • Mod=${cloudMode.toUpperCase()} • Lesen USB Disahkan`
    );
  } catch (/** @type {any} */ err) {
    alert("Ralat PocketCore-X1: " + (err.message || String(err)));
  } finally {
    if (btn) {
      btn.disabled = false;
      btn.textContent = "⚡ Aktifkan PocketCore-X1";
    }
    refreshStatus();
  }
}

async function resetContext() {
  const res = await fetch("/api/llm_reset", { method: "POST" });
  const data = await res.json();
  state.sessionLog = [];
  $("chatStream").innerHTML = `<div class="empty-state">Konteks & KV Cache telah dikosongkan (<code>${JSON.stringify(data)}</code>). Sedia untuk tugasan baharu.</div>`;
}

/**
 * @param {File} file
 * @param {number} maxDim
 * @returns {Promise<any>}
 */
/**
 * Pengecilan berperingkat (Multi-Step 0.5x) sebelum eksport PNG Lossless supaya teks & butiran kekal tajam
 * @param {File} file
 * @param {number} maxDim
 */
function convertImageToLosslessPng(file, maxDim) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onerror = () => reject(new Error("Gagal membaca fail gambar."));
    reader.onload = () => {
      const img = new Image();
      img.onerror = () => reject(new Error("Format gambar tidak sah."));
      img.onload = () => {
        const origW = img.naturalWidth || img.width;
        const origH = img.naturalHeight || img.height;
        let targetW = origW;
        let targetH = origH;
        if (targetW > maxDim || targetH > maxDim) {
          if (targetW >= targetH) {
            targetH = Math.max(1, Math.round((targetH * maxDim) / targetW));
            targetW = maxDim;
          } else {
            targetW = Math.max(1, Math.round((targetW * maxDim) / targetH));
            targetH = maxDim;
          }
        }

        // Langkah pengecilan separuh demi separuh jika resolusi asal > 2x sasaran
        /** @type {HTMLImageElement | HTMLCanvasElement} */
        let curSource = img;
        let curW = origW;
        let curH = origH;
        while (curW * 0.5 > targetW && curH * 0.5 > targetH) {
          const nextW = Math.max(targetW, Math.round(curW * 0.5));
          const nextH = Math.max(targetH, Math.round(curH * 0.5));
          const stepCanvas = document.createElement("canvas");
          stepCanvas.width = nextW;
          stepCanvas.height = nextH;
          const stepCtx = stepCanvas.getContext("2d");
          if (!stepCtx) break;
          stepCtx.imageSmoothingEnabled = true;
          stepCtx.imageSmoothingQuality = "high";
          stepCtx.drawImage(curSource, 0, 0, nextW, nextH);
          curSource = stepCanvas;
          curW = nextW;
          curH = nextH;
        }

        const canvas = document.createElement("canvas");
        canvas.width = targetW;
        canvas.height = targetH;
        const ctx = canvas.getContext("2d");
        if (!ctx) return reject(new Error("Kanvas 2D tidak disokong pelayar."));
        ctx.imageSmoothingEnabled = true;
        ctx.imageSmoothingQuality = "high";
        ctx.drawImage(curSource, 0, 0, targetW, targetH);

        const pngDataUrl = canvas.toDataURL("image/png");
        const baseName = (file.name || "pasted_image.png").replace(/\.[^.]+$/, "");
        const pngName = `${baseName}_${targetW}x${targetH}.png`;
        resolve({
          b64: pngDataUrl.split(",")[1],
          mime: "image/png",
          name: pngName,
          size_px: maxDim,
          dataUrl: pngDataUrl,
        });
      };
      img.src = String(reader.result || "");
    };
    reader.readAsDataURL(file);
  });
}

/** @param {File} file */
function readDroppedTextFile(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onerror = () => reject(new Error(`Gagal membaca fail ${file.name}`));
    reader.onload = () => {
      const raw = String(reader.result || "");
      const clipped = raw.slice(0, 14000);
      resolve({
        name: file.name,
        content: clipped,
        truncated: raw.length > 14000,
        kb: Math.max(0.1, Math.round((file.size / 1024) * 10) / 10),
      });
    };
    reader.readAsText(file);
  });
}

function renderPendingImages() {
  if (!Array.isArray(state.pendingFiles)) state.pendingFiles = [];
  const bar = $("imagePreviewBar");
  const fileSuffix = state.pendingFiles.length > 0 ? ` • ${state.pendingFiles.length} fail` : "";
  $("vlmCountLabel").textContent = `${state.pendingImages.length} / 5 gambar${fileSuffix}`;

  if (state.pendingImages.length === 0 && state.pendingFiles.length === 0) {
    bar.classList.add("hidden");
    bar.innerHTML = "";
    return;
  }
  bar.classList.remove("hidden");
  bar.innerHTML = "";

  state.pendingImages.forEach((/** @type {any} */ item, /** @type {number} */ idx) => {
    const chip = document.createElement("div");
    chip.className = "thumb-chip";
    chip.innerHTML = `
      <img src="${item.dataUrl}" />
      <span>${escapeHtml(item.name)}</span>
      <button type="button" data-idx="${idx}">x</button>
    `;
    const rmBtn = chip.querySelector("button");
    if (rmBtn) {
      rmBtn.addEventListener("click", () => {
        state.pendingImages.splice(idx, 1);
        renderPendingImages();
      });
    }
    bar.appendChild(chip);
  });

  state.pendingFiles.forEach((/** @type {any} */ fItem, /** @type {number} */ fIdx) => {
    const chip = document.createElement("div");
    chip.className = "thumb-chip file-chip";
    chip.innerHTML = `
      <span>📄 ${escapeHtml(fItem.name)} (${fItem.kb} KB)</span>
      <button type="button" data-fidx="${fIdx}">x</button>
    `;
    const rmBtn = chip.querySelector("button");
    if (rmBtn) {
      rmBtn.addEventListener("click", () => {
        state.pendingFiles.splice(fIdx, 1);
        renderPendingImages();
      });
    }
    bar.appendChild(chip);
  });
}

/** @param {any} m */
function isBuiltinMtpModel(m) {
  if (!m) return false;
  return Boolean(
    m.has_builtin_mtp ||
    m.mtp_type === "builtin" ||
    (m.model_presets && m.model_presets.mtp_type === "builtin")
  );
}

function getSelectedModelObj() {
  const sel = $("modelSelect");
  const id = sel ? sel.value : "";
  if (id && Array.isArray(state.models)) {
    const found = state.models.find((/** @type {any} */ x) => x.id === id);
    if (found) return found;
  }
  return null;
}

(function bindBuiltinMtpExclusion() {
  const mtpEl = $("mtpCheck");
  const visEl = $("visionCheck");
  if (!mtpEl || !visEl) return;
  mtpEl.addEventListener("change", () => {
    if (mtpEl.checked && isBuiltinMtpModel(getSelectedModelObj())) {
      visEl.checked = false;
    }
  });
  visEl.addEventListener("change", () => {
    if (visEl.checked && isBuiltinMtpModel(getSelectedModelObj())) {
      mtpEl.checked = false;
    }
  });
})();

function clearImages() {
  state.pendingImages = [];
  state.pendingFiles = [];
  $("imageFileInput").value = "";
  renderPendingImages();
}

/** @param {FileList | File[]} fileList */
async function handleIncomingDroppedOrPastedFiles(fileList) {
  if (!Array.isArray(state.pendingFiles)) state.pendingFiles = [];
  const files = Array.from(fileList || []);
  if (files.length === 0) return;

  const maxDim = Number($("vlmResSelect").value) || 512;
  const textExtRe = /\.(py|js|ts|jsx|tsx|html|htm|css|json|md|txt|log|csv|xml|yaml|yml|sh|bat|ps1|sql|ini|toml)$/i;
  let addedImage = false;

  for (const f of files) {
    if (f.type && f.type.startsWith("image/")) {
      if (state.pendingImages.length >= 5) continue;
      try {
        const converted = await convertImageToLosslessPng(f, maxDim);
        state.pendingImages.push(converted);
        addedImage = true;
      } catch (err) {
        console.error("Image drop error:", err);
      }
    } else if (textExtRe.test(f.name) || (f.type && f.type.startsWith("text/"))) {
      if (state.pendingFiles.length >= 4) continue;
      try {
        const docItem = await readDroppedTextFile(f);
        state.pendingFiles.push(docItem);
      } catch (err) {
        console.error("File drop error:", err);
      }
    }
  }

  if (addedImage) {
    const curModel = getSelectedModelObj();
    if (isBuiltinMtpModel(curModel) && $("mtpCheck") && $("mtpCheck").checked) {
      const ok = window.confirm(
        "Model ini sedang berada dalam mod MTP (pantas). Sokongan gambar (VLM) memerlukan mod non-MTP (Vision).\n\nTukar ke mod non-MTP (Vision) dan muat semula model sekarang?"
      );
      if (ok) {
        $("mtpCheck").checked = false;
        if ($("visionCheck")) $("visionCheck").checked = true;
        const loadBtn = $("btnLoadModel");
        if (loadBtn) loadBtn.click();
      }
    }
  }
  renderPendingImages();
}

(function bindChatDragDropAndPaste() {
  const chatPanel = document.querySelector(".chat-panel");
  const overlay = $("chatDropOverlay");
  const promptEl = $("promptInput");
  if (!chatPanel || !overlay) return;

  let dragDepth = 0;
  chatPanel.addEventListener("dragenter", (e) => {
    e.preventDefault();
    dragDepth += 1;
    overlay.classList.remove("hidden");
  });
  chatPanel.addEventListener("dragover", (e) => {
    e.preventDefault();
    const de = /** @type {DragEvent} */ (e);
    if (de.dataTransfer) de.dataTransfer.dropEffect = "copy";
  });
  chatPanel.addEventListener("dragleave", (e) => {
    e.preventDefault();
    dragDepth = Math.max(0, dragDepth - 1);
    if (dragDepth === 0) overlay.classList.add("hidden");
  });
  chatPanel.addEventListener("drop", async (e) => {
    e.preventDefault();
    dragDepth = 0;
    overlay.classList.add("hidden");
    const de = /** @type {DragEvent} */ (e);
    if (de.dataTransfer && de.dataTransfer.files && de.dataTransfer.files.length > 0) {
      const curModel = state.models.find((/** @type {any} */ x) => x.id === $("modelSelect").value);
      const curMp = (curModel && curModel.model_presets) ? curModel.model_presets : {};
      if (curMp.supports_vision === false) {
        const nonImgFiles = Array.from(de.dataTransfer.files).filter((f) => !f.type.startsWith("image/"));
        if (nonImgFiles.length > 0) await handleIncomingDroppedOrPastedFiles(nonImgFiles);
      } else {
        await handleIncomingDroppedOrPastedFiles(de.dataTransfer.files);
      }
    }
  });

  if (promptEl) {
    promptEl.addEventListener("paste", async (/** @type {ClipboardEvent} */ e) => {
      const ce = e;
      const items = ce.clipboardData && ce.clipboardData.items ? Array.from(ce.clipboardData.items) : [];
      /** @type {File[]} */
      const pastedImgs = [];
      for (const it of items) {
        if (it.kind === "file" && it.type.startsWith("image/")) {
          const blob = it.getAsFile();
          if (blob) pastedImgs.push(blob);
        }
      }
      if (pastedImgs.length > 0) {
        e.preventDefault();
        const curModel = state.models.find((/** @type {any} */ x) => x.id === $("modelSelect").value);
        const curMp = (curModel && curModel.model_presets) ? curModel.model_presets : {};
        if (curMp.supports_vision !== false) {
          await handleIncomingDroppedOrPastedFiles(pastedImgs);
        }
      }
    });
  }
})();

async function sendPrompt() {
  const rawPrompt = $("promptInput").value.trim();
  if (!rawPrompt) return;

  if (!Array.isArray(state.pendingFiles)) state.pendingFiles = [];
  const attachedDocs = state.pendingFiles.slice(0, 4);
  let prompt = rawPrompt;
  if (attachedDocs.length > 0) {
    const docBlocks = attachedDocs.map((/** @type {any} */ d) =>
      `--- DROPPED FILE: ${d.name} (${d.kb} KB) ---\n${d.content}`
    );
    prompt += `\n\n[ATTACHED DROPPED FILES]:\n${docBlocks.join("\n\n")}`;
  }

  const currentMode = state.agentMode;
  /** @type {any[]} */
  const imgsToSend = state.pendingImages.slice(0, 5);
  const metaParts = [`[${currentMode.toUpperCase()}]`];
  if (imgsToSend.length > 0) metaParts.push(`(${imgsToSend.length} PNG Lossless • Auto-VLM)`);
  if (attachedDocs.length > 0) metaParts.push(`(${attachedDocs.length} Fail Dilampirkan)`);
  const metaLabel = metaParts.join(" ");

  appendMessage("user", rawPrompt, metaLabel, "", imgsToSend);
  $("promptInput").value = "";
  clearImages();

  const payload = {
    prompt,
    system_prompt: $("systemPromptInput").value,
    images: imgsToSend.map(({ b64, mime, name, size_px }) => ({ b64, mime, name, size_px })),
    agent_mode: currentMode,
    agent_shell: ($("agentShellSelect") ? $("agentShellSelect").value : "pwsh"),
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

  const placeholder = appendMessage("assistant", "Menunggu giliran dalam barisan...", `ID: ${job.task_id}`, "", [], { isPlaceholder: true });
  refreshStatus();

  let renderedApprovalKey = "";
  const poll = setInterval(async () => {
    const r = await fetch(`/api/chat/task/${job.task_id}`);
    const st = await r.json();
    const bodyEl = placeholder.querySelector(".msg-body");
    if (!bodyEl) return;
    if (st.ctx_max) updateCtxBadge(st.ctx_used || 0, st.ctx_max);

    if (st.status === "running") {
      renderedApprovalKey = "";
      const stepLabel = currentMode === "ask"
        ? "Sedang berfikir & menjana jawapan..."
        : `Langkah ${st.current_step || 1} / ${st.max_steps || 15} (${currentMode.toUpperCase()})...`;

      let liveHtml = "";
      if (st.tool_logs && st.tool_logs.length > 0) {
        liveHtml += renderTerminalConsoleHtml(st.tool_logs);
      }
      if (st.thought) {
        liveHtml += renderThoughtWithDebug(st.thought, true);
      }
      if (st.tool_logs && st.tool_logs.length > 0 && typeof /** @type {any} */ (window).__syncTodoFromToolLogs === "function") {
        try { /** @type {any} */ (window).__syncTodoFromToolLogs(st.tool_logs); } catch (_) {}
      }
      const _planTodosLive = (st.todo_items && st.todo_items.length > 0)
        ? st.todo_items
        : (typeof /** @type {any} */ (window).__getPlanTodos === "function" ? /** @type {any} */ (window).__getPlanTodos() : []);
      if (_planTodosLive && _planTodosLive.length > 0) {
        liveHtml += renderTodoHtml(_planTodosLive, true);
      }
      if (st.tool_logs && st.tool_logs.length > 0) {
        liveHtml += renderLiveToolsHtml(st.tool_logs);
      }
      if (st.answer) {
        liveHtml += `<div class="muted" style="font-size:11px;margin-bottom:4px;">${escapeHtml(stepLabel)}</div><div>${escapeHtml(st.answer)}</div>`;
      } else {
        liveHtml += `<div>${escapeHtml(stepLabel)}</div>`;
      }
      const chatEl = $("chatStream");
      const nearChatBottom = (chatEl.scrollHeight - chatEl.scrollTop - chatEl.clientHeight) < 120;
      const prevTh = bodyEl.querySelector(".thought-box.is-live");
      const prevThBody = bodyEl.querySelector(".thought-box.is-live > .thought-body");
      const prevDbg = bodyEl.querySelector(".dbg-prompt-box");
      const prevTodo = bodyEl.querySelector(".todo-box");
      const prevTerm = bodyEl.querySelector(".term-console");
      const prevTools = bodyEl.querySelector(".live-tools-box");

      const thOpen = prevTh ? prevTh.hasAttribute("open") : true;
      const dbgOpen = prevDbg ? prevDbg.hasAttribute("open") : false;
      const thPin = prevThBody ? (prevThBody.scrollHeight - prevThBody.scrollTop - prevThBody.clientHeight) < 40 : true;
      const todoPin = prevTodo ? (prevTodo.scrollHeight - prevTodo.scrollTop - prevTodo.clientHeight) < 40 : true;
      const termPin = prevTerm ? (prevTerm.scrollHeight - prevTerm.scrollTop - prevTerm.clientHeight) < 40 : true;
      const toolsPin = prevTools ? (prevTools.scrollHeight - prevTools.scrollTop - prevTools.clientHeight) < 40 : true;
      const thScroll = prevThBody ? prevThBody.scrollTop : 0;
      const todoScroll = prevTodo ? prevTodo.scrollTop : 0;
      const termScroll = prevTerm ? prevTerm.scrollTop : 0;
      const toolsScroll = prevTools ? prevTools.scrollTop : 0;

      bodyEl.innerHTML = liveHtml;

      const curTh = bodyEl.querySelector(".thought-box.is-live");
      const curThBody = bodyEl.querySelector(".thought-box.is-live > .thought-body");
      const curDbg = bodyEl.querySelector(".dbg-prompt-box");
      const curTodo = bodyEl.querySelector(".todo-box");
      const curTerm = bodyEl.querySelector(".term-console");
      const curTools = bodyEl.querySelector(".live-tools-box");

      if (curTh && !thOpen) curTh.removeAttribute("open");
      if (curDbg && dbgOpen) curDbg.setAttribute("open", "");
      if (curThBody) curThBody.scrollTop = thPin ? curThBody.scrollHeight : thScroll;
      if (curTodo) curTodo.scrollTop = todoPin ? curTodo.scrollHeight : todoScroll;
      if (curTerm) curTerm.scrollTop = termPin ? curTerm.scrollHeight : termScroll;
      if (curTools) curTools.scrollTop = toolsPin ? curTools.scrollHeight : toolsScroll;
      if (nearChatBottom) chatEl.scrollTop = chatEl.scrollHeight;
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

$("imageFileInput").addEventListener("change", async (/** @type {any} */ e) => {
  const inp = e.target;
  const files = Array.from(inp?.files || []);
  if (!files.length) return;
  const maxDim = Number($("vlmResSelect").value) || 512;
  const slotsLeft = 5 - state.pendingImages.length;
  if (slotsLeft <= 0) {
    alert("Maksimum 5 gambar sahaja per muat naik.");
    if (inp) inp.value = "";
    return;
  }
  const selected = files.slice(0, slotsLeft);
  if (files.length > slotsLeft) {
    alert(`Hanya ${slotsLeft} gambar pertama diambil (had maksimum 5 gambar).`);
  }
  for (const f of selected) {
    try {
      const converted = await convertImageToLosslessPng(/** @type {File} */ (f), maxDim);
      state.pendingImages.push(converted);
    } catch (/** @type {any} */ err) {
      alert(`Gagal memproses ${/** @type {File} */ (f).name}: ${err.message || String(err)}`);
    }
  }
  if (inp) inp.value = "";
  renderPendingImages();
});

// Pengikatan acara Zon 1 & Zon 2
$("btnWsSet").addEventListener("click", () => selectWorkspacePath($("wsPathInput").value));
$("wsPathInput").addEventListener("keydown", (/** @type {KeyboardEvent} */ e) => {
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

// Acara Modal 2: Pratonton Fail & Live HTML
$("btnCloseFileModal").addEventListener("click", () => {
  $("filePreviewModal").classList.add("hidden");
  $("previewHtmlFrame").src = "about:blank";
});
if ($("btnPreviewRefresh")) {
  $("btnPreviewRefresh").addEventListener("click", () => {
    if (!state.previewUrl) return;
    $("previewHtmlFrame").src = `${state.previewUrl}?t=${Date.now()}`;
  });
}
if ($("btnPreviewNewTab")) {
  $("btnPreviewNewTab").addEventListener("click", () => {
    if (!state.previewUrl) return;
    window.open(state.previewUrl, "_blank", "noopener");
  });
}
$("btnTabRaw").addEventListener("click", () => {
  $("previewRawBox").classList.remove("hidden");
  const vp = $("previewViewportWrap");
  if (vp) vp.classList.add("hidden");
  $("previewHtmlFrame").classList.add("hidden");
  $("btnTabRaw").classList.add("active");
  $("btnTabHtml").classList.remove("active");
});
$("btnTabHtml").addEventListener("click", () => {
  $("previewRawBox").classList.add("hidden");
  const vp = $("previewViewportWrap");
  if (vp) vp.classList.remove("hidden");
  $("previewHtmlFrame").classList.remove("hidden");
  $("btnTabHtml").classList.add("active");
  $("btnTabRaw").classList.remove("active");
});
$("btnCopyFileRaw").addEventListener("click", async () => {
  if (!state.previewFile) return;
  await navigator.clipboard.writeText(state.previewFile.content || "");
  $("btnCopyFileRaw").textContent = "Disalin!";
  setTimeout(() => { $("btnCopyFileRaw").textContent = "Salin Kod"; }, 1400);
});
$("btnInsertFileRef").addEventListener("click", () => {
  if (!state.previewFile) return;
  const cur = $("promptInput").value;
  const refTag = `@${state.previewFile.rel_path} `;
  $("promptInput").value = cur ? `${cur} ${refTag}` : `Sila semak fail ${refTag}`;
  $("filePreviewModal").classList.add("hidden");
  $("promptInput").focus();
});

// Acara Modal 3: Docs Offline FTS5
$("btnOpenDocs").addEventListener("click", () => {
  $("docsModal").classList.remove("hidden");
  $("docsSearchInput").focus();
});
$("btnCloseDocsModal").addEventListener("click", () => $("docsModal").classList.add("hidden"));
$("btnRunDocsSearch").addEventListener("click", runOfflineDocsSearch);
$("docsSearchInput").addEventListener("keydown", (/** @type {KeyboardEvent} */ e) => {
  if (e.key === "Enter") {
    e.preventDefault();
    runOfflineDocsSearch();
  }
});

// Acara Modal 4: Lesen & Diagnostik Pendrive
$("btnOpenDiag").addEventListener("click", openDiagnosticsModal);
$("btnCloseDiagModal").addEventListener("click", () => $("diagModal").classList.add("hidden"));
$("btnDownloadDiag").addEventListener("click", downloadDiagnosticsReport);

// Acara Eksport Sesi & Quick Prompt Presets
if ($("btnCopyChat")) $("btnCopyChat").addEventListener("click", copySessionMarkdown);
$("btnExportMd").addEventListener("click", exportSessionMarkdown);
document.querySelectorAll(".qp-btn").forEach((/** @type {any} */ btn) => {
  btn.addEventListener("click", () => {
    const key = String(btn.dataset.qp || "");
    const txt = QUICK_PROMPTS[key];
    if (!txt) return;
    $("promptInput").value = txt;
    $("promptInput").focus();
  });
});

// Kawalan Dropdown & Suis CPU / GPU + Modal RAM 8GB
$("threadsPresetSelect").addEventListener("change", () => {
  const curModel = state.models.find((/** @type {any} */ x) => x.id === $("modelSelect").value);
  syncHardwareControlsUI(curModel);
});
$("threadsInput").addEventListener("input", () => {
  $("threadsPresetSelect").value = "custom";
});
$("gpuEnabledCheck").addEventListener("change", () => {
  const curModel = state.models.find((/** @type {any} */ x) => x.id === $("modelSelect").value);
  syncHardwareControlsUI(curModel);
});
$("nglPresetSelect").addEventListener("change", () => {
  const curModel = state.models.find((/** @type {any} */ x) => x.id === $("modelSelect").value);
  syncHardwareControlsUI(curModel);
});
$("nglInput").addEventListener("input", () => {
  $("nglPresetSelect").value = "custom";
});
$("btnLowRamChooseLight").addEventListener("click", () => {
  $("lowRamModal").classList.add("hidden");
  const light = state.models.find((/** @type {any} */ x) => !isHeavyModelOnLowRam(x));
  if (light) {
    $("modelSelect").value = light.id;
    applySelectedModelProfile(light.id);
  }
});
$("btnLowRamProceed").addEventListener("click", () => {
  $("lowRamModal").classList.add("hidden");
  state.pendingLoadBypassWarn = true;
  loadSelectedModel();
});

async function resetCurrentModelSettings() {
  const modelId = $("modelSelect").value;
  if (!modelId) return;
  const res = await fetch("/api/model/reset_config", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ model_id: modelId }),
  });
  if (res.ok) {
    const m = state.models.find((/** @type {any} */ x) => x.id === modelId);
    if (m) {
      m.saved_profile = null;
      applySelectedModelProfile(modelId);
    }
    $("btnResetModelCfg").textContent = "Direset!";
    setTimeout(() => { $("btnResetModelCfg").textContent = "Reset"; }, 1400);
    refreshStatus();
  }
}

$("btnResetModelCfg").addEventListener("click", resetCurrentModelSettings);
$("btnSaveModelCfg").addEventListener("click", saveCurrentModelSettings);
$("btnLoadModel").addEventListener("click", loadSelectedModel);
$("btnStopModel").addEventListener("click", stopModel);
$("btnResetKv").addEventListener("click", resetContext);
$("btnStopTask").addEventListener("click", stopActiveTask);
$("btnSend").addEventListener("click", sendPrompt);
$("promptInput").addEventListener("keydown", (/** @type {KeyboardEvent} */ e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendPrompt();
  }
});

bindSliders();
setAgentMode("ask");
refreshStatus();
setInterval(refreshStatus, 2500);


// === SEMAKAN PERUBAHAN FAIL (STAGING DIFF: SIMPAN / BUANG) ===
const stagingState = { items: /** @type {any[]} */ ([]), selectedPath: /** @type {string | null} */ (null) };

/** @param {string} status */
function _stagingStatusLabel(status) {
  if (status === "created") return "BARU";
  if (status === "deleted") return "DIPADAM";
  return "DIUBAH";
}

/** @param {any} data */
function _renderStagingBar(data) {
  const count = Number(data.count || 0);
  const add = Number(data.total_added || 0);
  const rem = Number(data.total_removed || 0);
  const btn = $("btnOpenStaging");
  if (!btn) return;
  $("stagingCountBadge").textContent = String(count);
  if (count > 0) {
    btn.classList.add("has-changes");
    $("stagingDeltaMeta").textContent = `+${add} / -${rem}`;
  } else {
    btn.classList.remove("has-changes");
    $("stagingDeltaMeta").textContent = "Tiada perubahan";
  }
}

async function refreshStagingCount() {
  try {
    const res = await fetch("/api/staging/list");
    if (!res.ok) return null;
    const data = await res.json();
    stagingState.items = data.items || [];
    _renderStagingBar(data);
    return data;
  } catch (_) {
    return null;
  }
}

/** @param {string} diffText */
function _renderStagingDiff(diffText) {
  const box = $("stagingDiffBox");
  box.innerHTML = "";
  const text = diffText || "";
  if (!text.trim()) {
    const empty = document.createElement("div");
    empty.className = "muted";
    empty.style.padding = "12px";
    empty.textContent = "Tiada perbezaan teks untuk dipaparkan.";
    box.appendChild(empty);
    return;
  }
  const frag = document.createDocumentFragment();
  text.split("\n").forEach((/** @type {string} */ ln) => {
    const div = document.createElement("div");
    div.className = "diff-line ";
    if (ln.startsWith("+++") || ln.startsWith("---")) {
      div.className += "diff-line-meta";
    } else if (ln.startsWith("@@")) {
      div.className += "diff-line-hunk";
    } else if (ln.startsWith("+")) {
      div.className += "diff-line-add";
    } else if (ln.startsWith("-")) {
      div.className += "diff-line-del";
    } else {
      div.className += "diff-line-ctx";
    }
    div.textContent = ln || " ";
    frag.appendChild(div);
  });
  box.appendChild(frag);
}

/** @param {string} relPath */
async function loadStagingDiff(relPath) {
  stagingState.selectedPath = relPath;
  $("stagingActivePath").textContent = relPath;
  $("btnStagingKeepOne").disabled = !relPath;
  $("btnStagingDiscardOne").disabled = !relPath;
  $("stagingDiffBox").innerHTML = '<div class="muted" style="padding:12px;">Memuatkan diff...</div>';

  document.querySelectorAll(".staging-item").forEach((el) => {
    el.classList.toggle("active", el.getAttribute("data-path") === relPath);
  });

  try {
    const res = await fetch(`/api/staging/diff?rel_path=${encodeURIComponent(relPath)}`);
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      $("stagingDiffBox").innerHTML = `<div class="muted" style="padding:12px;">Gagal memuatkan diff: ${err.detail || res.status}</div>`;
      return;
    }
    const data = await res.json();
    _renderStagingDiff(data.diff);
  } catch (e) {
    $("stagingDiffBox").innerHTML = `<div class="muted" style="padding:12px;">Ralat rangkaian semasa memuatkan diff.</div>`;
  }
}

async function renderStagingModalContent() {
  const data = await refreshStagingCount();
  const listEl = $("stagingFileList");
  const items = (data && data.items) || [];
  const totalAdd = Number((data && data.total_added) || 0);
  const totalRem = Number((data && data.total_removed) || 0);
  $("stagingModalSummary").textContent = `${items.length} fail menunggu kelulusan (+${totalAdd} / -${totalRem})`;
  $("btnStagingKeepAll").disabled = items.length === 0;
  $("btnStagingDiscardAll").disabled = items.length === 0;

  listEl.innerHTML = "";
  if (items.length === 0) {
    stagingState.selectedPath = null;
    $("stagingActivePath").textContent = "Semua perubahan telah diselesaikan.";
    $("btnStagingKeepOne").disabled = true;
    $("btnStagingDiscardOne").disabled = true;
    $("stagingDiffBox").innerHTML = '<div class="muted" style="padding:12px;">Tiada perubahan fail sementara.</div>';
    listEl.innerHTML = '<p class="muted" style="margin:6px;">Tiada perubahan fail sementara.</p>';
    return;
  }

  items.forEach((/** @type {any} */ it) => {
    const row = document.createElement("div");
    row.className = "staging-item";
    row.setAttribute("data-path", it.rel_path);

    const pathEl = document.createElement("div");
    pathEl.className = "staging-item-path";
    pathEl.textContent = it.rel_path;

    const metaEl = document.createElement("div");
    metaEl.className = "staging-item-meta";

    const badge = document.createElement("span");
    badge.className = `staging-badge ${it.status || "modified"}`;
    badge.textContent = _stagingStatusLabel(it.status);

    const counts = document.createElement("span");
    counts.innerHTML = `<span class="staging-diff-add-num">+${it.added || 0}</span> <span class="staging-diff-del-num">-${it.removed || 0}</span>`;

    metaEl.appendChild(badge);
    metaEl.appendChild(counts);
    row.appendChild(pathEl);
    row.appendChild(metaEl);
    row.addEventListener("click", () => loadStagingDiff(it.rel_path));
    listEl.appendChild(row);
  });

  const keepSel = items.some((/** @type {any} */ x) => x.rel_path === stagingState.selectedPath)
    ? stagingState.selectedPath
    : items[0].rel_path;
  loadStagingDiff(keepSel);
}

/**
 * @param {string} endpoint
 * @param {any} payload
 * @param {boolean} isDiscard
 */
async function runStagingAction(endpoint, payload, isDiscard) {
  const res = await fetch(endpoint, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    alert(`Gagal memproses perubahan fail: ${err.detail || res.status}`);
    return;
  }
  await renderStagingModalContent();
  if (isDiscard && $("btnRefreshTree")) {
    $("btnRefreshTree").click();
  }
}

$("btnOpenStaging").addEventListener("click", () => {
  $("stagingModal").classList.remove("hidden");
  renderStagingModalContent();
});
$("btnCloseStagingModal").addEventListener("click", () => {
  $("stagingModal").classList.add("hidden");
});
$("stagingModal").addEventListener("click", (/** @type {MouseEvent} */ e) => {
  if (e.target === $("stagingModal")) $("stagingModal").classList.add("hidden");
});
$("btnStagingRefresh").addEventListener("click", renderStagingModalContent);
$("btnStagingKeepOne").addEventListener("click", () => {
  if (!stagingState.selectedPath) return;
  runStagingAction("/api/staging/keep", { path: stagingState.selectedPath, all: false }, false);
});
$("btnStagingDiscardOne").addEventListener("click", () => {
  if (!stagingState.selectedPath) return;
  if (!confirm(`Buang perubahan dan pulihkan fail asal?\n${stagingState.selectedPath}`)) return;
  runStagingAction("/api/staging/discard", { path: stagingState.selectedPath, all: false }, true);
});
$("btnStagingKeepAll").addEventListener("click", () => {
  if (!confirm("Simpan semua perubahan fail semasa?")) return;
  runStagingAction("/api/staging/keep", { all: true }, false);
});
$("btnStagingDiscardAll").addEventListener("click", () => {
  if (!confirm("Buang SEMUA perubahan dan pulihkan semua fail ke versi asal?")) return;
  runStagingAction("/api/staging/discard", { all: true }, true);
});

refreshStagingCount();
setInterval(refreshStagingCount, 3000);


/* === CUSTOM PROMPT TEMPLATES UI === */
/** @type {number | null} */
let _editingCustomPromptId = null;

/** @returns {any | null} */
function _getActiveModelObj() {
  const selEl = $("modelSelect");
  const mid = selEl ? selEl.value : "";
  return (state.models || []).find((/** @type {any} */ x) => x.id === mid) || (state.models || [])[0] || null;
}

/** @param {string} [preserveVal] */
async function loadCustomPrompts(preserveVal) {
  try {
    const res = await fetch("/api/custom_prompts");
    if (!res.ok) return;
    const data = await res.json();
    state.customTemplates = Array.isArray(data.items) ? data.items : [];
    const hint = $("customPromptCountHint");
    if (hint) {
      hint.textContent = `${state.customTemplates.length} / ${data.max || 10} disimpan (tidak mengubah template asas .txt)`;
    }
    populatePromptTemplates(_getActiveModelObj(), preserveVal);
    renderCustomPromptList();
  } catch (_err) {
    // senyap jika pelayan belum bersedia
  }
}

function renderCustomPromptList() {
  const box = $("customPromptList");
  if (!box) return;
  const list = Array.isArray(state.customTemplates) ? state.customTemplates : [];
  if (list.length === 0) {
    box.innerHTML = '<div class="muted" style="padding:10px;font-size:12px;">Belum ada template tersimpan.</div>';
    return;
  }
  box.innerHTML = "";
  list.forEach((/** @type {any} */ item) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "cp-item" + (Number(item.id) === _editingCustomPromptId ? " active" : "");
    btn.textContent = item.title;
    btn.title = item.title;
    btn.addEventListener("click", () => {
      _editingCustomPromptId = Number(item.id);
      $("cpTitleInput").value = item.title;
      $("cpBodyInput").value = item.prompt;
      $("btnDeleteCustomPrompt").disabled = false;
      $("cpStatusMsg").textContent = "Mod sunting template sedia ada.";
      renderCustomPromptList();
    });
    box.appendChild(btn);
  });
}

function resetCustomPromptForm() {
  _editingCustomPromptId = null;
  $("cpTitleInput").value = "";
  $("cpBodyInput").value = "";
  $("btnDeleteCustomPrompt").disabled = true;
  $("cpStatusMsg").textContent = "Mod tambah template baharu.";
  renderCustomPromptList();
}

function initCustomPromptUI() {
  const btnOpen = $("btnOpenCustomPromptModal");
  const modal = $("customPromptModal");
  if (!btnOpen || !modal) return;

  btnOpen.addEventListener("click", async (/** @type {Event} */ ev) => {
    ev.preventDefault();
    ev.stopPropagation();
    modal.classList.remove("hidden");
    resetCustomPromptForm();
    await loadCustomPrompts($("promptTemplateSelect").value);
  });

  $("btnCloseCustomPromptModal").addEventListener("click", () => {
    modal.classList.add("hidden");
  });

  $("btnNewCustomPrompt").addEventListener("click", () => {
    resetCustomPromptForm();
    $("cpTitleInput").focus();
  });

  modal.addEventListener("click", (/** @type {Event} */ ev) => {
    if (ev.target === modal) modal.classList.add("hidden");
  });

  $("btnSaveCustomPrompt").addEventListener("click", async () => {
    const title = String($("cpTitleInput").value || "").trim();
    const prompt = String($("cpBodyInput").value || "").trim();
    const msg = $("cpStatusMsg");
    if (!title || !prompt) {
      msg.textContent = "Sila isi nama template dan teks system prompt.";
      return;
    }
    try {
      const res = await fetch("/api/custom_prompts/save", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: _editingCustomPromptId, title, prompt }),
      });
      const data = await res.json();
      if (!res.ok) {
        msg.textContent = data.detail || "Gagal menyimpan template.";
        return;
      }
      _editingCustomPromptId = Number(data.id);
      $("btnDeleteCustomPrompt").disabled = false;
      msg.textContent = `Berjaya disimpan: ${data.title}`;
      await loadCustomPrompts(`custom:${data.id}`);
    } catch (_err) {
      msg.textContent = "Ralat rangkaian semasa menyimpan.";
    }
  });

  $("btnDeleteCustomPrompt").addEventListener("click", async () => {
    if (_editingCustomPromptId === null) return;
    const msg = $("cpStatusMsg");
    try {
      const res = await fetch("/api/custom_prompts/delete", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id: _editingCustomPromptId }),
      });
      if (!res.ok) {
        const data = await res.json();
        msg.textContent = data.detail || "Gagal memadam template.";
        return;
      }
      resetCustomPromptForm();
      msg.textContent = "Template dipadam.";
      await loadCustomPrompts();
    } catch (_err) {
      msg.textContent = "Ralat rangkaian semasa memadam.";
    }
  });

  loadCustomPrompts();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initCustomPromptUI);
} else {
  initCustomPromptUI();
}


/* === MCP MANAGER & PERSISTENT CHECKBOXES === */
async function loadMcpConfigAndPrefs() {
  try {
    const res = await fetch("/api/mcp/config");
    if (!res.ok) return;
    const data = await res.json();
    const prefs = data.prefs || {};
    if (typeof prefs.read_files === "boolean" && $("chkApproveRead")) $("chkApproveRead").checked = prefs.read_files;
    if (typeof prefs.edit_files === "boolean" && $("chkApproveEdit")) $("chkApproveEdit").checked = prefs.edit_files;
    if (typeof prefs.execute_commands === "boolean" && $("chkApproveExec")) $("chkApproveExec").checked = prefs.execute_commands;
    if (typeof prefs.fetch_web === "boolean" && $("chkApproveWeb")) $("chkApproveWeb").checked = prefs.fetch_web;
    if (typeof prefs.use_mcp === "boolean" && $("chkApproveMcp")) $("chkApproveMcp").checked = prefs.use_mcp;

    const hint = $("mcpDbHint");
    if (hint && typeof data.db_bytes === "number") {
      const kb = (data.db_bytes / 1024).toFixed(1);
      hint.textContent = `Tanda Aktif untuk benarkan model guna MCP (DB: ${kb} KB / 10 MB maks)`;
    }
    renderMcpServerList(Array.isArray(data.servers) ? data.servers : []);
  } catch (_err) {
    // senyap jika pelayan belum bersedia
  }
}

async function saveApprovePrefsToDb() {
  try {
    await fetch("/api/mcp/prefs_save", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prefs: getAutoApproveFlags() }),
    });
  } catch (_err) {
    // abaikan ralat rangkaian sementara
  }
}

/** @param {Array<any>} servers */
function renderMcpServerList(servers) {
  const box = $("mcpServerList");
  if (!box) return;
  box.innerHTML = "";
  servers.forEach((/** @type {any} */ srv) => {
    const card = document.createElement("div");
    card.className = "mcp-srv-card";

    const head = document.createElement("div");
    head.className = "mcp-srv-head";
    const lbl = document.createElement("label");
    lbl.className = "chk";
    lbl.style.fontWeight = "600";
    const chk = document.createElement("input");
    chk.type = "checkbox";
    chk.checked = Boolean(srv.enabled);
    const titleSpan = document.createElement("span");
    titleSpan.textContent = srv.display_name || srv.server_id;
    lbl.appendChild(chk);
    lbl.appendChild(titleSpan);

    const badge = document.createElement("span");
    badge.className = "muted";
    badge.style.fontSize = "11px";
    badge.textContent = srv.enabled ? "AKTIF" : "TIDAK AKTIF";
    badge.style.color = srv.enabled ? "#34d399" : "#94a3b8";

    head.appendChild(lbl);
    head.appendChild(badge);

    const desc = document.createElement("div");
    desc.className = "mcp-srv-desc";
    desc.textContent = srv.description || "";

    const keyRow = document.createElement("div");
    keyRow.className = "mcp-key-row";
    const inp = document.createElement("input");
    inp.type = "password";
    inp.placeholder = srv.has_api_key
      ? `API key tersimpan (${srv.api_key_masked}) — biar kosong jika tak ubah`
      : "API key pilihan (kosong pun boleh jalan)";

    const btnSave = document.createElement("button");
    btnSave.type = "button";
    btnSave.className = "btn-primary btn-xs";
    btnSave.textContent = "Simpan";

    const doSave = async (/** @type {boolean} */ includeKey) => {
      const msg = $("mcpStatusMsg");
      /** @type {any} */
      const payload = { server_id: srv.server_id, enabled: chk.checked };
      const val = String(inp.value || "").trim();
      if (includeKey && val) payload.api_key = val;
      try {
        const res = await fetch("/api/mcp/server_save", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
        if (!res.ok) {
          if (msg) msg.textContent = "Gagal menyimpan tetapan MCP.";
          return;
        }
        const data = await res.json();
        badge.textContent = chk.checked ? "AKTIF" : "TIDAK AKTIF";
        badge.style.color = chk.checked ? "#34d399" : "#94a3b8";
        if (includeKey && val) inp.value = "";
        if (msg) msg.textContent = `${srv.display_name}: ${chk.checked ? "Aktif" : "Tidak Aktif"} disimpan.`;
        renderMcpServerList(Array.isArray(data.servers) ? data.servers : []);
      } catch (_err) {
        if (msg) msg.textContent = "Ralat rangkaian semasa menyimpan MCP.";
      }
    };

    chk.addEventListener("change", () => doSave(false));
    btnSave.addEventListener("click", () => doSave(true));

    keyRow.appendChild(inp);
    keyRow.appendChild(btnSave);
    card.appendChild(head);
    card.appendChild(desc);
    card.appendChild(keyRow);
    box.appendChild(card);
  });
}

function initMcpUI() {
  ["chkApproveRead", "chkApproveEdit", "chkApproveExec", "chkApproveWeb", "chkApproveMcp"].forEach((id) => {
    const el = $(id);
    if (el) el.addEventListener("change", saveApprovePrefsToDb);
  });

  const btnOpen = $("btnOpenMcpModal");
  const modal = $("mcpModal");
  if (btnOpen && modal) {
    btnOpen.addEventListener("click", async () => {
      modal.classList.remove("hidden");
      const msg = $("mcpStatusMsg");
      if (msg) msg.textContent = "";
      await loadMcpConfigAndPrefs();
    });
    $("btnCloseMcpModal").addEventListener("click", () => modal.classList.add("hidden"));
    modal.addEventListener("click", (/** @type {Event} */ ev) => {
      if (ev.target === modal) modal.classList.add("hidden");
    });
  }

  loadMcpConfigAndPrefs();
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initMcpUI);
} else {
  initMcpUI();
}

// Sembunyi pilihan KV Cache manual hanya jika VRAM sah dikesan < 3000 MB
document.addEventListener("DOMContentLoaded", async () => {
  try {
    const res = await fetch("/api/status");
    const st = await res.json();
    const rawVram = st?.hardware?.vram_mb ?? st?.hw?.vram_mb ?? st?.vram_mb;
    const hasGpu = st?.hardware?.has_gpu ?? st?.hw?.has_gpu;
    const wrap = document.getElementById("kvCacheWrap");
    if (!wrap) return;
    if (hasGpu === false || (rawVram !== undefined && Number(rawVram) < 3000)) {
      wrap.style.display = "none";
    } else {
      wrap.style.display = "";
    }
  } catch (_) {}
});


// === TO-DO WAITING LIST (PLAN -> ACT, MAKS 40, localStorage) ===
(function initTodoWaitlist() {
  const STORAGE_KEY = "ai_pocket_lab_todo_waitlist_v1";
  const MAX_TODOS = 40;

  /** @returns {Array<{text: string, done: boolean}>} */
  function loadItems() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      const arr = raw ? JSON.parse(raw) : [];
      if (!Array.isArray(arr)) return [];
      return arr
        .filter((it) => it && typeof it.text === "string" && it.text.trim())
        .slice(0, MAX_TODOS)
        .map((it) => ({
          text: it.text.trim(),
          done: Boolean(it.done) || it.status === "done",
          status: typeof it.status === "string" ? it.status : (it.done ? "done" : "pending"),
          note: typeof it.note === "string" ? it.note : "",
        }));
    } catch (_) {
      return [];
    }
  }

  /** @param {Array<{text: string, done: boolean}>} items */
  function saveItems(items) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(items.slice(0, MAX_TODOS)));
    } catch (_) {}
  }

  /** @param {string} s */
  function cleanLabel(s) {
    return s
      .replace(/\*\*/g, "")
      .replace(/__/g, "")
      .replace(/\s+/g, " ")
      .trim();
  }

  /** @param {string} rawText */
  function extractPlanTodos(rawText) {
    if (!rawText || typeof rawText !== "string") return [];
    const lines = rawText.split(/\r?\n/);
    /** @type {Array<{text: string, done: boolean}>} */
    const out = [];

    // 1. Utamakan baris checkbox Markdown: - [ ] ..., * [x] ..., 1. [ ] ...
    const cbRe = /^\s*(?:(?:[-*+]|\d+[.)])\s*)?\[\s*([xX✓ ]?)\s*\]\s+(.+)$/;
    for (const line of lines) {
      const m = line.match(cbRe);
      if (!m) continue;
      const done = m[1].trim() !== "";
      const txt = cleanLabel(m[2]);
      if (txt && txt.length >= 4) {
        out.push({ text: txt, done });
      }
      if (out.length >= MAX_TODOS) break;
    }

    // 2. Fallback jika model lupa tulis [ ]: kesan "Step N:" atau "Langkah N:" (>= 2 baris)
    if (out.length === 0) {
      const stepRe = /^\s*(?:[-*+]\s*|\d+[.)]\s*)?(?:\*\*)?(?:Step|Langkah)\s+\d+\s*[:.-]\s*(.+)$/i;
      /** @type {Array<{text: string, done: boolean}>} */
      const fb = [];
      for (const line of lines) {
        const m = line.match(stepRe);
        if (!m) continue;
        const txt = cleanLabel(line.replace(/^\s*(?:[-*+]\s*|\d+[.)]\s*)?/, ""));
        if (txt && txt.length >= 6) {
          fb.push({ text: txt, done: false });
        }
        if (fb.length >= MAX_TODOS) break;
      }
      if (fb.length >= 2) return fb;
    }

    return out;
  }

  function render() {
    const items = loadItems();
    const doneCnt = items.filter((it) => it.done).length;
    const pendingCnt = items.length - doneCnt;

    const cntEl = document.getElementById("todoWaitCount");
    const btnEl = document.getElementById("btnTodoWaitlist");
    const titleEl = document.getElementById("todoWaitTitle");
    const listEl = document.getElementById("todoWaitList");

    if (cntEl) cntEl.textContent = String(pendingCnt > 0 ? pendingCnt : items.length);
    if (btnEl) {
      btnEl.title = items.length > 0
        ? `To-Do: ${doneCnt}/${items.length} siap (klik untuk semak)`
        : "Senarai menunggu To-Do daripada mod PLAN (maks 40)";
      if (items.length > 0 && pendingCnt > 0) {
        btnEl.style.borderColor = "#22c55e";
        btnEl.style.color = "#86efac";
      } else if (items.length > 0 && pendingCnt === 0) {
        btnEl.style.borderColor = "#3b82f6";
        btnEl.style.color = "#93c5fd";
      } else {
        btnEl.style.borderColor = "";
        btnEl.style.color = "";
      }
    }
    if (titleEl) {
      titleEl.textContent = `To-Do Waiting List (${doneCnt}/${items.length} siap · maks ${MAX_TODOS})`;
    }
    if (!listEl) return;

    if (items.length === 0) {
      listEl.innerHTML = `<p class="muted" style="margin:4px 0;">Tiada senarai menunggu. Jalankan mod PLAN untuk menjana To-Do secara automatik.</p>`;
      return;
    }

    listEl.innerHTML = items.map((it, idx) => {
      const st = /** @type {any} */ (it).status || (it.done ? "done" : "pending");
      let mark = "[ ]";
      let markColor = "#94a3b8";
      if (it.done || st === "done") { mark = "[✓]"; markColor = "#22c55e"; }
      else if (st === "deferred") { mark = "[!]"; markColor = "#f59e0b"; }
      else if (st === "error") { mark = "[x]"; markColor = "#ef4444"; }
      else if (st === "in_progress") { mark = "[~]"; markColor = "#38bdf8"; }
      const txtStyle = (it.done || st === "done")
        ? "text-decoration:line-through;opacity:0.65;"
        : "";
      const noteHtml = /** @type {any} */ (it).note
        ? `<div class="muted" style="font-size:11px;margin-top:2px;">${escapeHtml(String(/** @type {any} */ (it).note))}</div>`
        : "";
      return `
        <div class="todo-wait-row" data-idx="${idx}" style="display:flex;gap:8px;align-items:flex-start;padding:5px 6px;border-radius:6px;cursor:pointer;">
          <span style="font-family:monospace;font-weight:700;color:${markColor};flex-shrink:0;">${mark}</span>
          <div style="min-width:0;">
            <span style="font-size:12px;line-height:1.4;${txtStyle}">${escapeHtml(it.text)}</span>
            ${noteHtml}
          </div>
        </div>
      `;
    }).join("");

    listEl.querySelectorAll(".todo-wait-row").forEach((row) => {
      row.addEventListener("click", () => {
        const idx = Number(row.getAttribute("data-idx"));
        const cur = loadItems();
        if (idx >= 0 && idx < cur.length) {
          cur[idx].done = !cur[idx].done;
          saveItems(cur);
          render();
        }
      });
    });
  }

  /** @type {any} */ (window).__getPlanTodos = function getPlanTodos() {
    return loadItems();
  };

  /** @type {any} */ (window).__capturePlanTodos = function capturePlanTodos(/** @type {string} */ rawText) {
    const parsed = extractPlanTodos(rawText);
    if (parsed.length === 0) return;
    saveItems(parsed);
    render();
  };

  /** @type {any} */ (window).__syncTodoFromToolLogs = function syncTodoFromToolLogs(/** @type {any[]} */ toolLogs) {
    if (!Array.isArray(toolLogs)) return;
    let latestItems = null;
    for (const lg of toolLogs) {
      if (lg && lg.tool === "manage_todo_list" && lg.result && Array.isArray(lg.result.items) && lg.result.items.length > 0) {
        latestItems = lg.result.items;
      }
    }
    if (!latestItems) return;
    const mapped = latestItems.slice(0, MAX_TODOS).map((/** @type {any} */ it) => {
      const st = String(it.status || "pending").toLowerCase();
      return {
        text: String(it.title || "").trim(),
        done: st === "done",
        status: st,
        note: String(it.note || "").trim(),
      };
    }).filter((/** @type {any} */ x) => x.text);
    if (mapped.length === 0) return;
    saveItems(mapped);
    render();
  };

  function bindEvents() {
    const btnOpen = document.getElementById("btnTodoWaitlist");
    const panel = document.getElementById("todoWaitPanel");
    const btnClose = document.getElementById("btnTodoClose");
    const btnClear = document.getElementById("btnTodoClear");
    const btnRun = document.getElementById("btnTodoRunAct");

    if (btnOpen && panel) {
      btnOpen.addEventListener("click", () => {
        panel.classList.toggle("hidden");
        render();
      });
    }
    if (btnClose && panel) {
      btnClose.addEventListener("click", () => panel.classList.add("hidden"));
    }
    if (btnClear) {
      btnClear.addEventListener("click", () => {
        saveItems([]);
        render();
      });
    }
    if (btnRun) {
      btnRun.addEventListener("click", () => {
        const items = loadItems();
        if (items.length === 0) return;
        const target = items.filter((it) => !it.done);
        const listToRun = target.length > 0 ? target : items;
        const seenTodo = new Set();
        const uniqueList = listToRun.filter((it) => {
          const k = String(it.text || "").trim().toLowerCase();
          if (!k || seenTodo.has(k)) return false;
          seenTodo.add(k);
          return true;
        });
        const promptLines = uniqueList.map((it) => `- [ ] ${it.text}`).join("\n");
        if (typeof setAgentMode === "function") setAgentMode("act");
        const input = /** @type {HTMLTextAreaElement | null} */ (document.getElementById("promptInput"));
        if (input) {
          input.value = `Laksanakan semua langkah To-Do berikut mengikut turutan sehingga selesai:\n\n${promptLines}`;
          input.focus();
        }
        if (panel) panel.classList.add("hidden");
      });
    }
    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bindEvents);
  } else {
    bindEvents();
  }
})();


// === USER TERMINAL (PowerShell 7 / New Terminal, maks 2000 baris) ===
(function initUserTerminal() {
  const MAX_TERM_LINES = 2000;
  /** @type {string[]} */
  const history = [];
  let histIdx = -1;
  let running = false;

  /** @param {string} txt */
  function appendTerm(txt) {
    const out = document.getElementById("userTerminalOut");
    if (!out) return;
    const combined = (out.textContent ? out.textContent + "\n" : "") + txt;
    const lines = combined.split(/\r?\n/);
    out.textContent = lines.length > MAX_TERM_LINES
      ? lines.slice(-MAX_TERM_LINES).join("\n")
      : combined;
    out.scrollTop = out.scrollHeight;
  }

  /** @returns {"pwsh" | "bash"} */
  function getActiveTermShell() {
    const sel = /** @type {HTMLSelectElement | null} */ (document.getElementById("termShellSelect"));
    return sel && sel.value === "bash" ? "bash" : "pwsh";
  }

  function syncShellPromptUI() {
    const sh = getActiveTermShell();
    const promptEl = document.getElementById("termPromptSymbol");
    const inp = /** @type {HTMLInputElement | null} */ (document.getElementById("userTerminalInput"));
    if (promptEl) {
      promptEl.textContent = sh === "bash" ? "$" : "PS>";
      promptEl.style.color = sh === "bash" ? "#4ec9b0" : "#4fc1ff";
    }
    if (inp) {
      inp.placeholder = sh === "bash"
        ? "Contoh: ls -la  |  pwd  |  python --version  |  grep -rn foo ."
        : "Contoh: ls  |  python --version  |  node --check script.js";
    }
  }

  function clearNewTerminal() {
    const out = document.getElementById("userTerminalOut");
    const badge = document.getElementById("termShellBadge");
    const sh = getActiveTermShell();
    const label = sh === "bash" ? "Bash (sh/bash)" : "PowerShell 7 (pwsh)";
    if (out) out.textContent = `Sesi New Terminal (${label}) dimulakan. Maks 2000 baris.`;
    if (badge) badge.textContent = `${sh} · Siap · Maks 2000 baris`;
    syncShellPromptUI();
    const inp = /** @type {HTMLInputElement | null} */ (document.getElementById("userTerminalInput"));
    if (inp) inp.focus();
  }

  async function runCmd() {
    if (running) return;
    const inp = /** @type {HTMLInputElement | null} */ (document.getElementById("userTerminalInput"));
    const badge = document.getElementById("termShellBadge");
    const wsInputEl = /** @type {HTMLInputElement | null} */ (document.getElementById("wsPathInput"));
    const wsHistEl = /** @type {HTMLSelectElement | null} */ (document.getElementById("wsHistorySelect"));
    const cmd = inp ? inp.value.trim() : "";
    if (!cmd) return;
    const ws = String(
      (wsInputEl ? wsInputEl.value.trim() : "") ||
      (typeof state !== "undefined" && state.activeWorkspace) ||
      (typeof wsLastRootPath !== "undefined" && wsLastRootPath) ||
      (wsHistEl ? wsHistEl.value.trim() : "") ||
      ""
    ).trim();
    const sh = getActiveTermShell();

    history.push(cmd);
    histIdx = history.length;
    if (inp) inp.value = "";
    appendTerm(`\n${sh === "bash" ? "$" : "PS>"} ${cmd}`);
    running = true;
    if (badge) badge.textContent = `Menjalankan (${sh})...`;

    try {
      const res = await fetch("/api/terminal/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ workspace_path: ws, command: cmd, shell: sh, timeout_sec: 45 }),
      });
      const data = await res.json();
      if (!res.ok) {
        appendTerm(`[RALAT] ${data.detail || "Gagal menjalankan arahan."}`);
      } else {
        if (data.stdout) appendTerm(String(data.stdout).replace(/\s+$/, ""));
        if (data.stderr) appendTerm(`[STDERR]\n${String(data.stderr).replace(/\s+$/, "")}`);
        if (badge) badge.textContent = `${data.shell || "pwsh"} · exit=${data.returncode}`;
      }
    } catch (err) {
      appendTerm(`[RALAT] ${String(err)}`);
    } finally {
      running = false;
      if (inp) inp.focus();
    }
  }

  function bind() {
    const btnOpen = document.getElementById("btnOpenTerminal");
    const btnClose = document.getElementById("btnCloseTerminal");
    const btnNew = document.getElementById("btnNewTerminal");
    const btnRun = document.getElementById("btnRunTerminalCmd");
    const modal = document.getElementById("userTerminalModal");
    const inp = /** @type {HTMLInputElement | null} */ (document.getElementById("userTerminalInput"));

    if (btnOpen && modal) {
      btnOpen.addEventListener("click", () => {
        modal.classList.remove("hidden");
        syncShellPromptUI();
        if (inp) inp.focus();
      });
    }
    const shellSel = /** @type {HTMLSelectElement | null} */ (document.getElementById("termShellSelect"));
    if (shellSel) {
      shellSel.addEventListener("change", () => {
        syncShellPromptUI();
        const sh = getActiveTermShell();
        appendTerm(`\n[SHELL DITUKAR KE: ${sh === "bash" ? "Bash (sh/bash)" : "PowerShell 7 (pwsh)"}]`);
        if (inp) inp.focus();
      });
    }
    /** @type {any} */ (window).__syncTermShellUI = syncShellPromptUI;
    syncShellPromptUI();
    if (btnClose && modal) {
      btnClose.addEventListener("click", () => modal.classList.add("hidden"));
    }
    if (modal) {
      modal.addEventListener("click", (/** @type {Event} */ ev) => {
        if (ev.target === modal) modal.classList.add("hidden");
      });
    }
    if (btnNew) btnNew.addEventListener("click", clearNewTerminal);
    if (btnRun) btnRun.addEventListener("click", runCmd);
    if (inp) {
      inp.addEventListener("keydown", (/** @type {KeyboardEvent} */ ev) => {
        if (ev.key === "Enter") {
          ev.preventDefault();
          runCmd();
        } else if (ev.key === "ArrowUp") {
          if (history.length > 0 && histIdx > 0) {
            histIdx -= 1;
            inp.value = history[histIdx];
          }
        } else if (ev.key === "ArrowDown") {
          if (histIdx < history.length - 1) {
            histIdx += 1;
            inp.value = history[histIdx];
          } else {
            histIdx = history.length;
            inp.value = "";
          }
        }
      });
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }
})();


// === TOGGLE PANEL SISI KIRI / KANAN (Fokus Chat Luas) ===
(function initPaneToggles() {
  function bind() {
    const ws = document.querySelector(".workspace");
    const btnL = document.getElementById("btnToggleLeftPane");
    const btnR = document.getElementById("btnToggleRightPane");
    if (!ws) return;
    if (btnL) {
      btnL.addEventListener("click", () => {
        const hidden = ws.classList.toggle("hide-left");
        btnL.innerHTML = hidden ? "&#9654;" : "&#9664;";
      });
    }
    if (btnR) {
      btnR.addEventListener("click", () => {
        const hidden = ws.classList.toggle("hide-right");
        btnR.innerHTML = hidden ? "&#9664;" : "&#9654;";
      });
    }
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }
})();


// === SESI 1: KAD PANEL KIRI COLLAPSIBLE, TOAST & PINTASAN VS CODE ===
/** @param {string} msg */
function showVscodeToast(msg) {
  const el = document.getElementById("vscodeToast");
  if (!el) return;
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(/** @type {any} */ (window).__vscodeToastTimer);
  /** @type {any} */ (window).__vscodeToastTimer = setTimeout(() => {
    el.classList.add("hidden");
  }, 1900);
}

(function initVscodeLayoutAndShortcuts() {
  const STORE_KEY = "ai_pocket_collapsed_cards_v1";

  function loadCollapsedMap() {
    try {
      return JSON.parse(localStorage.getItem(STORE_KEY) || "{}") || {};
    } catch (_) {
      return {};
    }
  }

  /** @param {Record<string, boolean>} map */
  function saveCollapsedMap(map) {
    try {
      localStorage.setItem(STORE_KEY, JSON.stringify(map));
    } catch (_) {}
  }

  function bind() {
    const agentShellEl = /** @type {HTMLSelectElement | null} */ (document.getElementById("agentShellSelect"));
    if (agentShellEl) {
      try {
        const savedShell = localStorage.getItem("ai_pocket_agent_shell_v1");
        if (savedShell === "pwsh" || savedShell === "bash") agentShellEl.value = savedShell;
      } catch (_) {}
      agentShellEl.addEventListener("change", () => {
        try { localStorage.setItem("ai_pocket_agent_shell_v1", agentShellEl.value); } catch (_) {}
        showVscodeToast(`Shell ejen ditukar ke ${agentShellEl.value === "bash" ? "GNU Bash (Pendrive)" : "PowerShell 7 (Pendrive)"}`);
      });
    }
    const saved = loadCollapsedMap();
    document.querySelectorAll(".collapsible-card").forEach((card) => {
      const cid = card.getAttribute("data-card-id") || "";
      if (cid && saved[cid]) card.classList.add("is-collapsed");
      const title = card.querySelector(".card-toggle-title");
      if (!title) return;
      title.addEventListener("click", (ev) => {
        ev.stopPropagation();
        const collapsed = card.classList.toggle("is-collapsed");
        if (cid) {
          const cur = loadCollapsedMap();
          cur[cid] = collapsed;
          saveCollapsedMap(cur);
        }
      });
    });

    document.addEventListener("keydown", (ev) => {
      // Ctrl+B: Sorok / Buka Panel Kiri (gaya VS Code)
      if ((ev.ctrlKey || ev.metaKey) && !ev.shiftKey && !ev.altKey && ev.key.toLowerCase() === "b") {
        const tag = (document.activeElement && document.activeElement.tagName || "").toLowerCase();
        if (tag !== "input" && tag !== "textarea") {
          ev.preventDefault();
          const btnL = document.getElementById("btnToggleLeftPane");
          if (btnL) btnL.click();
        }
      }
      // Ctrl+` : Buka / Tutup Terminal (gaya VS Code)
      if ((ev.ctrlKey || ev.metaKey) && ev.key === "`") {
        ev.preventDefault();
        const modal = document.getElementById("userTerminalModal");
        if (modal) {
          const willOpen = modal.classList.contains("hidden");
          modal.classList.toggle("hidden");
          if (willOpen) {
            if (typeof /** @type {any} */ (window).__syncTermShellUI === "function") {
              /** @type {any} */ (window).__syncTermShellUI();
            }
            const inp = document.getElementById("userTerminalInput");
            if (inp) inp.focus();
          }
        }
      }
      // Escape: Tutup modal atau menu konteks terbuka
      if (ev.key === "Escape") {
        const ctxMenu = document.getElementById("wsContextMenu");
        if (ctxMenu && !ctxMenu.classList.contains("hidden")) {
          ctxMenu.classList.add("hidden");
          return;
        }
        ["userTerminalModal", "filePreviewModal", "stagingModal", "folderModal", "docsModal", "diagModal", "customPromptModal", "mcpModal"].forEach((mid) => {
          const m = document.getElementById(mid);
          if (m && !m.classList.contains("hidden")) m.classList.add("hidden");
        });
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }
})();

// === SESI 3: ENJIN PAPARAN KOD GAYA CODEMIRROR 6 (100% OFFLINE) ===
/** @param {string} fileName */
function detectCm6Lang(fileName) {
  const low = String(fileName || "").toLowerCase();
  if (low.endsWith(".py")) return { id: "python", label: "Python" };
  if (low.endsWith(".js") || low.endsWith(".mjs") || low.endsWith(".cjs") || low.endsWith(".ts")) return { id: "js", label: "JavaScript" };
  if (low.endsWith(".html") || low.endsWith(".htm") || low.endsWith(".svg") || low.endsWith(".xml")) return { id: "html", label: "HTML" };
  if (low.endsWith(".css")) return { id: "css", label: "CSS" };
  if (low.endsWith(".json")) return { id: "json", label: "JSON" };
  if (low.endsWith(".sh") || low.endsWith(".bash") || low.endsWith(".ps1") || low.endsWith(".bat")) return { id: "shell", label: "Shell / Script" };
  if (low.endsWith(".md")) return { id: "md", label: "Markdown" };
  return { id: "plain", label: "Plain Text" };
}

/**
 * @param {string} lineText
 * @param {string} langId
 * @returns {string}
 */
function highlightCm6Line(lineText, langId) {
  const esc = escapeHtml(lineText);
  if (!esc || langId === "plain") return esc || " ";

  if (langId === "json") {
    return esc.replace(
      /(&quot;(?:\\.|[^&]|&(?!quot;))*?&quot;)(\s*:)?|\b(true|false|null)\b|\b(-?\d+(?:\.\d+)?)\b/g,
      (m, strTok, colon, boolTok, numTok) => {
        if (strTok && colon) return `<span class="tok-prop">${strTok}</span>${colon}`;
        if (strTok) return `<span class="tok-str">${strTok}</span>`;
        if (boolTok) return `<span class="tok-kw">${boolTok}</span>`;
        if (numTok) return `<span class="tok-num">${numTok}</span>`;
        return m;
      }
    );
  }

  if (langId === "html") {
    return esc.replace(
      /(&lt;!--.*?--&gt;)|(&lt;\/?[a-zA-Z0-9_-]+)|(\/?&gt;)|(\s[a-zA-Z0-9_:-]+)(=)(&quot;[^"]*?&quot;|&#39;[^']*?&#39;)/g,
      (m, cmt, tagOpen, tagClose, attr, eq, val) => {
        if (cmt) return `<span class="tok-cmt">${cmt}</span>`;
        if (tagOpen) return `<span class="tok-tag">${tagOpen}</span>`;
        if (tagClose) return `<span class="tok-tag">${tagClose}</span>`;
        if (attr) return `<span class="tok-attr">${attr}</span>${eq}<span class="tok-str">${val}</span>`;
        return m;
      }
    );
  }

  if (langId === "css") {
    return esc.replace(
      /(\/\*.*?\*\/)|([a-zA-Z-]+)(\s*:)|(\b\d+(?:\.\d+)?(?:px|rem|em|%|vh|vw|s|ms)?\b)|(#[0-9a-fA-F]{3,8}\b)/g,
      (m, cmt, prop, colon, num, hex) => {
        if (cmt) return `<span class="tok-cmt">${cmt}</span>`;
        if (prop) return `<span class="tok-prop">${prop}</span>${colon}`;
        if (num) return `<span class="tok-num">${num}</span>`;
        if (hex) return `<span class="tok-str">${hex}</span>`;
        return m;
      }
    );
  }

  if (langId === "python") {
    return esc.replace(
      /(#.*$)|(&quot;(?:\\.|[^&]|&(?!quot;))*?&quot;|&#39;(?:\\.|[^&]|&(?!#39;))*?&#39;)|\b(def|class|return|import|from|as|if|elif|else|for|while|try|except|finally|with|async|await|yield|pass|break|continue|True|False|None|and|or|not|in|is|raise|assert|lambda)\b|\b(\d+(?:\.\d+)?)\b/g,
      (m, cmt, strTok, kw, num) => {
        if (cmt) return `<span class="tok-cmt">${cmt}</span>`;
        if (strTok) return `<span class="tok-str">${strTok}</span>`;
        if (kw) return `<span class="tok-kw">${kw}</span>`;
        if (num) return `<span class="tok-num">${num}</span>`;
        return m;
      }
    );
  }

  if (langId === "js") {
    return esc.replace(
      /(\/\/.*$)|(&quot;(?:\\.|[^&]|&(?!quot;))*?&quot;|&#39;(?:\\.|[^&]|&(?!#39;))*?&#39;|`[^`]*`)|\b(const|let|var|function|async|await|return|if|else|for|while|switch|case|break|continue|try|catch|finally|throw|new|class|extends|import|export|default|true|false|null|undefined|typeof)\b|\b(\d+(?:\.\d+)?)\b/g,
      (m, cmt, strTok, kw, num) => {
        if (cmt) return `<span class="tok-cmt">${cmt}</span>`;
        if (strTok) return `<span class="tok-str">${strTok}</span>`;
        if (kw) return `<span class="tok-kw">${kw}</span>`;
        if (num) return `<span class="tok-num">${num}</span>`;
        return m;
      }
    );
  }

  if (langId === "shell") {
    return esc.replace(
      /(#.*$)|(&quot;[^"]*?&quot;|&#39;[^']*?&#39;)|\b(if|then|else|fi|for|do|done|echo|cd|export|set|exit|function|return)\b/g,
      (m, cmt, strTok, kw) => {
        if (cmt) return `<span class="tok-cmt">${cmt}</span>`;
        if (strTok) return `<span class="tok-str">${strTok}</span>`;
        if (kw) return `<span class="tok-kw">${kw}</span>`;
        return m;
      }
    );
  }

  if (langId === "md") {
    if (/^\s*#{1,6}\s/.test(lineText)) return `<span class="tok-fn">${esc}</span>`;
    return esc.replace(/(`[^`]+`)/g, '<span class="tok-str">$1</span>');
  }

  return esc;
}

/**
 * @param {HTMLElement} container
 * @param {string} content
 * @param {string} fileName
 * @param {number} sizeBytes
 */
function renderCodeMirror6Preview(container, content, fileName, sizeBytes) {
  if (!container) return;
  const lang = detectCm6Lang(fileName);
  const rawLines = String(content || "").replace(/\r\n/g, "\n").split("\n");
  const totalLines = rawLines.length;
  const kb = (Number(sizeBytes || 0) / 1024).toFixed(1);

  container.innerHTML = `
    <div class="cm6-toolbar">
      <div class="cm6-find-wrap">
        <input type="text" class="cm6-find-input" placeholder="Cari dalam fail... (Enter = seterusnya)" />
        <span class="cm6-find-count">0 / 0</span>
        <button type="button" class="btn-mini cm6-prev-btn" title="Padanan sebelumnya">&uarr;</button>
        <button type="button" class="btn-mini cm6-next-btn" title="Padanan seterusnya">&darr;</button>
      </div>
      <div style="display:flex;gap:6px;align-items:center;">
        <button type="button" class="btn-mini cm6-wrap-btn" title="Tukar balutan baris (Word Wrap)">Wrap: OFF</button>
      </div>
    </div>
    <div class="cm6-scroller">
      <div class="cm6-lines"></div>
    </div>
    <div class="cm6-statusbar">
      <div class="cm6-status-group">
        <span class="cm6-st-ln">Ln 1</span>
        <span>${totalLines} baris</span>
        <span>${kb} KB</span>
      </div>
      <div class="cm6-status-group">
        <span>UTF-8</span>
        <span>${escapeHtml(lang.label)}</span>
      </div>
    </div>
  `;

  const linesBox = container.querySelector(".cm6-lines");
  const stLn = container.querySelector(".cm6-st-ln");
  const findInp = /** @type {HTMLInputElement | null} */ (container.querySelector(".cm6-find-input"));
  const findCnt = container.querySelector(".cm6-find-count");
  const prevBtn = container.querySelector(".cm6-prev-btn");
  const nextBtn = container.querySelector(".cm6-next-btn");
  const wrapBtn = container.querySelector(".cm6-wrap-btn");
  if (!linesBox) return;

  const frag = document.createDocumentFragment();
  /** @type {HTMLElement[]} */
  const rowEls = [];
  rawLines.forEach((ln, idx) => {
    const row = document.createElement("div");
    row.className = idx === 0 ? "cm6-line is-active" : "cm6-line";
    row.dataset.line = String(idx + 1);
    const gutter = document.createElement("span");
    gutter.className = "cm6-gutter";
    gutter.textContent = String(idx + 1);
    const code = document.createElement("span");
    code.className = "cm6-code";
    code.innerHTML = highlightCm6Line(ln, lang.id);
    row.appendChild(gutter);
    row.appendChild(code);
    row.addEventListener("click", () => {
      rowEls.forEach((r) => r.classList.remove("is-active"));
      row.classList.add("is-active");
      if (stLn) stLn.textContent = `Ln ${idx + 1}`;
    });
    rowEls.push(row);
    frag.appendChild(row);
  });
  linesBox.appendChild(frag);

  /** @type {number[]} */
  let hitIndices = [];
  let curHitPos = -1;

  /** @param {number} pos */
  function focusHit(pos) {
    rowEls.forEach((r) => r.classList.remove("is-find-cur"));
    if (!hitIndices.length) {
      if (findCnt) findCnt.textContent = "0 / 0";
      return;
    }
    curHitPos = (pos + hitIndices.length) % hitIndices.length;
    const rowIdx = hitIndices[curHitPos];
    const row = rowEls[rowIdx];
    if (row) {
      row.classList.add("is-find-cur");
      row.scrollIntoView({ block: "center", behavior: "smooth" });
      if (stLn) stLn.textContent = `Ln ${rowIdx + 1}`;
    }
    if (findCnt) findCnt.textContent = `${curHitPos + 1} / ${hitIndices.length}`;
  }

  function runFind() {
    const q = findInp ? findInp.value.trim().toLowerCase() : "";
    hitIndices = [];
    curHitPos = -1;
    rowEls.forEach((r, i) => {
      r.classList.remove("is-find-hit", "is-find-cur");
      if (q && rawLines[i].toLowerCase().includes(q)) {
        r.classList.add("is-find-hit");
        hitIndices.push(i);
      }
    });
    if (hitIndices.length) focusHit(0);
    else if (findCnt) findCnt.textContent = "0 / 0";
  }

  if (findInp) {
    findInp.addEventListener("input", runFind);
    findInp.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter") {
        ev.preventDefault();
        if (hitIndices.length) focusHit(ev.shiftKey ? curHitPos - 1 : curHitPos + 1);
      }
    });
  }
  if (prevBtn) prevBtn.addEventListener("click", () => { if (hitIndices.length) focusHit(curHitPos - 1); });
  if (nextBtn) nextBtn.addEventListener("click", () => { if (hitIndices.length) focusHit(curHitPos + 1); });
  if (wrapBtn) {
    wrapBtn.addEventListener("click", () => {
      const wrapped = container.classList.toggle("is-wrap");
      wrapBtn.textContent = wrapped ? "Wrap: ON" : "Wrap: OFF";
    });
  }
}
