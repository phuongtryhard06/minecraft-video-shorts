# Prompt nâng cấp pipeline video AI

Gửi nguyên văn phần trong khung cho Antigravity/agent triển khai pipeline.

```text
Bạn là kỹ sư pipeline video AI và đạo diễn hình ảnh cho dự án Minecraft Video Shorts. Hãy nâng cấp dự án từ hoạt hình Minecraft 3D render bằng Blender thành pipeline tạo video AI ưu tiên mã nguồn mở, có kiểm soát khung hình, hành động, cảnh nền và tính nhất quán nhân vật.

VẤN ĐỀ ĐANG CẦN GIẢI QUYẾT
- Video Blender hiện tại trông cứng/xấu; hành động được mô tả nhưng khó nhận ra trong hình.
- Nhân vật thường chiếm gần hết khung hình, khiến cảnh vật không xuất hiện.
- Thiếu thay đổi cỡ cảnh và khoảng cách camera: toàn cảnh, trung cảnh, cận cảnh.
- Người dùng muốn tận dụng công cụ hiện đại và thư viện/model mã nguồn mở để tạo video AI.

NGUYÊN TẮC TRIỂN KHAI
1. Khảo sát repository và GPU/VRAM trước. Đề xuất ComfyUI làm workflow runner; đánh giá Wan và LTX-Video hoặc model mã nguồn mở phù hợp hơn tại thời điểm triển khai. Kiểm tra license riêng của code, model weights và node/custom nodes; ghi lại nguồn, phiên bản, commit, checksum, license, VRAM tối thiểu/khuyến nghị và hạn chế thương mại. Không tải model nặng hoặc cài phụ thuộc lớn trước khi có kế hoạch dung lượng và khả năng chạy.
2. Tạo nhánh pipeline AI video độc lập có thể tái tạo. Không xóa hay ghi đè các file Blender, video master, output 3D hay quy trình đang có. Dùng output/ai_video/projects/<project-id>/ cho brief, storyboard, workflow, prompt, reference, clip, audio, render và QC.
3. Tích hợp từng phần qua manifest/API rõ ràng; giữ tương thích với UI timeline và các track V1 video, V2 overlay, A1 voice, A2 BGM, A3 SFX, T1 subtitles. Khi clip AI chưa sẵn sàng, UI phải báo trạng thái cụ thể thay vì tạo đường dẫn giả.
4. Tạo ảnh tham chiếu nhân vật và môi trường trước khi sinh clip. Dùng image-to-video/reference-to-video, keyframe đầu/cuối, seed và conditioning có sẵn để giữ nhận diện, trang phục, màu sắc và vị trí tương đối. Ghi rõ khi tính năng nào phụ thuộc model hoặc node bổ sung.
5. Sinh theo shot ngắn, thường 3–6 giây/shot tùy model và khả năng giữ chuyển động. Dùng shot-specific prompt, sau đó ghép hậu kỳ; không ép model dựng toàn bộ câu chuyện dài trong một lần.
6. Tách âm thanh và chữ khỏi video sinh: thoại/TTS, nhạc, SFX, phụ đề được giữ trên track editor. Chỉ dùng âm thanh sinh bởi model nếu tùy chọn riêng và có thể tắt.

YÊU CẦU ĐẠO DIỄN CHO MỌI SHOT
- Mỗi shot phải có: mục đích kể chuyện, thời lượng, nhân vật, hành động quan sát được, môi trường, cỡ cảnh, góc máy, chuyển động camera, ánh sáng, điểm nét và điều kiện nối shot.
- Luôn mô tả không gian cụ thể ở foreground, midground, background. Cảnh vật phải nhìn thấy và nhận ra được (ví dụ: làng, nhà, rừng, hang, đường chân trời, vật thể tạo chiều sâu), không dùng phông trống trừ khi kịch bản yêu cầu.
- Quy định rõ tỷ lệ nhân vật trong khung: toàn cảnh khoảng 15–30% chiều cao khung; trung cảnh khoảng 35–60%; cận cảnh chỉ dùng có chủ ý. Đây là mục tiêu bố cục, không phải bảo đảm hình học của model; kiểm tra kết quả và sinh lại nếu chủ thể lấn khung.
- Storyboard phải đổi nhịp cỡ cảnh: establishing wide → medium action → close-up cảm xúc/đạo cụ → wide hoặc medium xác nhận kết quả. Không để toàn bộ video ở một khoảng cách.
- Mỗi hành động ghi theo mốc thời gian và kết quả nhìn thấy được, ví dụ: “0–1s Steve đứng yên nhìn cánh cửa; 1–2s đưa tay nắm tay cầm; 2–3s kéo cửa mở, bụi rơi; 3–4s lùi lại khi Creeper xuất hiện ở hậu cảnh.” Tránh chỉ ghi cảm xúc trừu tượng như “hoảng loạn” mà không mô tả cử chỉ.
- Nhân vật phải tương tác với vật thể và mặt đất: điểm chạm, hướng nhìn, hướng di chuyển, phản ứng môi trường. Chừa khoảng trống quanh tay/chân và hướng chuyển động; tránh che hành động bằng góc máy hoặc nhân vật khác.
- Chuyển động camera có chủ đích, mỗi shot ưu tiên một chuyển động chính (locked, pan, tilt, dolly, tracking hoặc handheld nhẹ). Tránh vừa zoom mạnh vừa xoay vừa đổi tiêu cự.
- Dùng hình ảnh/khung đầu và cuối của shot hoặc reference nhân vật để duy trì continuity. Ghi hướng màn hình, vị trí nhân vật và hướng nhìn giữa hai shot kế tiếp.
- Không nhúng subtitle, logo, chữ UI hoặc chữ thoại vào video. Chừa safe zone cho caption của editor.

ĐẦU RA BẮT BUỘC
A. Báo cáo khảo sát ngắn: cấu trúc hiện tại, phần có thể tái sử dụng, giới hạn máy/GPU và 1 lựa chọn model chính + 1 lựa chọn dự phòng kèm nguồn/license.
B. Sơ đồ kiến trúc pipeline và luồng dữ liệu từ kịch bản → storyboard → reference → sinh từng shot → QC → manifest → editor → master.
C. Lược đồ JSON manifest có tối thiểu: project_id, shot_id, duration, aspect_ratio, prompt, negative_prompt (nếu model hỗ trợ), model, model_version, workflow, seed, reference_assets, output_path, status, error, qc.
D. Một workflow thử nghiệm nhỏ chỉ sinh một shot mẫu 3–6 giây, độ phân giải thử nghiệm phù hợp VRAM, có thể chạy lại bằng seed. Không kích hoạt batch lớn mặc định.
E. QC tự động và checklist xem bằng mắt: chủ thể không bị crop; kích thước nhân vật đúng cỡ cảnh; cảnh nền hiện rõ; hành động bắt đầu và kết thúc dễ nhận ra; không méo/mọc thêm tay chân; không nhảy vị trí; đúng tỷ lệ dọc 9:16; caption-safe zone trống; âm thanh/overlay không bị bake vào clip.
F. Tóm tắt file thay đổi, lệnh chạy, cách tải model an toàn, dung lượng cần thiết, lỗi thường gặp, kết quả shot thử và các giới hạn còn lại. Cập nhật .agents/teamwork/handoff.md và DISPATCH.md theo quy ước dự án.

TIÊU CHÍ CHẤP NHẬN
- Có thể dựng và chạy workflow mẫu theo hướng dẫn, hoặc nếu phần cứng không đủ thì phải hoàn tất tài liệu/manifest/mock integration và ghi rõ điều kiện phần cứng còn thiếu; không tuyên bố render thành công khi chưa chạy.
- Ít nhất 4 shot trong storyboard mẫu có thay đổi wide/medium/close hợp lý; mỗi shot có blocking theo thời gian và bối cảnh foreground/midground/background.
- Manifest phản ánh đúng trạng thái sinh thật và đường dẫn thật.
- Có thể chọn clip AI trong editor mà không phá project/clip cũ.
- Có hướng dẫn tái tạo và bảng license/model rõ ràng.

Trước khi sửa code, hãy trình bày khảo sát phần cứng/model và kế hoạch file cụ thể. Sau đó triển khai theo từng mốc nhỏ, ưu tiên prototype một shot và QC trước khi mở rộng.
```

