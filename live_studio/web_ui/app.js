(() => {
  const state = {
    project: "",
    entry: "index.html",
    mode: "ask",
    attachedSnapshot: null,
    tool: "pen",
    drawing: false,
    annotated: false,
    startX: 0,
    startY: 0,
    undoStack: [],
    baseSnapshotImageData: null,
  };

  const el = {
    projectSelect: document.getElementById("projectSelect"),
    refreshProjectsBtn: document.getElementById("refreshProjectsBtn"),
    viewportSelect: document.getElementById("viewportSelect"),
    reloadCanvasBtn: document.getElementById("reloadCanvasBtn"),
    snapshotBtn: document.getElementById("snapshotBtn"),
    pasteSnapBtn: document.getElementById("pasteSnapBtn"),
    openUploadBtn: document.getElementById("openUploadBtn"),
    fileImgInput: document.getElementById("fileImgInput"),
    fileTree: document.getElementById("fileTree"),
    snapshotList: document.getElementById("snapshotList"),
    previewFrame: document.getElementById("previewFrame"),
    statusBar: document.getElementById("statusBar"),
    modeGroup: document.getElementById("modeGroup"),
    modelSelect: document.getElementById("modelSelect"),
    thinkingToggle: document.getElementById("thinkingToggle"),
    chatMessages: document.getElementById("chatMessages"),
    chatInput: document.getElementById("chatInput"),
    sendChatBtn: document.getElementById("sendChatBtn"),
    clearChatBtn: document.getElementById("clearChatBtn"),
    attachedChip: document.getElementById("attachedChip"),
    editorModal: document.getElementById("editorModal"),
    closeEditorBtn: document.getElementById("closeEditorBtn"),
    annotCanvas: document.getElementById("annotCanvas"),
    drawColor: document.getElementById("drawColor"),
    drawWidth: document.getElementById("drawWidth"),
    undoDrawBtn: document.getElementById("undoDrawBtn"),
    clearDrawBtn: document.getElementById("clearDrawBtn"),
    exportFormat: document.getElementById("exportFormat"),
    exportDim: document.getElementById("exportDim"),
    webpQuality: document.getElementById("webpQuality"),
    saveSnapshotBtn: document.getElementById("saveSnapshotBtn"),
    attachVlmBtn: document.getElementById("attachVlmBtn"),
    exportInfo: document.getElementById("exportInfo"),
  };

  const ctx = el.annotCanvas.getContext("2d");

  const setStatus = (msg) => {
    el.statusBar.textContent = msg;
  };

  async function api(url, opts = {}) {
    const res = await fetch(url, opts);
    return res.json();
  }

  async function loadProjects() {
    const data = await api("/api/projects");
    el.projectSelect.innerHTML = "";
    const list = data.projects || [];
    if (!list.length) {
      const opt = document.createElement("option");
      opt.value = "";
      opt.textContent = "(Tiada folder projek)";
      el.projectSelect.appendChild(opt);
      return;
    }
    list.forEach((p) => {
      const opt = document.createElement("option");
      opt.value = p;
      opt.textContent = p;
      el.projectSelect.appendChild(opt);
    });
    if (!state.project || !list.includes(state.project)) {
      state.project = list[0];
    }
    el.projectSelect.value = state.project;
    await openProject(state.project);
  }

  async function openProject(folder) {
    state.project = folder;
    if (!folder) return;
    setStatus(`Memuatkan folder ${folder}…`);
    const data = await api(`/api/files?project=${encodeURIComponent(folder)}`);
    el.fileTree.innerHTML = "";
    const files = data.files || [];
    let defaultHtml = files.find((f) => f === "index.html") || files.find((f) => f.endsWith(".html")) || "";
    state.entry = defaultHtml;

    if (!Array.isArray(state.refFiles)) state.refFiles = [];
    renderFileTree(folder, files);
    reloadCanvas();
    await loadMessages();
    await loadSnapshots();
  }

  function reloadCanvas() {
    if (!state.project || !state.entry) {
      el.previewFrame.src = "about:blank";
      setStatus(`Folder ${state.project || "-"} tiada fail HTML untuk pratonton.`);
      return;
    }
    const ts = Date.now();
    el.previewFrame.src = `/preview/${state.project}/${state.entry}?t=${ts}`;
    setStatus(`Canvas aktif: ${state.project}/${state.entry}`);
  }

  async function loadMessages() {
    if (!state.project) return;
    const data = await api(`/api/messages?project=${encodeURIComponent(state.project)}`);
    el.chatMessages.innerHTML = "";
    (data.messages || []).forEach((m) => renderMessage(m));
    el.chatMessages.scrollTop = el.chatMessages.scrollHeight;
  }

  function renderMessage(m) {
    const div = document.createElement("div");
    div.className = `msg ${m.role === "user" ? "user" : "assistant"}`;
    const meta = document.createElement("div");
    meta.className = "meta";
    meta.textContent = `${m.role.toUpperCase()} · ${m.mode || ""} ${m.model_code || ""}`.trim();
    const body = document.createElement("div");
    body.textContent = m.content || "";
    div.appendChild(meta);
    div.appendChild(body);
    el.chatMessages.appendChild(div);
  }

  async function loadSnapshots() {
    const data = await api(`/api/snapshots?project=${encodeURIComponent(state.project || "")}`);
    el.snapshotList.innerHTML = "";
    const snaps = data.snapshots || [];
    if (!snaps.length) {
      el.snapshotList.textContent = "Tiada snapshot lagi.";
      return;
    }
    snaps.forEach((s) => {
      const div = document.createElement("div");
      div.className = "snap-item";
      div.textContent = `${s.img_format} ${s.width_px}x${s.height_px} (${s.size_kb} KB) ${s.annotated ? "✎" : ""}`;
      div.title = s.file_path;
      div.onclick = () => setAttachedSnapshot(s);
      el.snapshotList.appendChild(div);
    });
  }

  function setAttachedSnapshot(snap) {
    state.attachedSnapshot = snap;
    if (!snap) {
      el.attachedChip.classList.add("hidden");
      el.attachedChip.innerHTML = "";
      return;
    }
    el.attachedChip.classList.remove("hidden");
    el.attachedChip.innerHTML = `<span>📎 ${snap.file_name} (${snap.size_kb} KB)</span><button class="btn small" id="detachSnapBtn">X</button>`;
    document.getElementById("detachSnapBtn").onclick = () => setAttachedSnapshot(null);
  }

  function openEditorWithImage(img) {
    const maxW = 1280;
    const scale = img.width > maxW ? maxW / img.width : 1;
    el.annotCanvas.width = Math.round(img.width * scale);
    el.annotCanvas.height = Math.round(img.height * scale);
    ctx.drawImage(img, 0, 0, el.annotCanvas.width, el.annotCanvas.height);
    state.undoStack = [ctx.getImageData(0, 0, el.annotCanvas.width, el.annotCanvas.height)];
    state.annotated = false;
    el.exportInfo.textContent = `Dimensi asal editor: ${el.annotCanvas.width}x${el.annotCanvas.height}px`;
    el.editorModal.classList.remove("hidden");
  }

  async function captureScreenSnapshot() {
    try {
      const stream = await navigator.mediaDevices.getDisplayMedia({ video: { preferCurrentTab: true } });
      const video = document.createElement("video");
      video.srcObject = stream;
      await video.play();
      const tmp = document.createElement("canvas");
      tmp.width = video.videoWidth;
      tmp.height = video.videoHeight;
      tmp.getContext("2d").drawImage(video, 0, 0);
      stream.getTracks().forEach((t) => t.stop());
      const img = new Image();
      img.onload = () => openEditorWithImage(img);
      img.src = tmp.toDataURL("image/png");
    } catch (err) {
      setStatus(`Snapshot dibatalkan atau guna Upload/Paste Img: ${err.message}`);
    }
  }

  function loadImageFromBlob(blob) {
    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = () => openEditorWithImage(img);
      img.src = reader.result;
    };
    reader.readAsDataURL(blob);
  }

  function canvasCoords(e) {
    const r = el.annotCanvas.getBoundingClientRect();
    return {
      x: (e.clientX - r.left) * (el.annotCanvas.width / r.width),
      y: (e.clientY - r.top) * (el.annotCanvas.height / r.height),
    };
  }

  el.annotCanvas.addEventListener("pointerdown", (e) => {
    state.drawing = true;
    const pt = canvasCoords(e);
    state.startX = pt.x;
    state.startY = pt.y;
    state.baseSnapshotImageData = ctx.getImageData(0, 0, el.annotCanvas.width, el.annotCanvas.height);
    if (state.tool === "pen") {
      ctx.beginPath();
      ctx.moveTo(pt.x, pt.y);
      ctx.strokeStyle = el.drawColor.value;
      ctx.lineWidth = Number(el.drawWidth.value);
      ctx.lineCap = "round";
    }
  });

  el.annotCanvas.addEventListener("pointermove", (e) => {
    if (!state.drawing) return;
    const pt = canvasCoords(e);
    if (state.tool === "pen") {
      ctx.lineTo(pt.x, pt.y);
      ctx.stroke();
      return;
    }
    ctx.putImageData(state.baseSnapshotImageData, 0, 0);
    ctx.strokeStyle = el.drawColor.value;
    ctx.lineWidth = Number(el.drawWidth.value);
    if (state.tool === "rect") {
      ctx.strokeRect(state.startX, state.startY, pt.x - state.startX, pt.y - state.startY);
    } else if (state.tool === "arrow") {
      drawArrow(state.startX, state.startY, pt.x, pt.y);
    }
  });

  el.annotCanvas.addEventListener("pointerup", () => {
    if (!state.drawing) return;
    state.drawing = false;
    state.annotated = true;
    state.undoStack.push(ctx.getImageData(0, 0, el.annotCanvas.width, el.annotCanvas.height));
  });

  function drawArrow(x1, y1, x2, y2) {
    const head = 12 + Number(el.drawWidth.value);
    const angle = Math.atan2(y2 - y1, x2 - x1);
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.lineTo(x2 - head * Math.cos(angle - Math.PI / 6), y2 - head * Math.sin(angle - Math.PI / 6));
    ctx.moveTo(x2, y2);
    ctx.lineTo(x2 - head * Math.cos(angle + Math.PI / 6), y2 - head * Math.sin(angle + Math.PI / 6));
    ctx.stroke();
  }

  async function saveSnapshot(attachToChat = false) {
    el.exportInfo.textContent = "Menyimpan & memampatkan…";
    const dataUri = el.annotCanvas.toDataURL("image/png");
    const payload = {
      project: state.project || "canvas",
      image_data: dataUri,
      img_format: el.exportFormat.value,
      max_dim: Number(el.exportDim.value),
      webp_quality: Number(el.webpQuality.value || 82),
      annotated: state.annotated,
    };
    const res = await api("/api/snapshot", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      el.exportInfo.textContent = `Ralat: ${res.error}`;
      return;
    }
    el.exportInfo.textContent = `Tersimpan: ${res.file_name} (${res.width_px}x${res.height_px}px, ${res.size_kb} KB)`;
    await loadSnapshots();
    if (attachToChat) {
      setAttachedSnapshot(res);
      el.editorModal.classList.add("hidden");
      setStatus(`Snapshot ${res.file_name} dilampirkan ke Chat VLM.`);
    }
  }

  function renderRefChips() {
    const bar = document.getElementById("refChipsBar");
    if (!bar) return;
    const list = state.refFiles || [];
    bar.innerHTML = "";
    if (!list.length) {
      bar.classList.add("hidden");
      return;
    }
    bar.classList.remove("hidden");
    list.forEach((fp) => {
      const chip = document.createElement("span");
      chip.className = "ref-chip";
      const label = document.createElement("span");
      label.textContent = fp;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = "×";
      btn.title = "Buang rujukan fail";
      btn.onclick = () => {
        state.refFiles = state.refFiles.filter((x) => x !== fp);
        renderRefChips();
      };
      chip.appendChild(label);
      chip.appendChild(btn);
      bar.appendChild(chip);
    });
  }

  function addRefFile(fp) {
    if (!Array.isArray(state.refFiles)) state.refFiles = [];
    if (!state.refFiles.includes(fp)) {
      state.refFiles.push(fp);
      renderRefChips();
    }
  }

  async function openCodePreview(relPath) {
    const modal = document.getElementById("codeModal");
    const title = document.getElementById("codeModalTitle");
    const body = document.getElementById("codeModalBody");
    const toggleBtn = document.getElementById("toggleRefFromModalBtn");
    if (!modal || !title || !body) return;
    title.textContent = `${state.project}/${relPath}`;
    body.textContent = "Memuatkan isi fail…";
    modal.classList.remove("hidden");
    if (toggleBtn) {
      toggleBtn.onclick = () => {
        addRefFile(relPath);
        modal.classList.add("hidden");
      };
    }
    try {
      const res = await api(
        `/api/file?project=${encodeURIComponent(state.project)}&path=${encodeURIComponent(relPath)}`
      );
      body.textContent = res.ok ? (res.content || "(Fail kosong)") : `RALAT: ${res.error}`;
    } catch (err) {
      body.textContent = `Ralat baca fail: ${err.message}`;
    }
  }

  function buildTreeObject(files) {
    const root = { __dirs: {}, __files: [] };
    files.forEach((fullPath) => {
      const parts = fullPath.split("/");
      let node = root;
      for (let i = 0; i < parts.length - 1; i++) {
        const d = parts[i];
        if (!node.__dirs[d]) node.__dirs[d] = { __dirs: {}, __files: [] };
        node = node.__dirs[d];
      }
      node.__files.push({ name: parts[parts.length - 1], path: fullPath });
    });
    return root;
  }

  function renderTreeNode(container, node, folder) {
    Object.keys(node.__dirs).sort((a, b) => a.localeCompare(b)).forEach((dName) => {
      const wrap = document.createElement("div");
      wrap.className = "tree-dir";
      const head = document.createElement("div");
      head.className = "tree-dir-head";
      head.textContent = `▾ ${dName}/`;
      const children = document.createElement("div");
      children.className = "tree-children";
      head.onclick = () => {
        const collapsed = children.classList.toggle("collapsed");
        head.textContent = `${collapsed ? "▸" : "▾"} ${dName}/`;
      };
      renderTreeNode(children, node.__dirs[dName], folder);
      wrap.appendChild(head);
      wrap.appendChild(children);
      container.appendChild(wrap);
    });

    node.__files.sort((a, b) => a.name.localeCompare(b.name)).forEach((item) => {
      const div = document.createElement("div");
      div.className = "file-item" + (item.path === state.entry ? " active" : "");
      div.dataset.path = item.path;
      div.textContent = item.name;
      div.title = item.path;
      div.onclick = () => {
        if (item.path.toLowerCase().endsWith(".html")) {
          state.entry = item.path;
          document.querySelectorAll(".file-item").forEach((n) => n.classList.remove("active"));
          div.classList.add("active");
          reloadCanvas();
        } else {
          addRefFile(item.path);
          openCodePreview(item.path);
        }
      };
      container.appendChild(div);
    });
  }

  function renderFileTree(folder, files) {
    el.fileTree.innerHTML = "";
    if (!files.length) {
      el.fileTree.textContent = "Folder kosong.";
      return;
    }
    const tree = buildTreeObject(files);
    renderTreeNode(el.fileTree, tree, folder);
  }

  async function sendChat() {
    const rawPrompt = el.chatInput.value.trim();
    if (!rawPrompt) return;
    const refs = state.refFiles || [];
    const prompt = refs.length
      ? `Rujukan fail aktif: ${refs.join(", ")}

${rawPrompt}`
      : rawPrompt;

    el.sendChatBtn.disabled = true;
    setStatus(`Menghantar ke ${el.modelSelect.value} (${state.mode.toUpperCase()})…`);

    renderMessage({ role: "user", mode: state.mode, model_code: el.modelSelect.value, content: prompt });
    el.chatInput.value = "";
    el.chatMessages.scrollTop = el.chatMessages.scrollHeight;

    const payload = {
      project: state.project || "global",
      mode: state.mode,
      model_code: el.modelSelect.value,
      prompt,
      thinking: el.thinkingToggle.checked,
      max_tokens: Number((document.getElementById("maxTokensInput") || {}).value || 2000),
      max_steps: Number((document.getElementById("maxStepsInput") || {}).value || 6),
      image_path: state.attachedSnapshot ? state.attachedSnapshot.file_path : null,
    };

    try {
      const res = await api("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      renderMessage({
        role: "assistant",
        mode: state.mode,
        model_code: el.modelSelect.value,
        content: res.ok ? res.text : `RALAT: ${res.error}`,
      });
      const stepInfo = res.steps_used ? ` | langkah: ${res.steps_used}` : "";
      const changed = Array.isArray(res.changed_files) ? res.changed_files : [];
      if (changed.length && state.project) {
        const filesData = await api(`/api/files?project=${encodeURIComponent(state.project)}`);
        renderFileTree(state.project, filesData.files || []);
        reloadCanvas();
        setStatus(`Siap (${res.elapsed_ms} ms${stepInfo}) | dikemaskini: ${changed.join(", ")}`);
      } else {
        setStatus(res.ok ? `Siap (${res.elapsed_ms} ms${stepInfo})` : `Ralat: ${res.error}`);
      }
    } catch (err) {
      setStatus(`Ralat rangkaian: ${err.message}`);
    } finally {
      el.sendChatBtn.disabled = false;
      el.chatMessages.scrollTop = el.chatMessages.scrollHeight;
    }
  }

  // Event bindings
  el.projectSelect.onchange = () => openProject(el.projectSelect.value);
  el.refreshProjectsBtn.onclick = loadProjects;
  el.viewportSelect.onchange = () => { el.previewFrame.style.width = el.viewportSelect.value; };
  el.reloadCanvasBtn.onclick = reloadCanvas;
  el.snapshotBtn.onclick = captureScreenSnapshot;
  el.openUploadBtn.onclick = () => el.fileImgInput.click();
  el.fileImgInput.onchange = (e) => { if (e.target.files[0]) loadImageFromBlob(e.target.files[0]); };
  el.pasteSnapBtn.onclick = async () => {
    try {
      const items = await navigator.clipboard.read();
      for (const item of items) {
        const type = item.types.find((t) => t.startsWith("image/"));
        if (type) return loadImageFromBlob(await item.getType(type));
      }
      setStatus("Tiada imej dalam clipboard.");
    } catch {
      setStatus("Tekan Ctrl+V terus pada halaman ini untuk tampal imej.");
    }
  };
  document.addEventListener("paste", (e) => {
    const items = e.clipboardData?.items || [];
    for (const it of items) {
      if (it.type.startsWith("image/")) {
        loadImageFromBlob(it.getAsFile());
        break;
      }
    }
  });

  el.modeGroup.querySelectorAll(".mode-btn").forEach((b) => {
    b.onclick = () => {
      state.mode = b.dataset.mode;
      el.modeGroup.querySelectorAll(".mode-btn").forEach((x) => x.classList.remove("active"));
      b.classList.add("active");
    };
  });
  document.querySelectorAll(".tool-btn").forEach((b) => {
    b.onclick = () => {
      state.tool = b.dataset.tool;
      document.querySelectorAll(".tool-btn").forEach((x) => x.classList.remove("active"));
      b.classList.add("active");
    };
  });
  el.undoDrawBtn.onclick = () => {
    if (state.undoStack.length > 1) {
      state.undoStack.pop();
      ctx.putImageData(state.undoStack[state.undoStack.length - 1], 0, 0);
    }
  };
  el.clearDrawBtn.onclick = () => {
    if (state.undoStack.length) {
      state.undoStack = [state.undoStack[0]];
      ctx.putImageData(state.undoStack[0], 0, 0);
      state.annotated = false;
    }
  };
  el.closeEditorBtn.onclick = () => el.editorModal.classList.add("hidden");
  el.saveSnapshotBtn.onclick = () => saveSnapshot(false);
  el.attachVlmBtn.onclick = () => saveSnapshot(true);
  el.sendChatBtn.onclick = sendChat;
  el.chatInput.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") sendChat();
  });
  el.clearChatBtn.onclick = async () => {
    if (!state.project) return;
    await api("/api/messages/clear", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ project: state.project }),
    });
    el.chatMessages.innerHTML = "";
  };

  const importFolderBtn = document.getElementById("importFolderBtn");
  if (importFolderBtn) {
    importFolderBtn.onclick = async () => {
      const folderPath = window.prompt(
        "Masukkan laluan penuh folder projek (contoh: /home/braderdin/playground-canvas/x_neocities):"
      );
      if (!folderPath || !folderPath.trim()) return;
      try {
        const res = await api("/api/projects/add", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ path: folderPath.trim() }),
        });
        if (!res.ok) {
          setStatus(`Gagal daftar folder: ${res.error || "ralat tidak diketahui"}`);
          return;
        }
        state.project = res.project;
        await loadProjects();
        setStatus(`Folder berjaya didaftar: ${res.project} (${res.path})`);
      } catch (err) {
        setStatus(`Ralat daftar folder: ${err.message}`);
      }
    };
  }

  const closeCodeModalBtn = document.getElementById("closeCodeModalBtn");
  if (closeCodeModalBtn) {
    closeCodeModalBtn.onclick = () => document.getElementById("codeModal").classList.add("hidden");
  }
  el.previewFrame.addEventListener("load", () => {
    try {
      const p = el.previewFrame.contentWindow.location.pathname;
      const prefix = `/preview/${state.project}/`;
      if (p.startsWith(prefix)) {
        const activeRel = decodeURIComponent(p.slice(prefix.length)) || "index.html";
        if (activeRel !== state.entry) {
          state.entry = activeRel;
          document.querySelectorAll(".file-item").forEach((n) => {
            n.classList.toggle("active", n.dataset.path === activeRel);
          });
          setStatus(`Canvas aktif: ${state.project}/${activeRel}`);
        }
      }
    } catch {}
  });

  loadProjects();
})();
