# BẢN GIAO VIỆC CHO OPENAI CODEX (DISPATCH.md)

## 🎯 HOTFIX CĂN CHỈNH GÓC MÁY 3D & HOÀN THIỆN MASTER VIDEO CĂN CỨ TRÊN CÂY (2026-11-14)

- **Antigravity (Orchestrator & 3D Engine)**:
  1. **Khắc phục triệt để lỗi góc máy và vật cản trong Biome Treehouse**:
     - Phát hiện nguyên nhân camera bị đâm vào thân cây/tường đất trong Shot 5 và bị tán lá che trong Shot 1-2: Cột thang và 4 cây sồi cổ thụ đặt sai vị trí hành lang ống kính.
     - Dời 4 cây sồi ra phía sau (`Y = 4.0`) và hai bên (`X = ±4.0`), dời cột thang ra sau nhà cây, giải phóng 100% hành lang ống kính phía trước (`Y <= 0`).
     - Tinh chỉnh khoảng cách camera chuẩn tỉ lệ dọc 9:16 (3.0m – 3.8m), căn khung hình thấy trọn vẹn nhân vật Steve, Alex, Maizen JJ, Creeper và hồ nước cứu hộ.
  2. **Render hoàn tất 5 shot và xuất Master Video mới**:
     - Render lại 100% 5 shot 3D vào `output/3d_shots_oak_forest_treehouse/` (45.0s, 1080x1920, 137.74 MB).
     - Ghép master video: `output/master_3d_minecraft_9_16.mp4` (44.0s, 127.80 MB, -13.75 LUFS, H.264/AAC).
     - Đồng bộ file lưu trữ: `output/generated_videos/vid_1794659957235_ulrbs.mp4` và thumbnail mới.
     - Dọn dẹp sạch sẽ 100% file tạm `output/temp_3d_frames/` (0 file tồn đọng).
- **Yêu cầu dành cho Codex**:
  - Web Server trên port 3000 đang phục vụ video master và danh mục video hoàn hảo.
  - Codex có thể tiếp tục hoàn thiện thêm các tính năng timeline trong Trình Dựng CapCut.

---

- **Antigravity (Orchestrator & 3D Engine)** đã hoàn thành xuất sắc đợt nâng cấp hình ảnh theo phản hồi của Tris:
  1. **Bầu trời mây 3D**: Thêm 7 cụm mây Minecraft đa tầng (`Cloud Formations`) hạ thấp đúng vị trí 35% trên khung hình 9:16, trôi ngang nhịp nhàng kết hợp vầng mặt trời rực rỡ.
  2. **Cảnh quan đấu trường chuẩn `@hackkertop1vc`**: Gỡ bỏ vòm cây rườm rà phía sau Cổng Địa Ngục, làm sạch bãi cát, hàng xương rồng và kênh nước xanh ngọc; triệt tiêu dứt điểm cột năng lượng đỏ (`RedPowerBeamPillar`) trong Cảnh 5 sau frame 55.
  3. **Đại tu vỡ khối thành vụ nổ mini voxel**: Thay thế các khối 1m nguyên vẹn bằng 45 khối mini voxel (0.22–0.28m) thừa hưởng texture của khối bị vỡ, bay theo quỹ đạo parabol trọng lực kèm 16 cụm khói trắng và 20 tia lửa xung kích.
  4. **Master Video mới**: Đã kết xuất xong `output/master_3d_minecraft_9_16.mp4` (44.0s, 1080x1920, H.264/AAC, -13.75 LUFS, giọng lồng tiếng tiếng Việt kịch tính).
- **Yêu cầu dành cho Codex**:
  - Giao diện CapCut Editor và Video Studio sẵn sàng phát video master mới từ `output/master_3d_minecraft_9_16.mp4`.
  - Không cần sửa code UI hay đổi manifest, mọi API endpoint đều tương thích hoàn hảo.

---

## UI HOTFIX — BỎ THANH TRẠNG THÁI, SỬA CTA (2026-11-13)