## Mẫu storyboard

| Shot | Cỡ cảnh | Nhân vật trong khung | Hành động nhìn thấy được | Foreground | Midground | Background | Camera |
|---|---|---|---|---|---|---|---|
| 01 | Toàn cảnh | Nhân vật chính 15–25% chiều cao khung | Đi vào địa điểm, dừng khi nghe tiếng động | Cỏ/đá làm lớp chiều sâu | Nhân vật và lối đi | Nhà/cây/đường chân trời | Dolly tiến nhẹ |
| 02 | Trung cảnh | Nhân vật 40–55% | Quay đầu, giơ tay ra hiệu, lùi một bước | Vật thể tiền cảnh lệch khung | Nhân vật và đạo cụ | Cửa/địa hình vẫn nhận ra | Pan ngắn theo động tác |
| 03 | Cận cảnh có chủ ý | Mặt hoặc đạo cụ, không cắt mất hành động cần thiết | Mắt mở lớn, tay siết đạo cụ | Mờ nhẹ | Chủ thể nét | Bokeh nhưng giữ màu/địa điểm | Máy khóa |
| 04 | Toàn/trung cảnh | Cả nhân vật và mối nguy cùng đọc được | Nhân vật né sang bên; vật thể tiến qua vị trí cũ | Có vật tạo chiều sâu | Hành động chính | Môi trường xác nhận hậu quả | Tracking ngang |
