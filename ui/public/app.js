/**
 * ui/public/app.js
 * ==============================================================================
 * Reactive Vanilla ES6 Client Application for Stickman Video Director (M4)
 * Zero external client-side runtime dependencies.
 *
 * Modules:
 * - Debounce Action Engine
 * - Workspace Tab Router (4 primary workspaces)
 * - Telemetry & Status Monitor
 * - Story Scripting & Video Generation Dispatcher
 * - Channel Intelligence (@hackkertop1vc Scraper Explorer)
 * - Interactive End-Screen CTA Studio & Glove Animation
 * - Edge-TTS Audio Calibration & Procedural SFX Synthesizer
 * ==============================================================================
 */

(function () {
  "use strict";

  // --- Utility: Debounce Wrapper ---
  function debounce(fn, delayMs = 120) {
    let timer = null;
    return function (...args) {
      if (timer) clearTimeout(timer);
      timer = setTimeout(() => {
        fn.apply(this, args);
        timer = null;
      }, delayMs);
    };
  }

  // --- Utility: Notification Banner ---
  const bannerEl = document.getElementById("notification-banner");
  const bannerTextEl = document.getElementById("notification-text");
  let bannerTimer = null;

  function showNotification(message, tone = "info", durationMs = 3500) {
    if (!bannerEl || !bannerTextEl) return;
    if (bannerTimer) clearTimeout(bannerTimer);

    bannerTextEl.textContent = message;
    bannerEl.className = `notification-banner visible ${tone}`;

    bannerTimer = setTimeout(() => {
      bannerEl.className = "notification-banner";
      bannerTimer = null;
    }, durationMs);
  }

  // --- Utility: Terminal Logger ---
  const consoleEl = document.getElementById("terminal-console");

  function logTerminal(message, type = "normal") {
    if (!consoleEl) return;
    const now = new Date();
    const timeStr = `[${String(now.getMinutes()).padStart(2, "0")}:${String(now.getSeconds()).padStart(2, "0")}.${String(Math.floor(now.getMilliseconds() / 10)).padStart(2, "0")}]`;

    const line = document.createElement("div");
    line.className = "terminal-line";

    const timeSpan = document.createElement("span");
    timeSpan.className = "terminal-time";
    timeSpan.textContent = timeStr;

    const msgSpan = document.createElement("span");
    msgSpan.className = `terminal-msg ${type}`;
    msgSpan.textContent = message;

    line.appendChild(timeSpan);
    line.appendChild(msgSpan);
    consoleEl.appendChild(line);
    consoleEl.scrollTop = consoleEl.scrollHeight;
  }

  // --- Tab 1: Tab Navigation System ---
  function setupTabs() {
    const tabButtons = document.querySelectorAll(".tab-btn");
    const tabPanels = document.querySelectorAll(".tab-panel");

    tabButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const targetId = btn.getAttribute("data-tab");
        if (!targetId) return;

        tabButtons.forEach((b) => b.classList.remove("active"));
        tabPanels.forEach((p) => p.classList.remove("active"));

        btn.classList.add("active");
        const panel = document.getElementById(targetId);
        if (panel) {
          panel.classList.add("active");
        }
      });
    });
  }

  // --- Tab 1: Video Studio Controls ---
  function setupVideoStudio() {
    const promptInput = document.getElementById("input-story-prompt");
    const charCount = document.getElementById("prompt-char-count");
    const presetChips = document.querySelectorAll(".preset-chip");
    const btnSuggestIdeas = document.getElementById("btn-suggest-ideas");
    const modalIdeas = document.getElementById("modal-ideas");
    const btnCloseModalIdeas = document.getElementById("btn-close-modal-ideas");
    const ideasContainer = document.getElementById("ideas-list-container");
    const btnDraft = document.getElementById("btn-draft-prompt");
    const btnAudition = document.getElementById("btn-audition-voice");
    const btnRender = document.getElementById("btn-render-video");
    const pacingSelect = document.getElementById("select-pacing");
    const voiceSetSelect = document.getElementById("select-voice-set");
    const voiceSelect = document.getElementById("select-voice");
    const envSelect = document.getElementById("select-environment");
    const weatherSelect = document.getElementById("select-weather");
    const durationSelect = document.getElementById("select-target-duration");
    const checkboxRender3D = document.getElementById("checkbox-render-3d");
    const modeBadge = document.getElementById("mode-badge");
    const audioPreviewPlayer = document.getElementById("audio-preview-player");
    const auditionCharacters = document.getElementById("audition-characters");
    const player = document.getElementById("player-preview");
    const btnPlay = document.getElementById("btn-player-play");
    const btnReload = document.getElementById("btn-player-reload");
    const btnCaptureThumbnail = document.getElementById("btn-capture-thumbnail");
    const selectProvider = document.getElementById("select-provider");
    const providerBadge = document.getElementById("provider-badge");
    const btnGenerateShots = document.getElementById("btn-generate-ai-shots");
    const capcutProviderIndicator = document.getElementById("capcut-provider-indicator");

    // Fetch and populate AI Video Providers
    let availableProviders = [];
    async function loadProviders() {
      try {
        const res = await fetch("/api/providers");
        if (!res.ok) return;
        const data = await res.json();
        if (data.status === "ok" && Array.isArray(data.providers)) {
          availableProviders = data.providers;
          if (selectProvider) {
            selectProvider.innerHTML = data.providers
              .map(
                (p) =>
                  `<option value="${p.id}" ${p.id === data.active_provider ? "selected" : ""}>${p.name} ${p.ready ? "✅" : "⚠️"}</option>`
              )
              .join("");
          }
          updateProviderBadge(selectProvider ? selectProvider.value : data.active_provider);
        }
      } catch (err) {
        console.warn("Failed to load providers:", err);
      }
    }

    function updateProviderBadge(providerId) {
      const p = availableProviders.find((item) => item.id === providerId) || { id: providerId, ready: true };
      if (providerBadge) {
        if (p.id === "mock") {
          providerBadge.textContent = "Sẵn sàng (Offline)";
          providerBadge.style.background = "rgba(63, 185, 80, 0.15)";
          providerBadge.style.color = "#3fb950";
          providerBadge.style.borderColor = "rgba(63, 185, 80, 0.3)";
        } else if (p.id === "kling") {
          if (p.ready) {
            providerBadge.textContent = "API Sẵn sàng (Cloud)";
            providerBadge.style.background = "rgba(63, 185, 80, 0.15)";
            providerBadge.style.color = "#3fb950";
            providerBadge.style.borderColor = "rgba(63, 185, 80, 0.3)";
          } else {
            providerBadge.textContent = "Thiếu KLING_ACCESS_KEY";
            providerBadge.style.background = "rgba(255, 171, 0, 0.15)";
            providerBadge.style.color = "#ffab00";
            providerBadge.style.borderColor = "rgba(255, 171, 0, 0.3)";
          }
        } else if (p.id === "blender_3d") {
          providerBadge.textContent = "GPU EEVEE Next";
          providerBadge.style.background = "rgba(0, 229, 255, 0.15)";
          providerBadge.style.color = "#00e5ff";
          providerBadge.style.borderColor = "rgba(0, 229, 255, 0.3)";
        }
      }
      if (capcutProviderIndicator) {
        const nameMap = { mock: "Mock (Offline)", kling: "Kling AI", blender_3d: "Blender 3D" };
        capcutProviderIndicator.textContent = `Provider: ${nameMap[p.id] || p.id}`;
      }
    }

    if (selectProvider) {
      selectProvider.addEventListener("change", () => {
        updateProviderBadge(selectProvider.value);
        logTerminal(`Đã chọn AI Video Provider: ${selectProvider.value}`, "accent");
      });
    }

    loadProviders();

    if (btnGenerateShots) {
      btnGenerateShots.addEventListener(
        "click",
        debounce(async () => {
          const provider = selectProvider ? selectProvider.value : "mock";
          const script = promptInput ? promptInput.value.trim() : "";
          const voiceSet = voiceSetSelect ? voiceSetSelect.value : "vi_dramatic_hackker";
          const envVal = envSelect ? envSelect.value : "Overworld Plains";

          const progressSection = document.getElementById("render-progress-section");
          const progressBar = document.getElementById("render-progress-bar");
          const progressStatusText = document.getElementById("render-status-text");
          const progressTimer = document.getElementById("render-progress-timer");

          btnGenerateShots.disabled = true;
          const originalHtml = btnGenerateShots.innerHTML;
          btnGenerateShots.innerHTML = `<span class="spinner-border"></span> Đang tạo shots…`;

          if (progressSection) {
            progressSection.style.display = "block";
            if (progressBar) progressBar.style.width = "5%";
            if (progressStatusText) {
              progressStatusText.textContent = `🚀 Đang gửi lệnh tạo Batch Shots AI [${provider}]…`;
              progressStatusText.style.color = "#a371f7";
            }
            if (progressTimer) progressTimer.textContent = "00:00";
          }

          const startTime = Date.now();
          const timerInterval = setInterval(() => {
            if (!progressTimer) return;
            const elapsedSec = Math.floor((Date.now() - startTime) / 1000);
            const m = String(Math.floor(elapsedSec / 60)).padStart(2, "0");
            const s = String(elapsedSec % 60).padStart(2, "0");
            progressTimer.textContent = `${m}:${s}`;
          }, 1000);

          logTerminal(`Khởi tạo Batch Shots AI [${provider}] voice=${voiceSet} env=${envVal}...`, "accent");

          try {
            const res = await fetch("/api/generate-shots", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({
                provider,
                script: script || undefined,
                voice_set: voiceSet,
                environment: envVal,
              }),
            });
            const data = await res.json();
            if (!res.ok || !data.job_id) {
              throw new Error(data.error || "Không thể khởi tạo tác vụ tạo shots");
            }

            logTerminal(`Tác vụ Shots đã xếp hàng: ${data.job_id}`, "normal");

            while (true) {
              await new Promise((r) => setTimeout(r, 1000));
              const pollRes = await fetch(`/api/generate-shots?job_id=${encodeURIComponent(data.job_id)}`);
              const state = await pollRes.json();
              if (!pollRes.ok) throw new Error(state.error || "Mất kết nối kiểm tra tác vụ");

              if (progressStatusText && state.message) {
                progressStatusText.textContent = state.message;
              }
              if (progressBar && Number.isFinite(state.progress)) {
                progressBar.style.width = `${Math.max(5, state.progress)}%`;
              }

              if (state.status === "completed") {
                clearInterval(timerInterval);
                if (progressBar) progressBar.style.width = "100%";
                if (progressStatusText) {
                  progressStatusText.textContent = "✨ Đã tạo xong toàn bộ Batch Shots AI & Đồng bộ Manifest!";
                  progressStatusText.style.color = "#3fb950";
                }
                logTerminal(`Hoàn thành tạo Batch Shots AI: ${state.manifest_path || "output/ai_shots/ai_shots_manifest.json"}`, "success");
                showNotification("Tạo Batch Shots AI thành công! Thư viện CapCut đã được cập nhật.", "success");

                if (typeof window.reloadCapcutLibrary === "function") {
                  window.reloadCapcutLibrary();
                }
                window.dispatchEvent(new CustomEvent("reload-capcut-library"));

                if (player) {
                  player.src = `/output/master_3d_minecraft_9_16.mp4?t=${Date.now()}`;
                }
                break;
              }

              if (state.status === "failed") {
                clearInterval(timerInterval);
                throw new Error(state.error || state.message || "Tạo batch shots thất bại");
              }
            }
          } catch (err) {
            clearInterval(timerInterval);
            logTerminal(`Lỗi tạo Batch Shots AI: ${err.message}`, "danger");
            showNotification(`Lỗi tạo shots: ${err.message}`, "danger");
            if (progressStatusText) {
              progressStatusText.textContent = `Lỗi: ${err.message}`;
              progressStatusText.style.color = "#ff4757";
            }
          } finally {
            btnGenerateShots.disabled = false;
            btnGenerateShots.innerHTML = originalHtml;
          }
        }, 200)
      );
    }

    if (checkboxRender3D && modeBadge) {
      checkboxRender3D.addEventListener("change", () => {
        if (checkboxRender3D.checked) {
          modeBadge.textContent = "🎬 Render 3D Mới (~2.5p)";
          modeBadge.style.color = "#00e5ff";
          modeBadge.style.background = "rgba(0, 229, 255, 0.15)";
          modeBadge.style.borderColor = "rgba(0, 229, 255, 0.3)";
          logTerminal("Đã chuyển sang chế độ: Render 3D Blender Mới (GPU EEVEE Next) theo bối cảnh kịch bản", "accent");
        } else {
          modeBadge.textContent = "⚡ Ghép Nhanh (~50s)";
          modeBadge.style.color = "#3fb950";
          modeBadge.style.background = "rgba(63, 185, 80, 0.15)";
          modeBadge.style.borderColor = "rgba(63, 185, 80, 0.3)";
          logTerminal("Đã chuyển sang chế độ: Ghép Nhanh (~50s) với bộ cảnh quay mẫu", "accent");
        }
      });
    }

    const characterMap = {
      vi_dramatic_hackker: "Steve (Chính: +10%) • Herobrine (Phản diện: -10Hz) • Alex (Đồng hành)",
      en_charismatic_trending: "Steve (Chính) • Herobrine (Giọng Trầm) • Alex • Nhân vật phụ",
      en_comedic_rivalry: "Steve (Chạy Tốc Độ) • Herobrine (Đối Thủ)",
    };

    if (voiceSetSelect) {
      voiceSetSelect.addEventListener("change", () => {
        const setVal = voiceSetSelect.value;
        if (auditionCharacters && characterMap[setVal]) {
          auditionCharacters.textContent = characterMap[setVal];
        }
        const tab4Select = document.getElementById("select-voice-set-tab4");
        if (tab4Select && tab4Select.value !== setVal) {
          tab4Select.value = setVal;
        }
      });
    }

    if (btnAudition) {
      btnAudition.addEventListener(
        "click",
        debounce(async () => {
          const setVal = voiceSetSelect ? voiceSetSelect.value : "vi_dramatic_hackker";
          logTerminal(`Đang nghe thử bộ giọng [${setVal}]...`, "accent");
          try {
            const res = await fetch("/api/voice-preview", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ voice_set: setVal }),
            });
            const data = await res.json();
            if (data.success && data.preview_url) {
              if (audioPreviewPlayer) {
                audioPreviewPlayer.src = data.preview_url;
                audioPreviewPlayer.play().catch(() => {});
              }
              logTerminal(`Đang phát bản nghe thử đa nhân vật: ${data.preview_url}`, "success");
              showNotification(`Đang phát thử giọng ${setVal}`, "success");
            } else {
              showNotification("Không thể tải bản nghe thử giọng", "danger");
            }
          } catch (err) {
            logTerminal(`Lỗi nghe thử giọng: ${err.message}`, "danger");
            showNotification(`Lỗi nghe thử giọng: ${err.message}`, "danger");
          }
        }, 150)
      );
    }

    if (promptInput && charCount) {
      promptInput.addEventListener("input", () => {
        charCount.textContent = `${promptInput.value.length} / 2000`;
      });
    }

    // Modal 10 Ý Tưởng Kịch Bản Shorts AI
    if (btnSuggestIdeas && modalIdeas) {
      btnSuggestIdeas.addEventListener("click", async () => {
        modalIdeas.style.display = "flex";
        if (ideasContainer && ideasContainer.children.length === 0) {
          ideasContainer.innerHTML = `<div style="text-align: center; padding: 25px; color: var(--text-muted); font-size: 13px;">Đang tải danh sách 10 ý tưởng Shorts triệu view...</div>`;
          try {
            const res = await fetch("/api/ideas-library");
            const data = await res.json();
            if (data.success && Array.isArray(data.ideas)) {
              ideasContainer.innerHTML = data.ideas.map((item, idx) => `
                <div class="idea-item-card" data-id="${item.id}">
                  <div class="idea-item-info">
                    <div class="idea-item-header">
                      <span style="font-weight: 700; color: #58a6ff;">#${idx + 1}</span>
                      <h4 class="idea-item-title">${escapeHtml(item.title)}</h4>
                      <span class="idea-item-badge">${escapeHtml(item.category)}</span>
                    </div>
                    <p class="idea-item-hook">${escapeHtml(item.hook)}</p>
                    <div class="idea-item-meta">
                      <span>🌍 ${escapeHtml(item.environment)}</span>
                      <span>🌤️ ${escapeHtml(item.weather)}</span>
                      <span>⏱️ ${escapeHtml(item.target_duration)}</span>
                    </div>
                  </div>
                  <button type="button" class="idea-item-btn" data-idea-idx="${idx}">⚡ Dùng Ngay</button>
                </div>
              `).join("");

              ideasContainer.querySelectorAll(".idea-item-btn").forEach((btn) => {
                btn.addEventListener("click", () => {
                  const idx = Number(btn.getAttribute("data-idea-idx"));
                  const selected = data.ideas[idx];
                  if (!selected) return;

                  if (promptInput) {
                    promptInput.value = selected.script;
                    if (charCount) charCount.textContent = `${selected.script.length} / 2000`;
                  }
                  if (envSelect && selected.environment) envSelect.value = selected.environment;
                  if (weatherSelect && selected.weather) weatherSelect.value = selected.weather;
                  if (durationSelect && selected.target_duration) durationSelect.value = selected.target_duration;

                  modalIdeas.style.display = "none";
                  promptInput.focus();
                  logTerminal(`Đã nạp ý tưởng AI: "${selected.title}" kèm cấu hình bối cảnh`, "accent");
                  showNotification(`Đã nạp kịch bản: ${selected.title}!`, "success", 3000);
                });
              });
            }
          } catch (err) {
            ideasContainer.innerHTML = `<div style="color: #ff4757; padding: 20px;">Lỗi tải ý tưởng: ${err.message}</div>`;
          }
        }
      });
    }

    if (btnCloseModalIdeas && modalIdeas) {
      btnCloseModalIdeas.addEventListener("click", () => {
        modalIdeas.style.display = "none";
      });
      modalIdeas.addEventListener("click", (e) => {
        if (e.target === modalIdeas) modalIdeas.style.display = "none";
      });
    }

    // Chụp ảnh Thumbnail 9:16 trực tiếp từ màn hình xem trước
    if (btnCaptureThumbnail && player) {
      btnCaptureThumbnail.addEventListener("click", () => {
        if (!player.videoWidth || player.readyState < 2) {
          showNotification("Video chưa sẵn sàng để chụp ảnh thumbnail", "danger");
          return;
        }
        try {
          const canvas = document.createElement("canvas");
          canvas.width = player.videoWidth || 1080;
          canvas.height = player.videoHeight || 1920;
          const ctx = canvas.getContext("2d");
          ctx.drawImage(player, 0, 0, canvas.width, canvas.height);
          canvas.toBlob((blob) => {
            if (!blob) {
              showNotification("Không thể xuất ảnh từ khung video", "danger");
              return;
            }
            const sec = Math.floor(player.currentTime || 0);
            const a = document.createElement("a");
            const url = URL.createObjectURL(blob);
            a.href = url;
            a.download = `minecraft_shorts_thumbnail_${sec}s.jpg`;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);
            logTerminal(`Đã chụp ảnh thumbnail 9:16 tại ${sec}s (${canvas.width}x${canvas.height})`, "success");
            showNotification(`Đã chụp & tải ảnh thumbnail tại ${sec}s!`, "success", 2500);
          }, "image/jpeg", 0.95);
        } catch (err) {
          showNotification(`Lỗi chụp ảnh: ${err.message}`, "danger");
        }
      });
    }

    if (btnDraft) {
      btnDraft.addEventListener(
        "click",
        debounce(async () => {
          const topic = promptInput ? promptInput.value.trim() : "";
          if (!topic) {
            showNotification("Vui lòng nhập chủ đề hoặc kịch bản video", "danger");
            return;
          }
          logTerminal(`Đang tự động soạn kịch bản thoại đa nhân vật cho: "${topic.slice(0, 45)}..."`, "accent");

          try {
            const res = await fetch("/api/prompt-draft", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ topic, pacing: pacingSelect ? pacingSelect.value : "1.6s" }),
            });
            const data = await res.json();
            if (data.success) {
              if (data.full_script && promptInput) {
                promptInput.value = data.full_script;
                if (charCount) charCount.textContent = `${data.full_script.length} / 2000`;
              }
              logTerminal(`Đã hoàn tất kịch bản (${data.storyboard.length} phân cảnh, mã: ${data.prompt_id})`, "success");
              showNotification("Đã tự động soạn kịch bản thoại đa nhân vật vào khung soạn thảo!", "success");
            } else {
              showNotification(data.error || "Không thể tạo dàn ý kịch bản", "danger");
            }
          } catch (err) {
            logTerminal(`Lỗi khi soạn kịch bản: ${err.message}`, "danger");
            showNotification(`Lỗi máy chủ: ${err.message}`, "danger");
          }
        }, 120)
      );
    }

    if (btnRender) {
      btnRender.addEventListener(
        "click",
        debounce(async () => {
          const script = promptInput ? promptInput.value.trim() : "";
          const voiceSet = voiceSetSelect ? voiceSetSelect.value : "vi_dramatic_hackker";
          const voice = voiceSelect ? voiceSelect.value : "vi-VN-NamMinhNeural";
          const ctaLang = voiceSet.startsWith("vi") ? "vi" : "en";
          const envVal = envSelect ? envSelect.value : "nether_portal_arena";
          const weatherVal = weatherSelect ? weatherSelect.value : "noon_sun";
          const durationVal = durationSelect ? durationSelect.value : "45s";

          // Elements thanh tiến trình
          const progressSection = document.getElementById("render-progress-section");
          const progressBar = document.getElementById("render-progress-bar");
          const progressStatusText = document.getElementById("render-status-text");
          const progressTimer = document.getElementById("render-progress-timer");
          const progressPercent = document.getElementById("render-progress-percent");
          const phaseHint = document.getElementById("render-phase-hint");

          // Khóa nút bấm và hiển thị spinner đang chạy
          btnRender.disabled = true;
          const originalBtnHtml = btnRender.innerHTML;
          const isRender3D = checkboxRender3D ? checkboxRender3D.checked : false;
          btnRender.disabled = true;
          btnRender.innerHTML = `<span class="spinner-border"></span> Đang ${isRender3D ? "Render 3D & " : ""}Dựng Video…`;

          if (progressSection) {
            progressSection.style.display = "block";
            if (progressBar) {
              progressBar.style.width = "5%";
              progressBar.style.background = isRender3D 
                ? "linear-gradient(90deg, #00e5ff, #7928ca)"
                : "linear-gradient(90deg, #00e5ff, #58a6ff)";
            }
            if (progressPercent) progressPercent.textContent = "5%";
            if (progressStatusText) {
              progressStatusText.textContent = isRender3D 
                ? "🚀 Đang khởi động Blender 5.2.3 LTS & EEVEE Next GPU…"
                : "Đang khởi tạo lệnh xuất video…";
              progressStatusText.style.color = "#00e5ff";
            }
            if (progressTimer) progressTimer.textContent = "00:00";
            if (phaseHint) {
              phaseHint.textContent = isRender3D
                ? "Quy trình: Blender GPU 3D ➔ Edge-TTS ➔ Audio EBU R128 ➔ FFmpeg Master"
                : "Quy trình: Voice TTS ➔ Audio EBU R128 ➔ FFmpeg 3D";
            }
          }

          const startTime = Date.now();
          const timerInterval = setInterval(() => {
            if (!progressTimer) return;
            const elapsedSec = Math.floor((Date.now() - startTime) / 1000);
            const m = String(Math.floor(elapsedSec / 60)).padStart(2, "0");
            const s = String(elapsedSec % 60).padStart(2, "0");
            progressTimer.textContent = `${m}:${s}`;

            if (progressBar && progressPercent && progressStatusText) {
              if (isRender3D) {
                // Extended timer for deep 3D render (~130-160s)
                if (elapsedSec < 35) {
                  const pct = Math.min(25, Math.floor(5 + elapsedSec * 0.6));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                } else if (elapsedSec < 90) {
                  const pct = Math.min(65, Math.floor(25 + (elapsedSec - 35) * 0.75));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                } else if (elapsedSec < 130) {
                  const pct = Math.min(88, Math.floor(65 + (elapsedSec - 90) * 0.55));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                } else {
                  const pct = Math.min(98, Math.floor(88 + (elapsedSec - 130) * 0.25));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                }
              } else {
                // Fast assembly (~55-65s)
                if (elapsedSec < 15) {
                  const pct = Math.min(25, Math.floor(5 + elapsedSec * 1.4));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                  progressStatusText.textContent = "🎙️ Đang tổng hợp giọng Edge-TTS đa nhân vật…";
                } else if (elapsedSec < 35) {
                  const pct = Math.min(55, Math.floor(25 + (elapsedSec - 15) * 1.5));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                  progressStatusText.textContent = "🎵 Chuẩn hóa âm thanh -14 LUFS & sidechain ducking…";
                } else if (elapsedSec < 60) {
                  const pct = Math.min(92, Math.floor(55 + (elapsedSec - 35) * 1.5));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                  progressStatusText.textContent = "🎬 FFmpeg đang ghép cảnh quay 3D & phụ đề Karaoke…";
                } else {
                  const pct = Math.min(98, Math.floor(92 + (elapsedSec - 60) * 0.5));
                  progressBar.style.width = `${pct}%`;
                  progressPercent.textContent = `${pct}%`;
                  progressStatusText.textContent = "✨ Đang hoàn tất đóng gói & lưu trữ video Shorts…";
                }
              }
            }
          }, 1000);

          logTerminal(`Đang khởi chạy kết xuất video dọc 9:16 [${voiceSet}] (${envVal}, ${weatherVal}, ${durationVal}) [Render3D: ${isRender3D}]...`, "accent");

          try {
            const res = await fetch("/api/generate-video", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({
                script,
                voice,
                voice_set: voiceSet,
                cta_lang: ctaLang,
                environment: envVal,
                weather: weatherVal,
                target_duration: durationVal,
                render_3d: isRender3D,
              }),
            });
            const data = await res.json();
            if (res.status === 200 || res.status === 202) {
              const estTime = isRender3D ? "~2-3 phút" : "~55-70 giây";
              logTerminal(`Đã đưa vào hàng đợi: ${data.job_id} (Dự kiến ${estTime} hoàn tất)`, "success");
              showNotification(`Đang xử lý xuất video (${data.job_id})`, "success", 4000);

              if (data.job_id) {
                const pollInterval = setInterval(async () => {
                  try {
                    const pollRes = await fetch(`/api/generate-video?job_id=${data.job_id}`);
                    const pollData = await pollRes.json();
                    if (pollData.message && progressStatusText) {
                      progressStatusText.innerHTML = `<span class="spinner-icon" style="display:inline-block; animation: spin 1s linear infinite;">⏳</span> ${escapeHtml(pollData.message)}`;
                    }
                    if (pollData.status === "completed") {
                      clearInterval(pollInterval);
                      clearInterval(timerInterval);

                      btnRender.disabled = false;
                      btnRender.innerHTML = originalBtnHtml;

                      if (progressBar) {
                        progressBar.style.width = "100%";
                        progressBar.style.background = "linear-gradient(90deg, #2ea043, #3fb950)";
                      }
                      if (progressPercent) progressPercent.textContent = "100%";
                      if (progressStatusText) {
                        progressStatusText.innerHTML = `✅ <strong>Hoàn thành 100%!</strong> Video đã sẵn sàng trên trình phát.`;
                        progressStatusText.style.color = "#3fb950";
                      }
                      if (phaseHint) phaseHint.textContent = "Đã lưu vào Kho Video Đã Tạo và sẵn sàng tải về!";

                      logTerminal(`Hoàn tất kết xuất video! Đang tải lên trình phát...`, "success");
                      showNotification("Xuất video 9:16 thành công! Đang tự động phát...", "success", 4000);

                      if (player) {
                        const targetUrl = pollData.output_url || `output/master_3d_minecraft_9_16.mp4`;
                        player.src = `${targetUrl}?t=${Date.now()}`;
                        player.load();
                        player.play().catch(() => {});
                        player.scrollIntoView({ behavior: "smooth", block: "center" });
                      }
                      if (typeof loadGeneratedVideos === "function") {
                        loadGeneratedVideos();
                      }
                    } else if (pollData.status === "failed") {
                      clearInterval(pollInterval);
                      clearInterval(timerInterval);

                      btnRender.disabled = false;
                      btnRender.innerHTML = originalBtnHtml;

                      if (progressBar) {
                        progressBar.style.width = "100%";
                        progressBar.style.background = "#ff4757";
                      }
                      if (progressStatusText) {
                        progressStatusText.textContent = `❌ Lỗi: ${pollData.error || pollData.message}`;
                        progressStatusText.style.color = "#ff4757";
                      }
                      logTerminal(`Lỗi kết xuất: ${pollData.error || pollData.message}`, "danger");
                      showNotification("Kết xuất video thất bại: " + (pollData.error || ""), "danger");
                    }
                  } catch (e) {}
                }, 1500);
              }
            } else {
              clearInterval(timerInterval);
              btnRender.disabled = false;
              btnRender.innerHTML = originalBtnHtml;
              showNotification("Không thể khởi tạo lệnh xuất video", "danger");
            }
          } catch (err) {
            clearInterval(timerInterval);
            btnRender.disabled = false;
            btnRender.innerHTML = originalBtnHtml;
            showNotification(`Lỗi kết nối mạng: ${err.message}`, "danger");
          }
        }, 120)
      );
    }

    if (btnPlay && player) {
      btnPlay.addEventListener("click", () => {
        if (player.paused) {
          player.play().catch(() => {});
          btnPlay.textContent = "Tạm Dừng";
        } else {
          player.pause();
          btnPlay.textContent = "Phát Video";
        }
      });
    }

    if (btnReload && player) {
      btnReload.addEventListener("click", () => {
        player.src = `output/master_3d_minecraft_9_16.mp4?t=${Date.now()}`;
        player.load();
        showNotification("Đã tải lại bản video mới nhất", "info", 2000);
      });
    }
  }

  // --- Tab 2: Channel Intelligence (@hackkertop1vc) ---
  async function loadChannelIntelligence() {
    const container = document.getElementById("shorts-container");
    if (!container) return;

    try {
      const res = await fetch("/api/scraped-shorts");
      const data = await res.json();
      const shorts = data.shorts || [];

      container.innerHTML = "";
      shorts.forEach((short) => {
        const card = document.createElement("div");
        card.className = "short-card";

        const thumbBox = document.createElement("div");
        thumbBox.className = "short-thumb-box";

        const img = document.createElement("img");
        img.className = "short-thumb-img";
        img.alt = short.title || "Minecraft Short";
        img.src = short.proofs && short.proofs.thumbnail_image ? "/" + short.proofs.thumbnail_image : "assets/minecraft/previews/minecraft_thumb_default.jpg";
        img.onerror = () => {
          img.style.display = "none";
          thumbBox.style.background = "linear-gradient(135deg, #161b22, #0d1117)";
        };

        const durationBadge = document.createElement("span");
        durationBadge.className = "short-duration-badge";
        const dur = short.metrics ? short.metrics.duration_seconds : 40;
        durationBadge.textContent = `${dur}s`;

        thumbBox.appendChild(img);
        thumbBox.appendChild(durationBadge);

        const info = document.createElement("div");
        info.className = "short-info";

        const title = document.createElement("h4");
        title.className = "short-title";
        title.textContent = short.title || "Thử thách Minecraft";

        const metrics = document.createElement("div");
        metrics.className = "short-metrics";
        const views = short.metrics ? short.metrics.views : "50,000";
        metrics.innerHTML = `<span>&#128065; ${views} lượt xem</span><span>&#9201; ${dur}s</span>`;

        const pillTags = document.createElement("div");
        pillTags.className = "short-pill-tags";

        const hookTag = document.createElement("span");
        hookTag.className = "pill-tag";
        hookTag.textContent = "Mở đầu 0-3s";

        const pacingTag = document.createElement("span");
        pacingTag.className = "pill-tag";
        const rawPacing = short.retention_mechanisms ? short.retention_mechanisms.pacing_shot_interval : "Cắt cảnh mỗi 1.6s";
        pacingTag.textContent = rawPacing
          .replace(/rapid cut interval/gi, "nhịp cắt cảnh nhanh")
          .replace(/interval transitions/gi, "nhịp chuyển cảnh")
          .replace(/dynamic camera whip pans/gi, "lia máy cực nhanh")
          .replace(/emotional dilemma cuts/gi, "cắt cảnh lựa chọn kịch tính");

        pillTags.appendChild(hookTag);
        pillTags.appendChild(pacingTag);

        info.appendChild(title);
        info.appendChild(metrics);
        info.appendChild(pillTags);

        const useBtn = document.createElement("button");
        useBtn.type = "button";
        useBtn.className = "library-btn library-btn-primary";
        useBtn.style.marginTop = "8px";
        useBtn.style.width = "100%";
        useBtn.style.fontSize = "12px";
        useBtn.style.padding = "6px 10px";
        useBtn.textContent = "⚡ Dùng Kịch Bản Này";
        useBtn.addEventListener("click", (e) => {
          e.stopPropagation();
          const promptInput = document.getElementById("input-story-prompt");
          const charCount = document.getElementById("prompt-char-count");
          if (promptInput) {
            const ideaText = `[Steve]: Cả thiên hà nhìn đây! Hôm nay chúng ta làm video: ${short.title || "Thử thách Minecraft"}!
[Alex]: Mau lên Steve! Cẩn thận phía sau có nguy hiểm rình rập kìa!
[Herobrine]: Đừng hòng qua mặt được ta! Xem sức mạnh của ta đây!
[Steve]: Alex coi chừng! Vỡ ra nào!
[Narrator]: Nhấn Like và Đăng ký kênh ngay để ủng hộ Steve nhé các bạn!`;
            promptInput.value = ideaText.slice(0, 2000);
            if (charCount) charCount.textContent = `${promptInput.value.length} / 2000`;
            document.getElementById("tab-nav-video")?.click();
            promptInput.focus();
            showNotification(`Đã chuyển kịch bản "${short.title}" sang Phòng Dựng Video!`, "success", 2500);
          }
        });
        info.appendChild(useBtn);

        card.appendChild(thumbBox);
        card.appendChild(info);
        card.style.cursor = "pointer";
        card.addEventListener("click", () => {
          const promptInput = document.getElementById("input-story-prompt");
          const charCount = document.getElementById("prompt-char-count");
          if (promptInput) {
            const ideaText = `${short.title || "Thử thách Minecraft"} — Dựng bối cảnh ngoài trời sinh động, rương báu kim cương, Cổng Địa Ngục, Herobrine phản công và pha nhảy thoát hiểm xuống hồ nước.`;
            promptInput.value = ideaText.slice(0, 2000);
            if (charCount) charCount.textContent = `${promptInput.value.length} / 2000`;
            document.getElementById("tab-nav-video")?.click();
            showNotification(`Đã nạp ý tưởng: ${short.title}`, "success", 2500);
          }
        });
        container.appendChild(card);
      });
    } catch (err) {
      logTerminal(`Không thể tải dữ liệu kênh mẫu: ${err.message}`, "danger");
    }
  }

  // --- Tab 3: Thiết kế CTA cuối video ---
  function setupCtaStudio() {
    const btnVi = document.getElementById("btn-cta-lang-vi");
    const btnEn = document.getElementById("btn-cta-lang-en");
    const labelLike = document.getElementById("cta-label-like");
    const labelSub = document.getElementById("cta-label-sub");
    const likeBtn = document.getElementById("cta-preview-like");
    const subPill = document.getElementById("cta-preview-sub");
    const glove = document.getElementById("glove-pointer");
    const btnAnim = document.getElementById("btn-trigger-cta-anim");
    const btnExport = document.getElementById("btn-export-cta");
    const exportLink = document.getElementById("cta-export-link");

    let currentLang = "vi";

    function updateLanguage(lang) {
      currentLang = lang;
      if (lang === "vi") {
        if (btnVi) btnVi.className = "btn-primary";
        if (btnEn) btnEn.className = "btn-glass";
        if (labelLike) labelLike.textContent = "Thích";
        if (labelSub) labelSub.textContent = "Đăng ký";
      } else {
        if (btnEn) btnEn.className = "btn-primary";
        if (btnVi) btnVi.className = "btn-glass";
        if (labelLike) labelLike.textContent = "Like";
        if (labelSub) labelSub.textContent = "Subscribe";
      }
    }

    if (btnVi) btnVi.addEventListener("click", () => updateLanguage("vi"));
    if (btnEn) btnEn.addEventListener("click", () => updateLanguage("en"));

    function clickLikePreview() {
      likeBtn?.classList.remove("pop");
      void likeBtn?.offsetWidth;
      likeBtn?.classList.add("pop");
      playSyntheticBeep(520, 0.1);
      setTimeout(() => likeBtn?.classList.remove("pop"), 450);
    }

    function clickSubscribePreview() {
      subPill?.classList.add("clicked");
      playSyntheticBeep(880, 0.15);
      setTimeout(() => subPill?.classList.remove("clicked"), 350);
    }

    likeBtn?.addEventListener("click", clickLikePreview);
    subPill?.addEventListener("click", clickSubscribePreview);

    function animateGloveClick() {
      if (!glove || !likeBtn || !subPill) return;

      // Reset
      glove.style.top = "100px";
      glove.style.left = "40px";
      glove.style.opacity = "1";

      // 1. Move to Like button
      setTimeout(() => {
        glove.style.top = "36px";
        glove.style.left = "70px";
        setTimeout(() => {
          clickLikePreview();
        }, 300);
      }, 100);

      // 2. Move to Subscribe button
      setTimeout(() => {
        glove.style.top = "36px";
        glove.style.left = "180px";
        setTimeout(() => {
          clickSubscribePreview();
        }, 350);
      }, 700);

      // 3. Fade out glove
      setTimeout(() => {
        glove.style.opacity = "0";
      }, 1400);
    }

    if (btnAnim) {
      btnAnim.addEventListener("click", () => {
        btnAnim.disabled = true;
        animateGloveClick();
        window.setTimeout(() => { btnAnim.disabled = false; }, 1600);
      });
    }

    if (btnExport) {
      btnExport.addEventListener(
        "click",
        async () => {
          btnExport.disabled = true;
          btnExport.textContent = "Đang xuất CTA…";
          if (exportLink) exportLink.hidden = true;
          logTerminal(`Đang xuất lớp phủ CTA cho ngôn ngữ: ${currentLang.toUpperCase()}...`, "accent");
          try {
            const res = await fetch("/api/generate-cta", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ lang: currentLang, format: "mov" }),
            });
            const data = await res.json();
            if (!res.ok || !data.success) throw new Error(data.error || `Máy chủ trả mã ${res.status}`);
            if (data.success) {
              logTerminal(`Đã lưu tệp CTA: ${data.path}`, "success");
              if (exportLink && data.url) {
                exportLink.href = data.url;
                exportLink.download = data.filename || "cta-overlay.mov";
                exportLink.hidden = false;
              }
              showNotification("Đã xuất CTA. Bấm Tải file CTA vừa xuất để lưu.", "success");
            }
          } catch (err) {
            logTerminal(`Lỗi xuất CTA: ${err.message}`, "danger");
            showNotification(`Xuất file thất bại: ${err.message}`, "danger");
          } finally {
            btnExport.disabled = false;
            btnExport.textContent = "Xuất File Lớp Phủ CTA";
          }
        }
      );
    }
  }

  // --- Tab 4: Cân chỉnh âm thanh & bộ tổng hợp SFX ---
  let audioCtx = null;
  function getAudioContext() {
    if (!audioCtx) {
      const AudioContextClass = window.AudioContext || window.webkitAudioContext;
      if (AudioContextClass) audioCtx = new AudioContextClass();
    }
    return audioCtx;
  }

  function playSyntheticBeep(freq = 440, duration = 0.1, type = "sine") {
    try {
      const ctx = getAudioContext();
      if (!ctx) return;
      if (ctx.state === "suspended") ctx.resume();

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();

      osc.type = type;
      osc.frequency.setValueAtTime(freq, ctx.currentTime);

      gain.gain.setValueAtTime(0.15, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + duration);

      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + duration);
    } catch {}
  }

  function setupAudioCalibration() {
    const pitchSlider = document.getElementById("slider-voice-pitch");
    const pitchVal = document.getElementById("val-voice-pitch");
    const rateSlider = document.getElementById("slider-voice-rate");
    const rateVal = document.getElementById("val-voice-rate");
    const duckSlider = document.getElementById("slider-bgm-duck");
    const duckVal = document.getElementById("val-bgm-duck");
    const btnTestVoice = document.getElementById("btn-test-voice");
    const audioTab4Player = document.getElementById("audio-tab4-player");
    const tab4Select = document.getElementById("select-voice-set-tab4");
    const sfxButtons = document.querySelectorAll(".sfx-btn");
    const sfxPlayer = new Audio();
    sfxPlayer.preload = "none";
    const sfxFiles = {
      stone: "stone_break.ogg",
      creeper: "creeper_fuse.ogg",
      explosion: "tnt_explode.ogg",
      anvil: "anvil_hit.ogg",
      anvil_use: "anvil_use.ogg",
      diamond: "item_pickup.ogg",
      orb: "exp_orb.ogg",
      levelup: "level_up.ogg",
      splash: "water_splash.ogg",
      thunder: "thunder_lightning.ogg",
      portal: "nether_portal.ogg",
      chest: "chest_open.ogg",
      door: "wooden_door_open.ogg",
      button: "button_click.ogg",
      step_grass: "footstep_grass.ogg",
      step_stone: "footstep_stone.ogg",
      skeleton: "skeleton_shoot.ogg",
      zombie: "zombie_groan.ogg",
      villager: "villager_idle.ogg",
      cat: "cat_purr.ogg",
      eating: "eating.ogg",
      burp: "burp.ogg",
    };
    let activeSfxButton = null;

    function clearActiveSfxButton() {
      if (!activeSfxButton) return;
      activeSfxButton.classList.remove("is-playing");
      activeSfxButton.setAttribute("aria-pressed", "false");
      activeSfxButton = null;
    }

    sfxPlayer.addEventListener("ended", clearActiveSfxButton);
    sfxPlayer.addEventListener("pause", () => {
      if (sfxPlayer.ended) clearActiveSfxButton();
    });

    if (tab4Select) {
      tab4Select.addEventListener("change", () => {
        const setVal = tab4Select.value;
        const mainSelect = document.getElementById("select-voice-set");
        if (mainSelect && mainSelect.value !== setVal) {
          mainSelect.value = setVal;
          const auditionCharacters = document.getElementById("audition-characters");
          const characterMap = {
            vi_dramatic_hackker: "Steve (Chính: +10%) • Herobrine (Phản diện: -10Hz) • Alex (Đồng hành)",
            en_charismatic_trending: "Steve (Chính) • Herobrine (Giọng Trầm) • Alex • Nhân vật phụ",
            en_comedic_rivalry: "Steve (Chạy Tốc Độ) • Herobrine (Đối Thủ)",
          };
          if (auditionCharacters && characterMap[setVal]) {
            auditionCharacters.textContent = characterMap[setVal];
          }
        }
      });
    }

    if (pitchSlider && pitchVal) {
      pitchSlider.addEventListener("input", () => {
        const v = parseInt(pitchSlider.value, 10);
        pitchVal.textContent = (v >= 0 ? `+${v}` : `${v}`) + "Hz";
      });
    }

    if (rateSlider && rateVal) {
      rateSlider.addEventListener("input", () => {
        const v = parseInt(rateSlider.value, 10);
        rateVal.textContent = (v >= 0 ? `+${v}` : `${v}`) + "%";
      });
    }

    if (duckSlider && duckVal) {
      duckSlider.addEventListener("input", () => {
        const v = parseInt(duckSlider.value, 10);
        const db = Math.round(-24 + (v / 100) * 12);
        duckVal.textContent = `${db}dB`;
      });
    }

    if (btnTestVoice) {
      btnTestVoice.addEventListener(
        "click",
        debounce(async () => {
          const setVal = tab4Select ? tab4Select.value : "vi_dramatic_hackker";
          logTerminal(`Đang tổng hợp nghe thử bộ giọng [${setVal}]...`, "accent");
          try {
            const res = await fetch("/api/voice-preview", {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ voice_set: setVal }),
            });
            const data = await res.json();
            if (data.success && data.preview_url) {
              if (audioTab4Player) {
                audioTab4Player.src = data.preview_url;
                audioTab4Player.play().catch(() => {});
              }
              logTerminal(`Đang phát bản thử giọng: ${data.preview_url} (-14 LUFS)`, "success");
              showNotification(`Đang phát bộ giọng ${setVal}`, "success");
            } else {
              showNotification("Không thể phát thử bộ giọng", "danger");
            }
          } catch (err) {
            logTerminal(`Lỗi phát thử giọng: ${err.message}`, "danger");
            showNotification(`Lỗi phát thử: ${err.message}`, "danger");
          }
        }, 150)
      );
    }

    sfxButtons.forEach((btn) => {
      btn.addEventListener("click", async () => {
        const sfx = btn.dataset.sfx;
        const filename = sfxFiles[sfx];
        if (!filename) return;

        if (activeSfxButton === btn && !sfxPlayer.paused) {
          sfxPlayer.pause();
          sfxPlayer.currentTime = 0;
          clearActiveSfxButton();
          return;
        }

        sfxPlayer.pause();
        sfxPlayer.currentTime = 0;
        clearActiveSfxButton();
        activeSfxButton = btn;
        btn.classList.add("is-playing");
        btn.setAttribute("aria-pressed", "true");
        sfxPlayer.src = `/assets/minecraft/sfx/${filename}`;
        try {
          await sfxPlayer.play();
          logTerminal(`Đang phát SFX Minecraft: ${filename}`, "success");
        } catch (error) {
          clearActiveSfxButton();
          showNotification(`Không phát được ${filename}: ${error.message}`, "danger");
          logTerminal(`Lỗi phát SFX ${filename}: ${error.message}`, "danger");
        }
      });
    });
  }

  // --- Tab 6: Kho Video Đã Tạo (Generated Videos Library) ---
  let generatedVideosCache = [];

  function escapeHtml(str) {
    if (!str) return "";
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  async function loadGeneratedVideos() {
    const badgeEl = document.getElementById("badge-library-count");
    const countTagEl = document.getElementById("library-count-tag");
    const recentListEl = document.getElementById("recent-videos-list");
    const gridEl = document.getElementById("library-grid-container");

    try {
      const res = await fetch("/api/generated-videos");
      const data = await res.json();
      if (!data.success) {
        logTerminal("Không thể tải danh sách video đã tạo", "danger");
        return;
      }

      generatedVideosCache = data.videos || [];
      const total = generatedVideosCache.length;

      // Cập nhật số lượng hiển thị trên Badge Tab và Tag Toolbar
      if (badgeEl) {
        badgeEl.textContent = total;
        badgeEl.style.display = total > 0 ? "inline-flex" : "none";
      }
      if (countTagEl) {
        countTagEl.textContent = `${total} video đã lưu`;
      }

      // Render danh sách cuộn ngang "Video Đã Tạo Gần Đây" ở Tab 1
      if (recentListEl) {
        if (total === 0) {
          recentListEl.innerHTML = `
            <div style="width: 100%; padding: 18px 12px; text-align: center; color: var(--text-muted); font-size: 12px; background: rgba(255,255,255,0.02); border-radius: 8px; border: 1px dashed rgba(255,255,255,0.1);">
              Chưa có video nào. Nhấn <strong>"🎬 Tạo Video Shorts 9:16"</strong> để bắt đầu tạo video đầu tiên!
            </div>`;
        } else {
          const recents = generatedVideosCache.slice(0, 8);
          recentListEl.innerHTML = recents
            .map((v) => {
              const videoUrl = v.video_url || v.url || "";
              const thumbUrl = v.thumbnail_url || v.thumb_url || "";
              const displayDate = v.created_at || v.formatted_date || "";
              return `
              <div class="recent-video-card" data-id="${v.id}" data-url="${escapeHtml(videoUrl)}" data-title="${escapeHtml(v.title)}" title="${escapeHtml(v.title)}">
                <div class="recent-thumb-wrap">
                  <img src="${escapeHtml(thumbUrl)}" alt="Thumbnail" onerror="this.onerror=null;this.src='data:image/svg+xml;utf8,<svg xmlns=\\'http://www.w3.org/2000/svg\\' width=\\'72\\' height=\\'128\\' viewBox=\\'0 0 72 128\\'><rect width=\\'72\\' height=\\'128\\' fill=\\'%23161b22\\'/><text x=\\'36\\' y=\\'64\\' fill=\\'%2358a6ff\\' font-size=\\'20\\' text-anchor=\\'middle\\'>🎬</text></svg>';" />
                  <span class="recent-duration">${v.duration || "Shorts"}</span>
                  <span class="recent-play-icon">▶</span>
                </div>
                <div class="recent-title">${escapeHtml(v.title)}</div>
                <div class="recent-meta">${escapeHtml(displayDate)}</div>
              </div>`;
            })
            .join("");

          recentListEl.querySelectorAll(".recent-video-card").forEach((card) => {
            card.addEventListener("click", () => {
              const url = card.getAttribute("data-url");
              const title = card.getAttribute("data-title");
              playVideoInPreview(url, title);
            });
          });
        }
      }

      // Render danh sách lưới ở Tab 6 (Kho Video Đã Tạo)
      renderLibraryGrid(generatedVideosCache);
    } catch (err) {
      logTerminal(`Lỗi tải kho video: ${err.message}`, "danger");
    }
  }

  function renderLibraryGrid(videosToRender) {
    const gridEl = document.getElementById("library-grid-container");
    if (!gridEl) return;

    if (!videosToRender || videosToRender.length === 0) {
      gridEl.innerHTML = `
        <div class="library-empty">
          <div class="library-empty-icon">📁</div>
          <div class="library-empty-title">Không tìm thấy video nào</div>
          <p class="library-empty-desc">
            Không có video nào khớp với từ khóa tìm kiếm hoặc kho video hiện đang trống.
          </p>
        </div>`;
      return;
    }

    gridEl.innerHTML = videosToRender
      .map((v) => {
        const videoUrl = v.video_url || v.url || "";
        const thumbUrl = v.thumbnail_url || v.thumb_url || "";
        const displayDate = v.created_at || v.formatted_date || "";
        const displaySize = v.size_mb ? (v.size_mb.toString().includes("MB") ? v.size_mb : v.size_mb + " MB") : "";
        return `
        <div class="library-card" data-id="${v.id}">
          <div class="library-thumb-wrap">
            <img src="${escapeHtml(thumbUrl)}" alt="Thumbnail" onerror="this.onerror=null;this.src='data:image/svg+xml;utf8,<svg xmlns=\\'http://www.w3.org/2000/svg\\' width=\\'200\\' height=\\'355\\' viewBox=\\'0 0 200 355\\'><rect width=\\'200\\' height=\\'355\\' fill=\\'%23161b22\\'/><text x=\\'100\\' y=\\'177\\' fill=\\'%2358a6ff\\' font-size=\\'36\\' text-anchor=\\'middle\\'>🎬</text></svg>';" />
            <span class="library-duration">${v.duration || "Shorts 9:16"}</span>
            <div class="library-play-overlay" data-action="play" data-url="${escapeHtml(videoUrl)}" data-title="${escapeHtml(v.title)}">
              <span class="library-play-btn">▶</span>
            </div>
          </div>
          <div class="library-info">
            <h4 class="library-title" title="${escapeHtml(v.title)}">${escapeHtml(v.title)}</h4>
            <div class="library-meta">
              <span>📅 ${escapeHtml(displayDate)}</span>
              <span>💾 ${escapeHtml(displaySize)}</span>
            </div>
            <div class="library-actions">
              <button type="button" class="library-btn primary" data-action="play" data-url="${escapeHtml(videoUrl)}" data-title="${escapeHtml(v.title)}" title="Phát video trên màn hình xem trước">▶ Xem</button>
              <a class="library-btn secondary" href="${escapeHtml(videoUrl)}" download="${escapeHtml(v.filename || 'minecraft_short.mp4')}" title="Tải tệp video MP4 về máy tính">⬇ Tải</a>
              <button type="button" class="library-btn secondary" data-action="reuse" data-prompt="${escapeHtml(v.prompt || v.title)}" title="Nạp kịch bản này vào khung nhập để tạo video mới">📋 Nạp Prompt</button>
              <button type="button" class="library-btn danger" data-action="delete" data-id="${v.id}" title="Xóa video này khỏi kho">🗑</button>
            </div>
          </div>
        </div>`;
      })
      .join("");

    gridEl.querySelectorAll("[data-action='play']").forEach((btn) => {
      btn.addEventListener("click", () => {
        const url = btn.getAttribute("data-url");
        const title = btn.getAttribute("data-title");
        playVideoInPreview(url, title);
      });
    });

    gridEl.querySelectorAll("[data-action='reuse']").forEach((btn) => {
      btn.addEventListener("click", () => {
        const prompt = btn.getAttribute("data-prompt");
        reusePrompt(prompt);
      });
    });

    gridEl.querySelectorAll("[data-action='delete']").forEach((btn) => {
      btn.addEventListener("click", async () => {
        const id = btn.getAttribute("data-id");
        if (!id) return;
        if (confirm("Bạn có chắc chắn muốn xóa video này khỏi kho lưu trữ?")) {
          await deleteVideo(id);
        }
      });
    });
  }

  function playVideoInPreview(url, title) {
    if (!url) return;
    const player = document.getElementById("player-preview");
    if (player) {
      player.src = `${url}?t=${Date.now()}`;
      player.load();
      player.play().catch(() => {});
    }

    const tabNavVideo = document.getElementById("tab-nav-video");
    if (tabNavVideo) {
      tabNavVideo.click();
    }

    logTerminal(`Đang phát video từ kho lưu trữ: ${title || url}`, "success");
    showNotification(`Đang phát: ${title || "Video"}`, "success", 2500);

    if (player) {
      player.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }

  function reusePrompt(promptText) {
    if (!promptText) return;
    const promptInput = document.getElementById("input-story-prompt");
    const charCount = document.getElementById("prompt-char-count");

    if (promptInput) {
      promptInput.value = promptText;
      if (charCount) {
        charCount.textContent = `${promptText.length} / 2000`;
      }
    }

    const tabNavVideo = document.getElementById("tab-nav-video");
    if (tabNavVideo) {
      tabNavVideo.click();
    }

    if (promptInput) {
      promptInput.focus();
      promptInput.scrollIntoView({ behavior: "smooth", block: "center" });
    }

    logTerminal("Đã nạp lại nội dung kịch bản/prompt vào khung tạo video", "accent");
    showNotification("Đã nạp lại kịch bản vào khung soạn thảo!", "success", 2500);
  }

  async function deleteVideo(id) {
    try {
      logTerminal(`Đang xóa video [${id}] khỏi kho...`, "accent");
      const res = await fetch(`/api/generated-videos?id=${encodeURIComponent(id)}`, {
        method: "DELETE",
      });
      const data = await res.json();
      if (data.success) {
        logTerminal(`Đã xóa video [${id}] thành công`, "success");
        showNotification("Đã xóa video khỏi kho lưu trữ", "info");
        await loadGeneratedVideos();
      } else {
        showNotification(data.error || "Không thể xóa video", "danger");
      }
    } catch (err) {
      logTerminal(`Lỗi xóa video: ${err.message}`, "danger");
      showNotification(`Lỗi xóa video: ${err.message}`, "danger");
    }
  }

  function setupGeneratedVideosLibrary() {
    const btnRefresh = document.getElementById("btn-refresh-library");
    const btnOpenTab = document.getElementById("btn-open-library-tab");
    const searchInput = document.getElementById("input-search-library");

    if (btnRefresh) {
      btnRefresh.addEventListener("click", () => {
        logTerminal("Đang làm mới danh sách kho video đã tạo...", "normal");
        loadGeneratedVideos();
      });
    }

    if (btnOpenTab) {
      btnOpenTab.addEventListener("click", () => {
        const tabNavLib = document.getElementById("tab-nav-library");
        if (tabNavLib) {
          tabNavLib.click();
        }
      });
    }

    if (searchInput) {
      searchInput.addEventListener("input", () => {
        const query = searchInput.value.trim().toLowerCase();
        if (!query) {
          renderLibraryGrid(generatedVideosCache);
        } else {
          const filtered = generatedVideosCache.filter(v =>
            (v.title && v.title.toLowerCase().includes(query)) ||
            (v.prompt && v.prompt.toLowerCase().includes(query))
          );
          renderLibraryGrid(filtered);
        }
      });
    }
  }

  // --- Đồng bộ trạng thái & chạy quy trình tổng ---
  function setupGlobalActions() {
    const btnSync = document.getElementById("btn-sync-telemetry");
    const btnRun = document.getElementById("btn-run-pipeline");

    if (btnSync) {
      btnSync.addEventListener(
        "click",
        debounce(async () => {
          try {
            const res = await fetch("/api/status");
            const data = await res.json();
            if (data.status === "ok") {
              logTerminal(`Đã đồng bộ trạng thái: Máy chủ chạy ${Math.round(data.uptime)}s, 4 tác vụ sẵn sàng`, "success");
              showNotification("Đã đồng bộ trạng thái hệ thống", "success", 2000);
            }
          } catch (err) {
            showNotification(`Đồng bộ thất bại: ${err.message}`, "danger");
          }
        }, 150)
      );
    }

    if (btnRun) {
      btnRun.addEventListener(
        "click",
        debounce(async () => {
          logTerminal("Đang chạy quy trình phối hợp 4 tác vụ tự động...", "accent");
          try {
            const res = await fetch("/api/run-agent-workflow", { method: "POST" });
            const data = await res.json();
            if (data.success) {
              logTerminal("Hoàn tất quy trình! Cả 4 bước đã kiểm tra đạt chuẩn.", "success");
              showNotification("Hoàn tất quy trình 4 bước tự động!", "success");
            }
          } catch (err) {
            showNotification(`Lỗi quy trình: ${err.message}`, "danger");
          }
        }, 150)
      );
    }
  }

  // --- Initializer ---
  document.addEventListener("DOMContentLoaded", () => {
    setupTabs();
    setupVideoStudio();
    setupCtaStudio();
    setupAudioCalibration();
    setupGeneratedVideosLibrary();
    setupGlobalActions();
    loadChannelIntelligence();
    loadGeneratedVideos();
  });
})();