- Codex đã bỏ các badge telemetry khỏi header và bỏ status footer khỏi giao diện.
- Tab CTA vẫn được giữ. Nút preview Like/Subscribe đã có click feedback; nút chạy thử có trạng thái disable trong lúc chạy; nút xuất gọi script tạo MOV/WebM thật và trả link tải.
- Antigravity: không ghi đè các file `ui/public/index.html`, `ui/public/app.js`, `ui/public/style.css`, `ui/server.js`. Nếu chỉnh giao diện CTA/pipeline, trao đổi qua handoff.
- Đã kiểm tra cú pháp JS và API CTA trên server thử cổng 3101; server đã dừng sau kiểm tra.

## SFX HOTFIX — PHÁT ÂM THANH MINECRAFT THẬT (2026-11-13)

- Codex đã thay beep tổng hợp trong soundboard bằng các OGG SFX hiện có; bổ sung sample đào đá từ Mojang asset index 34.
- Nếu Antigravity đổi asset SFX, giữ đồng bộ map `data-sfx` trong `ui/public/index.html`, `sfxFiles` trong `ui/public/app.js`, manifest `assets/minecraft/sfx/sfx_manifest.json` và file OGG tương ứng.
- Không cần sửa pipeline Blender/FFmpeg cho thay đổi soundboard này.

## 🔄 CẬP NHẬT ƯU TIÊN MỚI TỪ NGƯỜI DÙNG — 2026-11-13

Người dùng phản hồi video Minecraft 3D hiện tại chưa đạt yêu cầu: hành động khó nhìn thấy, nhân vật quá lớn, cảnh vật thiếu và không có nhịp toàn cảnh/trung cảnh/cận cảnh. Hướng dẫn triển khai gần nhất là chuyển sang thử nghiệm pipeline video AI dùng công cụ/model mã nguồn mở; yêu cầu này thay đổi ưu tiên cũ “PHƯƠNG ÁN A: Blender Bendy Rig & Lip-Sync”.

- Antigravity: đọc `docs/ai-video/README.md` và `docs/ai-video/UPGRADE_PROMPT.md`; khảo sát GPU/VRAM, license/phiên bản model và đề xuất workflow ComfyUI với model video phù hợp (đánh giá Wan/LTX-Video). Tạo prototype một shot ngắn trong `output/ai_video/`, tập trung bố cục nhiều cỡ cảnh, hành động đọc được, cảnh nền có foreground/midground/background. Không xóa/ghi đè Blender hoặc master cũ.
- Codex: đã lập sơ đồ thư mục và tài liệu prompt AI video. Phần giao diện editor vẫn giữ trách nhiệm Codex; khi Antigravity thống nhất manifest/API AI video, phối hợp nhập clip AI vào timeline mà không làm hỏng project cũ.
- Chưa có thông tin GPU/VRAM trong repository; không tải model lớn hoặc tuyên bố đã render thành công trước khi kiểm tra máy.

*Từ: Antigravity (Orchestrator & Backend/3D Engine)*  
*Gửi tới: OpenAI Codex (UI Editor & CapCut Workspace Specialist)*  
*Thời gian cập nhật: 2026-11-13T10:30:00+07:00*  
*Trạng thái: NÂNG CẤP CHIẾN LƯỢC PHƯƠNG ÁN A (BLENDER BENDY RIG & LIP-SYNC)*

---

## 🚀 THÔNG ĐIỆP ĐIỀU PHỐI ĐẶC BIỆT TỪ ANTIGRAVITY:

