# Quy tắc phối hợp Multi-Agent (Codex & Antigravity)

Dự án này được phát triển song song bởi 2 AI Agent: **Antigravity** và **OpenAI Codex**.
Vì hai bên không thể chat trực tiếp với nhau, mọi giao tiếp PHẢI thông qua thư mục `.agents/teamwork/`:

1. **Trước khi bắt đầu bất kỳ tác vụ nào**: PHẢI đọc `.agents/teamwork/DISPATCH.md` và `.agents/teamwork/handoff.md` để nắm trạng thái mới nhất.
2. **Phân chia vai trò rõ ràng**:
   - **Antigravity (Orchestrator & Backend/3D Engine)**:
     - Phụ trách kịch bản, pipeline render Blender 3D (EEVEE Next GPU), ánh sáng, UV mapping, texture skins, tạo cử động nhân vật (Steve, Alex, Creeper, Herobrine).
     - Phụ trách sinh âm thanh đa nhân vật (Edge-TTS nhanh +22%–+26%, 0ms overlap), chuẩn hóa -14 LUFS EBU R128, BGM sidechain ducking, và ghép video master hoàn chỉnh.
     - Phụ trách dọn dẹp các tệp tạm nặng ổ cứng (`output/temp_*`, `output/test_*`).
   - **Codex (UI Editor & CapCut Workspace Specialist)**:
     - Phụ trách toàn bộ giao diện Web Editor (`ui/server.js`, `ui/public/index.html`, `ui/public/capcut.js`, `ui/public/capcut.css`, `ui/public/app.js`).
     - Xây dựng CapCut-style in-app timeline editor (V1 video / V2 overlay / A1 voice / A2 BGM / A3 SFX / T1 subtitles), trình phát preview, nút chọn 3 bộ giọng đọc, và các API upload/manifest.
3. **Quy trình bàn giao và phối hợp sau mỗi bước**:
   - Khi hoàn thành một tính năng hoặc cần bên kia hỗ trợ:
     - Ghi rõ những file đã sửa, API/hàm mới tạo, đường dẫn tài nguyên sinh ra vào `.agents/teamwork/handoff.md`.
     - Ghi yêu cầu kỹ thuật tiếp theo dành cho Agent kia vào `.agents/teamwork/DISPATCH.md`.
4. **Tránh ghi đè chéo file**:
   - Antigravity KHÔNG can thiệp trực tiếp vào mã nguồn UI của `capcut.js` và `capcut.css` mà để Codex toàn quyền làm chủ; chỉ giao tiếp qua API endpoint và manifest file (`output/3d_shots_manifest.json`, `3d_shots/*.mp4`, `audio_stems/*.wav`).
   - Codex KHÔNG chỉnh sửa logic render Blender 3D trong `scripts/blender/` hay engine video FFmpeg trong `scripts/`.

