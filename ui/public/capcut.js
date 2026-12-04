(function () {
  "use strict";
  const projectKey = "stickman-director-capcut-project-v1";
  const trackDefs = [
    { id: "video", label: "V1 · Video", accepts: ["video"] },
    { id: "overlay", label: "V2 · Ảnh / Lớp phủ", accepts: ["image", "video"] },
    { id: "voice", label: "A1 · Lời thoại", accepts: ["audio"] },
    { id: "music", label: "A2 · Nhạc nền", accepts: ["audio"] },
    { id: "sfx", label: "A3 · Hiệu ứng âm", accepts: ["audio"] },
    { id: "text", label: "T1 · Chữ / Phụ đề", accepts: ["text"] },
  ];
  const sceneSelect = document.getElementById("capcut-scene-select");
  if (!sceneSelect) return;
  const mediaBin = document.getElementById("capcut-media-bin");
  const timelineEl = document.getElementById("capcut-timeline");
  const timelineScroll = document.getElementById("capcut-timeline-scroll");
  const projectName = document.getElementById("capcut-project-name");
  const voiceSelect = document.getElementById("capcut-voice-select");
  const voiceAudio = document.getElementById("capcut-voice-audio");
  const previewVideo = document.getElementById("capcut-preview-video");
  const previewOverlayVideo = document.getElementById("capcut-preview-overlay-video");
  const previewImage = document.getElementById("capcut-preview-image");
  const previewEmpty = document.getElementById("capcut-preview-empty");
  const previewText = document.getElementById("capcut-preview-text");
  let project = readProject();
  let currentSceneId = project.scenes[0]?.id || "";
  let selectedClipId = null;
  let selectedAssetId = null;
  let currentTime = 0;
  let zoom = 36;
  let isPlaying = false;
  let tickTimer = null;
  let lastVisualKey = "";
  let lastOverlayKey = "";
  let audioPlayback = new Map();
  let saveTimer = null;

  function makeId(prefix) { return `${prefix}_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 7)}`; }
  function readProject() {
    try {
      const value = JSON.parse(localStorage.getItem(projectKey));
      if (value?.id && Array.isArray(value.scenes)) {
        value.scenes.forEach((s) => { s.assets ||= { video: [], image: [], audio: [] }; ["video", "image", "audio"].forEach((k) => { s.assets[k] ||= []; s.assets[k].forEach((a) => { a.id ||= makeId("asset"); }); }); });
        value.library ||= [];
        value.library.forEach((asset) => { asset.id ||= makeId("asset"); });
        value.voiceSet ||= "vi_dramatic_hackker";
        value.timeline ||= { length: 30, clips: [] }; value.timeline.clips ||= [];
        return value;
      }
    } catch (_) {}
    return { id: makeId("capcut"), name: "Minecraft Short", voiceSet: "vi_dramatic_hackker", scenes: [], library: [], timeline: { length: 30, clips: [] } };
  }
  function escapeHtml(value) { return String(value ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]); }
  function getScene() { return project.scenes.find((s) => s.id === currentSceneId) || project.scenes[0] || null; }
  function getAsset(id) { const builtin = (project.library || []).find((asset) => asset.id === id); if (builtin) return builtin; for (const scene of project.scenes) for (const kind of ["video", "image", "audio"]) { const asset = scene.assets[kind].find((a) => a.id === id); if (asset) return { ...asset, sceneId: scene.id, kind }; } return null; }
  function shouldHideFromMediaBin(asset) {
    return asset.group?.startsWith("Dialogue Stems · A1")
      || asset.group?.startsWith("3D Renders · 9:16")
      || asset.group?.startsWith("Minecraft SFX · A3")
      || asset.group?.startsWith("Background Music · A2")
      || asset.group?.startsWith("Voice Stems · A1")
      || asset.group?.startsWith("CTA Overlays · V2");
  }
  function duration() { const ends = project.timeline.clips.map((c) => Number(c.start || 0) + Number(c.duration || 0)); return ends.length ? Math.max(5, ...ends) : Math.max(30, Number(project.timeline.length) || 30); }
  function formatTime(value) { const t = Math.max(0, Number(value) || 0); return `${String(Math.floor(t / 60)).padStart(2, "0")}:${String(Math.floor(t % 60)).padStart(2, "0")}`; }
  function renderAll() { renderSceneSelect(); renderMedia(); renderTimeline(); renderPreview(); updateSummary(); updateInspector(); }
  function persist(shouldRender = true) {
    project.name = projectName.value.trim() || "Minecraft Short";
    project.timeline.length = duration();
    localStorage.setItem(projectKey, JSON.stringify(project));
    document.getElementById("capcut-save-status").textContent = "Lưu...";
    clearTimeout(saveTimer);
    saveTimer = setTimeout(saveManifest, 300);
    if (shouldRender) renderAll();
  }
  async function saveManifest() {
    try {
      const response = await fetch("/api/capcut-project", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(project) });
      if (!response.ok) throw new Error("save failed");
      document.getElementById("capcut-save-status").textContent = "Đã lưu";
    } catch (_) { document.getElementById("capcut-save-status").textContent = "Lưu cục bộ"; }
  }
  function renderSceneSelect() {
    sceneSelect.innerHTML = project.scenes.map((s, i) => `<option value="${escapeHtml(s.id)}">${String(i + 1).padStart(2, "0")} · ${escapeHtml(s.title)}</option>`).join("");
    if (!project.scenes.length) { const scene = makeScene(); scene.isDefaultEmpty = true; project.scenes.push(scene); currentSceneId = scene.id; localStorage.setItem(projectKey, JSON.stringify(project)); renderSceneSelect(); return; }
    if (!project.scenes.some((s) => s.id === currentSceneId)) currentSceneId = project.scenes[0].id;
    sceneSelect.value = currentSceneId;
    document.getElementById("capcut-scene-title").value = getScene()?.title || "";
    projectName.value = project.name || "Minecraft Short";
    if (voiceSelect) voiceSelect.value = project.voiceSet || "vi_dramatic_hackker";
  }
  function makeScene() { return { id: makeId("scene"), title: `Cảnh ${String(project.scenes.length + 1).padStart(2, "0")}`, start: "00:00", end: "00:05", notes: "", assets: { video: [], image: [], audio: [] } }; }
  function trackFor(kind, requested) { if (requested && trackDefs.find((t) => t.id === requested)?.accepts.includes(kind)) return requested; return kind === "video" ? "video" : kind === "image" ? "overlay" : "voice"; }
  async function addClip(asset, requestedTrack, atTime = currentTime) {
    if (!asset) return;
    if (!asset.duration) { asset.duration = await getUrlDuration(asset.url, asset.kind); const saved = project.library.find((item) => item.id === asset.id); if (saved) saved.duration = asset.duration; }
    const clipDuration = asset.duration || (asset.kind === "image" ? 5 : 10);
    const clip = { id: makeId("clip"), assetId: asset.id, assetName: asset.name, assetUrl: asset.url, assetPath: asset.path, kind: asset.kind, track: trackFor(asset.kind, requestedTrack || asset.defaultTrack), sceneId: asset.sceneId || null, start: Math.max(0, atTime), duration: clipDuration, trimStart: 0 };
    project.timeline.clips.push(clip); selectedClipId = clip.id; selectedAssetId = asset.id; persist();
  }
  function addTextClip(text) {
    if (!text.trim()) return;
    const clip = { id: makeId("clip"), assetId: makeId("caption"), assetName: text.trim().slice(0, 40), text: text.trim(), kind: "text", track: "text", start: currentTime, duration: 3, trimStart: 0 };
    project.timeline.clips.push(clip); selectedClipId = clip.id; persist();
  }
  function renderMedia() {
    const scene = getScene(); mediaBin.innerHTML = "";
    if (!scene) return;
    const entries = [...(project.library || []).filter((asset) => !shouldHideFromMediaBin(asset)).map((asset) => ({ ...asset, isLibrary: true })), ...["video", "image", "audio"].flatMap((kind) => scene.assets[kind].map((asset) => ({ ...asset, kind, group: `Tệp tải lên · ${scene.title}`, defaultTrack: asset.defaultTrack || (kind === "video" ? "video" : kind === "image" ? "overlay" : "voice") })))];
    if (!entries.length) { mediaBin.innerHTML = `<div class="capcut-bin-empty">Chưa có tài nguyên.<br>Hãy nhập tệp phía trên hoặc đợi thư viện tải xong.</div>`; }
    let lastGroup = "";
    entries.forEach((asset) => {
      const kind = asset.kind;
      if (asset.group !== lastGroup) { const heading = document.createElement("div"); heading.className = "capcut-media-group"; heading.textContent = asset.group || kindLabel(kind); mediaBin.appendChild(heading); lastGroup = asset.group; }
      const item = document.createElement("div"); item.className = `capcut-media-item${asset.id === selectedAssetId ? " selected" : ""}`; item.draggable = true; item.dataset.assetId = asset.id;
      const thumb = kind === "image" ? `<img src="${escapeHtml(asset.url)}" alt="">` : `<span>${kind === "video" ? "▶" : "♫"}</span>`;
      const trackOptions = trackDefs.filter((t) => t.accepts.includes(kind)).map((t) => `<option value="${t.id}">${t.label}</option>`).join("");
      item.innerHTML = `<div class="capcut-media-thumb">${thumb}</div><div class="capcut-media-meta"><strong title="${escapeHtml(asset.name)}">${escapeHtml(asset.name)}</strong><small>${kindLabel(kind)} · ${formatSize(asset.size)}${asset.duration ? ` · ${Number(asset.duration).toFixed(1)}s` : ""}${asset.description ? ` · ${escapeHtml(asset.description)}` : ""}</small><div class="capcut-media-actions"><select aria-label="Rãnh">${trackOptions}</select><button type="button" data-action="add">＋ Dòng thời gian</button></div></div>`;
      item.querySelector("select").value = asset.defaultTrack || trackFor(kind);
      item.addEventListener("click", (event) => { if (event.target.closest("button,select")) return; selectedAssetId = asset.id; selectedClipId = null; renderMedia(); renderPreview(); updateInspector(); });
      item.addEventListener("dragstart", (event) => { event.dataTransfer.setData("application/x-director-asset", asset.id); event.dataTransfer.effectAllowed = "copy"; });
      item.querySelector("[data-action=add]").addEventListener("click", () => addClip({ ...asset, kind }, item.querySelector("select").value));
      mediaBin.appendChild(item);
    });
  }
  function kindLabel(kind) { return kind === "video" ? "Video" : kind === "image" ? "Ảnh" : "Âm thanh"; }
  function formatSize(bytes) { return bytes < 1048576 ? `${Math.max(1, Math.round(bytes / 1024))} KB` : `${(bytes / 1048576).toFixed(1)} MB`; }
  function renderTimeline() {
    const length = duration(); const width = Math.ceil(length * zoom); const ticks = [];
    for (let sec = 0; sec <= length; sec += 5) ticks.push(`<span class="capcut-ruler-tick" style="left:${sec * zoom}px" data-time="${sec}">${formatTime(sec)}</span>`);
    let html = `<div class="capcut-ruler-row"><div class="capcut-track-label">Thời gian</div><div class="capcut-ruler-lane" style="width:${width}px">${ticks.join("")}</div></div>`;
    for (const track of trackDefs) {
      const clips = project.timeline.clips.filter((c) => c.track === track.id);
      html += `<div class="capcut-track-row"><div class="capcut-track-label"><strong>${track.label}</strong><small>${clips.length} clip</small></div><div class="capcut-track-lane" data-track="${track.id}" style="width:${width}px">${clips.map((clip) => `<button type="button" draggable="true" class="capcut-timeline-clip type-${clip.kind}${clip.id === selectedClipId ? " selected" : ""}" data-clip-id="${clip.id}" style="left:${clip.start * zoom}px;width:${Math.max(36, clip.duration * zoom)}px" title="${escapeHtml(clip.assetName)} · ${formatTime(clip.start)}">${clip.kind === "audio" ? "♫ " : clip.kind === "image" ? "▧ " : "▶ "}${escapeHtml(clip.assetName)}<i>${clip.duration.toFixed(1)}s</i></button>`).join("")}</div></div>`;
    }
    html += `<div class="capcut-playhead" style="left:${132 + currentTime * zoom}px"><span></span></div>`;
    timelineEl.innerHTML = html; timelineEl.style.width = `${132 + width}px`;
    timelineEl.querySelectorAll(".capcut-track-lane").forEach((lane) => {
      lane.addEventListener("dragover", (e) => { e.preventDefault(); lane.classList.add("drag-over"); });
      lane.addEventListener("dragleave", () => lane.classList.remove("drag-over"));
      lane.addEventListener("drop", (e) => { e.preventDefault(); lane.classList.remove("drag-over"); const x = Math.max(0, (e.clientX - lane.getBoundingClientRect().left) / zoom); const assetId = e.dataTransfer.getData("application/x-director-asset"); const clipId = e.dataTransfer.getData("application/x-director-clip"); if (assetId) addClip(getAsset(assetId), lane.dataset.track, x); else if (clipId) moveClip(clipId, lane.dataset.track, x); });
    });
    timelineEl.querySelectorAll(".capcut-timeline-clip").forEach((button) => {
      button.addEventListener("click", (e) => { e.stopPropagation(); selectedClipId = button.dataset.clipId; selectedAssetId = null; renderTimeline(); updateInspector(); renderPreview(); });
      button.addEventListener("dragstart", (e) => { e.dataTransfer.setData("application/x-director-clip", button.dataset.clipId); e.dataTransfer.effectAllowed = "move"; });
    });
    timelineEl.querySelectorAll(".capcut-ruler-lane").forEach((ruler) => ruler.addEventListener("click", (e) => seek(Math.max(0, (e.clientX - ruler.getBoundingClientRect().left) / zoom))));
  }
  function moveClip(id, track, start) { const clip = project.timeline.clips.find((c) => c.id === id); if (!clip) return; const def = trackDefs.find((t) => t.id === track); if (!def?.accepts.includes(clip.kind)) return; clip.track = track; clip.start = Math.max(0, start); selectedClipId = id; persist(); }
  function updateInspector() {
    const clip = project.timeline.clips.find((c) => c.id === selectedClipId);
    document.getElementById("capcut-selection-label").textContent = clip ? `${clip.assetName} · ${clip.duration.toFixed(1)} giây` : "Chưa chọn clip";
    ["capcut-split", "capcut-trim-in", "capcut-trim-out", "capcut-delete-clip"].forEach((id) => { document.getElementById(id).disabled = !clip; });
  }
  function activeClip(trackIds, time = currentTime) { return project.timeline.clips.find((c) => trackIds.includes(c.track) && time >= c.start && time < c.start + c.duration); }
  function renderPreview() {
    const main = activeClip(["video"]); const overlay = activeClip(["overlay"]); const caption = activeClip(["text"]);
    const overlayAsset = overlay ? getAsset(overlay.assetId) : null;
    const source = main || (overlayAsset?.kind === "image" ? overlay : null) || (!project.timeline.clips.length && selectedAssetId ? { ...getAsset(selectedAssetId), start: 0, duration: 999, trimStart: 0 } : null);
    previewVideo.style.display = "none"; previewImage.style.display = "none"; previewOverlayVideo.style.display = "none"; previewEmpty.style.display = "grid";
    if (overlayAsset?.kind === "image" && overlayAsset.url) { previewImage.src = overlayAsset.url; previewImage.style.display = "block"; previewEmpty.style.display = "none"; lastVisualKey = `img:${overlayAsset.id}`; }
    if (overlayAsset?.kind === "video" && overlayAsset.url) {
      const key = `overlay:${overlayAsset.id}`; if (lastOverlayKey !== key) { previewOverlayVideo.src = overlayAsset.url; lastOverlayKey = key; }
      previewOverlayVideo.style.display = "block"; previewEmpty.style.display = "none";
      const overlayTime = Math.max(0, currentTime - overlay.start + (overlay.trimStart || 0));
      if (previewOverlayVideo.readyState > 0 && Math.abs(previewOverlayVideo.currentTime - overlayTime) > 0.4) previewOverlayVideo.currentTime = overlayTime;
      if (isPlaying) { if (previewOverlayVideo.paused) previewOverlayVideo.play().catch(() => {}); } else previewOverlayVideo.pause();
    } else { previewOverlayVideo.pause(); if (!overlay && lastOverlayKey) lastOverlayKey = ""; }
    if (source?.kind === "video" && source.url) {
      previewImage.style.display = overlayAsset?.kind === "image" ? "block" : "none";
      previewVideo.style.display = "block"; previewEmpty.style.display = "none";
      const key = `video:${source.id || source.assetId}`; if (lastVisualKey !== key) { previewVideo.src = source.url; lastVisualKey = key; }
      const targetTime = Math.max(0, (currentTime - (source.start || 0)) + (source.trimStart || 0));
      if (previewVideo.readyState > 0 && Math.abs(previewVideo.currentTime - targetTime) > 0.4) previewVideo.currentTime = targetTime;
      if (isPlaying) { if (previewVideo.paused) previewVideo.play().catch(() => {}); }
      else previewVideo.pause();
    } else if (source?.kind === "image" && source.url && overlayAsset?.kind !== "image") {
      previewVideo.pause();
      previewImage.src = source.url; previewImage.style.display = "block"; previewEmpty.style.display = "none"; lastVisualKey = `img:${source.id || source.assetId}`;
    } else { previewVideo.pause(); if (!source && lastVisualKey) lastVisualKey = ""; }
    previewText.textContent = caption?.text || "";
    previewText.style.display = caption ? "block" : "none";
    if (caption) previewEmpty.style.display = "none";
    document.getElementById("capcut-preview-label").textContent = source ? source.assetName || source.name : overlayAsset?.name || "Kéo tài nguyên vào dòng thời gian để xem trước";
    updateTimeDisplay(); syncAudio();
  }
  function updateTimeDisplay() { document.getElementById("capcut-preview-time").textContent = `${formatTime(currentTime)} / ${formatTime(duration())}`; const playhead = timelineEl.querySelector(".capcut-playhead"); if (playhead) playhead.style.left = `${132 + currentTime * zoom}px`; }
  function seek(time) { currentTime = Math.max(0, Math.min(duration(), time)); renderPreview(); updateTimeDisplay(); syncAudio(true); }
  function syncAudio(force = false) {
    const tracks = ["voice", "music", "sfx"];
    for (const track of tracks) {
      const clip = activeClip([track]); let element = audioPlayback.get(track);
      if (!clip) { if (element) { element.pause(); audioPlayback.delete(track); } continue; }
      if (!element || element.dataset.clipId !== clip.id) { if (element) element.pause(); element = new Audio(clip.assetUrl); element.dataset.clipId = clip.id; audioPlayback.set(track, element); }
      const target = Math.max(0, (currentTime - clip.start) + (clip.trimStart || 0));
      if (element.readyState > 0 && (force || Math.abs(element.currentTime - target) > 0.4)) element.currentTime = target;
      if (isPlaying) { if (element.paused) element.play().catch(() => {}); } else element.pause();
    }
  }
  function updateSummary() { const assets = (project.library || []).filter((asset) => !shouldHideFromMediaBin(asset)).length + project.scenes.reduce((n, s) => n + ["video", "image", "audio"].reduce((m, k) => m + s.assets[k].length, 0), 0); document.getElementById("capcut-summary").textContent = `${project.scenes.length} cảnh · ${assets} tài nguyên · ${project.timeline.clips.length} đoạn`; }
  function startPlayback() { if (isPlaying) return; if (currentTime >= duration()) seek(0); isPlaying = true; document.getElementById("capcut-play").textContent = "Ⅱ Tạm dừng"; renderPreview(); tickTimer = setInterval(() => { currentTime += 0.1; if (currentTime >= duration()) { currentTime = duration(); stopPlayback(); } renderPreview(); }, 100); }
  function stopPlayback() { isPlaying = false; clearInterval(tickTimer); tickTimer = null; previewVideo.pause(); audioPlayback.forEach((audio) => audio.pause()); document.getElementById("capcut-play").textContent = "▶ Phát"; updateTimeDisplay(); }
  async function getDuration(file, kind) {
    if (kind === "image") return 5;
    return new Promise((resolve) => { const el = document.createElement(kind === "video" ? "video" : "audio"); const tempUrl = URL.createObjectURL(file); el.preload = "metadata"; el.onloadedmetadata = () => { const value = Number.isFinite(el.duration) ? el.duration : 10; URL.revokeObjectURL(tempUrl); resolve(value); }; el.onerror = () => { URL.revokeObjectURL(tempUrl); resolve(10); }; el.src = tempUrl; });
  }
  function getUrlDuration(url, kind) {
    if (kind === "image") return Promise.resolve(5);
    return new Promise((resolve) => {
      const media = document.createElement(kind === "video" ? "video" : "audio");
      let settled = false;
      const finish = (value) => { if (settled) return; settled = true; clearTimeout(timeout); resolve(Number.isFinite(value) && value > 0 ? value : 10); };
      const timeout = setTimeout(() => finish(10), 8000);
      media.preload = "metadata";
      media.onloadedmetadata = () => finish(media.duration);
      media.onerror = () => finish(10);
      media.src = url;
    });
  }
  async function loadBuiltinLibrary() {
    try {
      const response = await fetch("/api/capcut-library");
      if (!response.ok) throw new Error("Không đọc được thư viện tài nguyên");
      const data = await response.json();
      const incoming = Array.isArray(data.items) ? data.items : [];
      const incomingScenes = new Map(incoming.filter((item) => item.sceneId).map((item) => [item.sceneId, item]));
      let projectStructureChanged = false;
      project.scenes = project.scenes.filter((scene) => {
        const hasAssets = ["video", "image", "audio"].some((kind) => scene.assets[kind]?.length);
        const hasClips = project.timeline.clips.some((clip) => clip.sceneId === scene.id);
        const genericTitle = /^Cảnh\s+\d+$/i.test(scene.title || "");
        if (!hasAssets && !hasClips && (scene.isDefaultEmpty || (genericTitle && !incomingScenes.has(scene.id)))) {
          projectStructureChanged = true;
          return false;
        }
        const libraryScene = incomingScenes.get(scene.id);
        if (libraryScene?.sceneTitle && genericTitle) {
          scene.title = libraryScene.sceneTitle;
          projectStructureChanged = true;
        }
        return true;
      });
      const newAssets = [];
      for (const raw of incoming) {
        let asset = project.library.find((entry) => entry.path === raw.path);
        if (!asset) { asset = { ...raw }; project.library.push(asset); newAssets.push(asset); }
        else { asset.url = raw.url; asset.name = raw.name; asset.group = raw.group; asset.description = raw.description || asset.description; asset.sceneId = raw.sceneId || asset.sceneId; asset.sceneTitle = raw.sceneTitle || asset.sceneTitle; asset.defaultTrack = raw.defaultTrack || asset.defaultTrack; asset.autoPlace ||= raw.autoPlace; asset.start ??= raw.start; asset.duration ||= raw.duration; asset.size ||= raw.size; }
        if (asset.sceneId && !project.scenes.some((scene) => scene.id === asset.sceneId)) {
          project.scenes.push({ id: asset.sceneId, title: asset.sceneTitle || "Cảnh 3D", autoLibraryScene: true, assets: { video: [], image: [], audio: [] } });
          projectStructureChanged = true;
        }
      }
      const newVideoAssets = incoming.map((item) => project.library.find((entry) => entry.path === item.path)).filter((asset) => asset?.kind === "video" && asset.autoPlace && !asset.seededClip);
      const videoOffset = project.timeline.clips.filter((clip) => clip.track === "video").reduce((end, clip) => Math.max(end, clip.start + clip.duration), 0);
      for (const asset of newVideoAssets) {
        const exists = project.timeline.clips.some((clip) => clip.assetId === asset.id);
        if (!exists) {
          const clipStart = (asset.start !== undefined && asset.start !== null && !isNaN(Number(asset.start)))
            ? Number(asset.start)
            : videoOffset + (Number(asset.start) || 0);
          project.timeline.clips.push({
            id: makeId("clip"),
            assetId: asset.id,
            assetName: asset.name,
            assetUrl: asset.url,
            assetPath: asset.path,
            kind: "video",
            track: "video",
            sceneId: asset.sceneId,
            start: clipStart,
            duration: Number(asset.duration) || 9,
            trimStart: 0,
          });
        }
        asset.seededClip = true;
      }
      const unseededVoices = project.library.filter((asset) => asset.autoPlace && asset.defaultTrack === "voice" && !asset.seededClip && (asset.group?.startsWith("Dialogue Stems") || asset.category === "Lời thoại"));
      const voiceDurations = await Promise.all(unseededVoices.map((asset) => asset.duration ? Promise.resolve(asset.duration) : getUrlDuration(asset.url, "audio")));
      let voiceStart = project.timeline.clips.filter((clip) => clip.track === "voice").reduce((end, clip) => Math.max(end, clip.start + clip.duration), 0);
      unseededVoices.forEach((asset, index) => {
        asset.duration ||= voiceDurations[index];
        const clipStart = (asset.start !== undefined && asset.start !== null && !isNaN(Number(asset.start)))
          ? Number(asset.start)
          : voiceStart;
        if (!project.timeline.clips.some((clip) => clip.assetId === asset.id)) {
          project.timeline.clips.push({
            id: makeId("clip"),
            assetId: asset.id,
            assetName: asset.name,
            assetUrl: asset.url,
            assetPath: asset.path,
            kind: "audio",
            track: "voice",
            start: clipStart,
            duration: asset.duration,
            trimStart: 0,
          });
        }
        if (asset.start === undefined || asset.start === null) {
          voiceStart += asset.duration;
        }
        asset.seededClip = true;
      });
      const firstShot = project.scenes.find((scene) => scene.autoLibraryScene);
      if (firstShot && project.scenes.some((scene) => scene.autoLibraryScene)) currentSceneId = firstShot.id;
      if (projectStructureChanged || newAssets.length || newVideoAssets.length || unseededVoices.length) persist(); else { renderAll(); }
      document.getElementById("capcut-save-status").textContent = `${project.library.length} tài nguyên sẵn sàng`;
    } catch (error) {
      console.warn("Default CapCut library load failed", error);
      document.getElementById("capcut-save-status").textContent = "Thư viện chưa tải";
    }
  }
  async function upload(file, kind) {
    const scene = getScene(); if (!scene) return;
    const name = file.name.replace(/[^\w .()\-\u00C0-\u024F]/g, "_").slice(-160) || "media";
    const url = `/api/capcut-upload?project_id=${encodeURIComponent(project.id)}&scene_id=${encodeURIComponent(scene.id)}&kind=${kind}&filename=${encodeURIComponent(name)}`;
    const status = document.getElementById("capcut-save-status"); status.textContent = `Đang tải ${file.name}...`;
    try {
      const response = await fetch(url, { method: "POST", headers: { "Content-Type": file.type || "application/octet-stream" }, body: file });
      const result = await response.json(); if (!response.ok) throw new Error(result.error || "Upload lỗi");
      const asset = { id: makeId("asset"), name: file.name, size: file.size, url: result.url, path: result.path, duration: await getDuration(file, kind) };
      scene.assets[kind].push(asset); selectedAssetId = asset.id; persist();
    } catch (error) { status.textContent = "Lỗi upload"; alert(`Không tải được ${file.name}: ${error.message}`); }
  }
  function exportFile(name, value, type) { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([value], { type })); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000); }

  projectName.addEventListener("input", () => persist(false));
  sceneSelect.addEventListener("change", () => { currentSceneId = sceneSelect.value; selectedAssetId = null; renderMedia(); updateSummary(); });
  document.getElementById("capcut-scene-title").addEventListener("input", (e) => { const scene = getScene(); if (!scene) return; scene.title = e.target.value; const option = [...sceneSelect.options].find((o) => o.value === scene.id); if (option) option.textContent = `${String(project.scenes.indexOf(scene) + 1).padStart(2, "0")} · ${scene.title}`; persist(false); });
  document.getElementById("capcut-add-scene").addEventListener("click", () => { const scene = makeScene(); project.scenes.push(scene); currentSceneId = scene.id; persist(); });
  document.getElementById("capcut-remove-scene").addEventListener("click", async () => { const scene = getScene(); if (!scene || project.scenes.length <= 1) { alert("Phải giữ lại ít nhất một cảnh trong dự án."); return; } if (!confirm(`Xóa cảnh “${scene.title}”, tài nguyên và đoạn dòng thời gian liên quan?`)) return; const assetIds = new Set(["video", "image", "audio"].flatMap((k) => scene.assets[k].map((a) => a.id))); project.timeline.clips = project.timeline.clips.filter((c) => !assetIds.has(c.assetId) && c.sceneId !== scene.id); await fetch(`/api/capcut-scene?project_id=${encodeURIComponent(project.id)}&scene_id=${encodeURIComponent(scene.id)}`, { method: "DELETE" }); project.scenes = project.scenes.filter((s) => s.id !== scene.id); currentSceneId = project.scenes[0].id; selectedClipId = null; persist(); updateInspector(); });
  document.getElementById("capcut-add-text").addEventListener("click", () => { const text = prompt("Nhập chữ hoặc câu phụ đề:"); if (text) addTextClip(text); });
  document.querySelectorAll("[data-upload-kind]").forEach((input) => input.addEventListener("change", async () => { const kind = input.dataset.uploadKind; const files = [...input.files]; input.value = ""; for (const file of files) await upload(file, kind); }));
  document.getElementById("capcut-play").addEventListener("click", () => isPlaying ? stopPlayback() : startPlayback());
  document.getElementById("capcut-stop").addEventListener("click", () => { stopPlayback(); seek(0); });
  document.getElementById("capcut-zoom").addEventListener("input", (e) => { zoom = Number(e.target.value); renderTimeline(); });
  document.getElementById("capcut-split").addEventListener("click", () => { const clip = project.timeline.clips.find((c) => c.id === selectedClipId); if (!clip || currentTime <= clip.start + 0.1 || currentTime >= clip.start + clip.duration - 0.1) return; const offset = currentTime - clip.start; const second = { ...clip, id: makeId("clip"), start: currentTime, trimStart: (clip.trimStart || 0) + offset, duration: clip.duration - offset }; clip.duration = offset; project.timeline.clips.push(second); selectedClipId = second.id; persist(); });
  document.getElementById("capcut-trim-in").addEventListener("click", () => { const c = project.timeline.clips.find((x) => x.id === selectedClipId); if (!c || c.duration <= 0.5) return; c.start += 0.5; c.duration -= 0.5; c.trimStart = (c.trimStart || 0) + 0.5; persist(); });
  document.getElementById("capcut-trim-out").addEventListener("click", () => { const c = project.timeline.clips.find((x) => x.id === selectedClipId); if (!c || c.duration <= 0.5) return; c.duration -= 0.5; persist(); });
  document.getElementById("capcut-delete-clip").addEventListener("click", () => { project.timeline.clips = project.timeline.clips.filter((x) => x.id !== selectedClipId); selectedClipId = null; persist(); updateInspector(); });
  document.getElementById("capcut-export-json").addEventListener("click", () => exportFile("capcut-project.json", JSON.stringify(project, null, 2), "application/json"));
  document.getElementById("capcut-export-csv").addEventListener("click", () => { const rows = [["Track", "Media", "Start (s)", "Duration (s)", "Source", "Scene / Group"], ...project.timeline.clips.map((c) => [c.track, c.assetName, c.start.toFixed(2), c.duration.toFixed(2), c.assetPath, project.scenes.find((s) => s.id === c.sceneId)?.title || project.library.find((a) => a.id === c.assetId)?.group || ""])]; const csv = rows.map((r) => r.map((v) => `"${String(v || "").replace(/"/g, '""')}"`).join(",")).join("\r\n"); exportFile("capcut-shot-list.csv", "\ufeff" + csv, "text/csv;charset=utf-8"); });
  voiceSelect.addEventListener("change", () => { project.voiceSet = voiceSelect.value; persist(false); });
  document.getElementById("capcut-voice-preview").addEventListener("click", async (event) => {
    const button = event.currentTarget; button.disabled = true; button.textContent = "Đang tải…";
    try {
      const response = await fetch(`/api/voice-preview?voice_set=${encodeURIComponent(voiceSelect.value)}`);
      const data = await response.json(); if (!response.ok || !data.success || !data.preview_url) throw new Error(data.error || "Không lấy được file nghe thử");
      voiceAudio.src = `${data.preview_url}?v=${Date.now()}`; await voiceAudio.play(); button.textContent = "Ⅱ Đang phát";
      voiceAudio.onended = () => { button.textContent = "▶ Nghe thử"; button.disabled = false; };
    } catch (error) { button.textContent = "▶ Nghe thử"; button.disabled = false; alert(`Không phát được giọng mẫu: ${error.message}`); }
  });
  document.getElementById("capcut-export-3d").addEventListener("click", async (event) => {
    const button = event.currentTarget; const panel = document.getElementById("capcut-export-progress"); const message = document.getElementById("capcut-export-message"); const progress = panel.querySelector("progress"); const link = document.getElementById("capcut-export-link");
    button.disabled = true; panel.hidden = false; link.hidden = true; progress.removeAttribute("value"); message.textContent = "Đang gửi lệnh dựng video master…";

    const hasAiShots = project.library.some((a) =>
      (a.group && a.group.includes("AI")) ||
      (a.path && a.path.includes("ai_shots")) ||
      (a.category && a.category === "Cảnh AI")
    );
    const exportPayload = {
      voice_set: voiceSelect.value,
      cta_lang: voiceSelect.value.startsWith("vi_") ? "vi" : "en",
    };
    if (hasAiShots) {
      exportPayload.shots_dir = "output/ai_shots";
      exportPayload.render_3d = false;
    }

    try {
      const response = await fetch("/api/generate-video", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(exportPayload),
      });
      const job = await response.json(); if (!response.ok || !job.job_id) throw new Error(job.error || "Không tạo được tác vụ kết xuất");
      message.textContent = job.message || "Đang kết xuất…";
      while (true) {
        await new Promise((resolve) => setTimeout(resolve, 1200));
        const pollResponse = await fetch(`/api/generate-video?job_id=${encodeURIComponent(job.job_id)}`);
        const state = await pollResponse.json(); if (!pollResponse.ok) throw new Error(state.error || "Mất kết nối tác vụ kết xuất");
        message.textContent = state.message || (state.status === "running" ? "Đang kết xuất video…" : "Đang chờ kết xuất…");
        if (Number.isFinite(state.progress)) progress.value = state.progress;
        if (state.status === "completed") { progress.value = 100; link.href = state.output_url; link.hidden = false; message.textContent = `Hoàn tất · ${state.output_path}`; break; }
        if (state.status === "failed") throw new Error(state.error || state.message || "Kết xuất thất bại");
      }
    } catch (error) { progress.value = 0; message.textContent = `Xuất lỗi: ${error.message}`; }
    finally { button.disabled = false; }
  });

  const capcutQuickGenBtn = document.getElementById("capcut-btn-generate-shots");
  if (capcutQuickGenBtn) {
    capcutQuickGenBtn.addEventListener("click", () => {
      const studioGenBtn = document.getElementById("btn-generate-ai-shots");
      if (studioGenBtn) studioGenBtn.click();
    });
  }

  // Expose library reloader globally for other workspaces
  window.reloadCapcutLibrary = loadBuiltinLibrary;
  window.addEventListener("reload-capcut-library", () => loadBuiltinLibrary());

  renderAll(); updateInspector();
  loadBuiltinLibrary();
})();