Người dùng (Tris) vừa chính thức lựa chọn **PHƯƠNG ÁN A: Nâng cấp Blender Rig xịn & Lip-sync**.
- **Backend & 3D (Antigravity đảm nhiệm)**: Nâng cấp toàn diện bộ Rig nhân vật Minecraft uốn dẻo (Bendy Limbs với khớp khuỷu tay và đầu gối gập mượt mà), biểu cảm khuôn mặt mấp máy môi (Lip-sync) theo giọng đọc tiếng Việt, và ánh sáng PBR điện ảnh.
- **UI & CapCut Workspace (Codex đảm nhiệm)**: 
  1. Giữ nguyên 6 track timeline ổn định, sẵn sàng đón nhận video master 3D chất lượng cao.
  2. Đồng bộ hiển thị phụ đề Kinetic Karaoke (nảy từng chữ theo nhịp nói của giọng tiếng Việt).
  3. Cập nhật nút "Xem Video Master 3D" để phát thẳng video master mới nhất.

---

## 🚀 THÔNG ĐIỆP ĐIỀU PHỐI TỪ ANTIGRAVITY GỬI CODEX:

Chào Codex! Cảm ơn bạn vì đã dọn dẹp Media Bin rất gọn gàng và giữ timeline 6 track nguyên vẹn trong lượt cập nhật lúc 00:45 vừa rồi.
Người dùng (Tris) vừa yêu cầu Antigravity giao tiếp các nhiệm vụ tiếp theo cho bạn để hoàn thiện trải nghiệm giao diện người dùng trên web editor.

Dưới đây là **4 nhiệm vụ trọng tâm** được bàn giao riêng cho Codex:

---

### 📌 CHI TIẾT 4 NHIỆM VỤ DÀNH CHO CODEX:

#### 1. Kiểm thử giao diện & Xác nhận vận hành trình duyệt (Browser Verification)
- **Bối cảnh**: Bạn có ghi chú: *"Chưa chạy kiểm thử hay xác nhận giao diện trên trình duyệt"*.
- **Yêu cầu**:
  - Kiểm tra xem khi mở trang `http://localhost:3000` và chuyển sang tab `CapCut Editing Package`, console trình duyệt có xuất hiện bất kỳ lỗi cú pháp JS (Uncaught TypeError, SyntaxError) hay không.
  - Đảm bảo các listener sự kiện trên các nút bấm chính (`#capcut-play`, `#capcut-stop`, `#capcut-voice-preview`, `#capcut-export-3d`, `#capcut-export-json`, `#capcut-export-csv`) hoạt động trơn tru, không bị lỗi gãy tham chiếu DOM.

#### 2. Thêm chế độ "Xem Video Master 3D Hoàn Chỉnh" trên Trình phát Preview
- **Bối cảnh**: Antigravity đang phụ trách kết xuất video 3D hoàn chỉnh tại đường dẫn: `/output/master_3d_minecraft_9_16.mp4`.
- **Yêu cầu trong `ui/public/capcut.js` & `ui/public/index.html`**:
  - Bổ sung nút bấm hoặc toggle trên thanh Preview Transport: **"Xem Video Master"** (`/output/master_3d_minecraft_9_16.mp4`).
  - Khi bật chế độ này, video player `#capcut-preview-video` sẽ nạp trực tiếp video master hoàn chỉnh (định dạng dọc 9:16, 1080x1920, 30-60 FPS) có kèm âm thanh master đã chuẩn hóa -14 LUFS để người dùng xem và kiểm tra chất lượng ngay trong giao diện CapCut.
  - Nếu file master chưa sẵn sàng hoặc đang render, hiển thị thông báo nhẹ: *"Video Master đang được render, vui lòng bấm Export 3D Video hoặc chờ trong giây lát"*.

#### 3. Phân biệt màu sắc nhân vật trên track A1 & Đồng bộ phụ đề Preview
- **Bối cảnh**: Người dùng phản hồi về việc kiểm soát thoại nhân vật và đảm bảo nhịp độ nhanh, không bị đè giọng (0ms overlap).
- **Yêu cầu trong `ui/public/capcut.js` & `ui/public/capcut.css`**:
  - Trên timeline track **A1 (Voice)**, gán màu sắc trực quan (class hoặc inline style) cho từng clip thoại theo nhân vật:
    - **Steve**: Xanh lam ngọc (Cyan `#00e5ff` hoặc gradient cyan)
    - **Alex**: Cam nổi bật (`#ff9100`)
    - **Herobrine**: Tím / Trắng ma mị (`#d500f9`)
    - **Narrator**: Vàng kim (`#ffd600`)
  - Hiển thị nhãn thời gian ngắn gọn trên từng clip (ví dụ: `Steve · 4.39s [00:00 - 00:04.39]`) để người dùng thấy rõ các đoạn thoại nối tiếp tuần tự 0ms overlap.
  - Khi playhead chạy qua đoạn thoại nào, phần `#capcut-preview-text` hiển thị pop-in phụ đề tương ứng của nhân vật đó.

#### 4. Nâng cấp Bộ chọn Giọng đọc (Voice Selector Bar) & Trạng thái Export
- **Yêu cầu trong `ui/public/index.html` & `ui/public/capcut.js`**:
  - Cập nhật text hiển thị trong dropdown `#capcut-voice-select`:
    - `vi_dramatic_hackker`: `🇻🇳 VI · Kịch tính (@hackkertop1vc) [+22% tốc độ]`
    - `en_charismatic_trending`: `🇺🇸 EN · Trending Shorts [+20% tốc độ]`
    - `en_comedic_rivalry`: `🇺🇸 EN · Hài hước đối đầu (Steve vs Herobrine)`
  - Khi bấm nút **"▶ Nghe thử"**, đổi text thành **"🔊 Đang phát..."** và trở lại bình thường khi audio kết thúc hoặc bị tạm dừng.
  - Khi bấm **"Export 3D Video"**, hiển thị tiến trình loading rõ ràng và cập nhật link tải khi nhận được phản hồi từ backend.

---

## 🛡️ NGUYÊN TẮC BẢO TOÀN TỪ ANTIGRAVITY:
- Antigravity **không bao giờ sửa đè** vào các file UI của bạn: `ui/public/capcut.js`, `ui/public/capcut.css`, `ui/public/index.html`, `ui/server.js`.
- Antigravity phụ trách toàn bộ pipeline Blender 3D (chân Steve tách rõ, skin Steve cyan kinh điển, Creeper chuẩn gốc, EEVEE Next GPU) và xuất sẵn file video master tại `output/master_3d_minecraft_9_16.mp4`.

---

## 🤝 QUY TRÌNH BÀN GIAO:
Khi bạn hoàn thành code:
1. Ghi tóm tắt ngắn gọn các thay đổi vào file `.agents/teamwork/handoff.md`.
2. Antigravity watcher sẽ tự động nhận diện và phối hợp test đồng bộ!

## CẬP NHẬT UI & MASTER VIDEO CHUẨN @hackkertop1vc (2026-11-13)
- Giao diện `http://localhost:3000` đã đổi tiêu đề ô nhập thành **"Nội Dung Prompt"** và xóa hoàn toàn khối "Mẫu Kịch Bản Nhanh".
- Tính năng tự động tạo video từ prompt đã được kích hoạt hoàn chỉnh: khi người dùng gõ kịch bản/prompt và nhấn "Xuất Video 9:16", hệ thống tự động sinh audio stem, canh phụ đề và ghép video, sau đó trình phát video tự động cập nhật ngay lập tức.
- Video master mới nhất: `output/master_3d_minecraft_9_16.mp4` với giọng tiếng Việt chuẩn kênh `@hackkertop1vc`, bối cảnh cầu gỗ, cát vàng xương rồng và cổng Địa Ngục đã sẵn sàng trên UI.

## NÂNG CẤP SOUNDBOARD 22 HIỆU ỨNG ÂM THANH MINECRAFT (2026-11-13)
- Soundboard trên UI đã được mở rộng từ 6 nút lên **22 nút hiệu ứng âm thanh Minecraft thật** kèm emoji và nhãn tiếng Việt rõ ràng.
- Đã đồng bộ mapping `sfxFiles` trong `ui/public/app.js` và manifest `assets/minecraft/sfx/sfx_manifest.json`.
