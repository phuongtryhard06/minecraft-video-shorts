# Chuyển quy trình sang AI video

## Mục tiêu

Thay đầu ra hoạt hình Minecraft 3D render cứng bằng video AI có cảnh nền giàu chi tiết, hành động dễ đọc và khung hình có thay đổi cỡ cảnh. Giữ timeline, thoại, phụ đề, nhạc và khả năng xuất video của editor hiện tại.

## Hướng kỹ thuật đề xuất

- Dùng **ComfyUI** làm giao diện chạy workflow local, có thể lưu workflow dạng JSON và gọi từ pipeline.
- Đánh giá các model video mã nguồn mở hiện hành như **Wan** và **LTX-Video**. Chốt model theo GPU/VRAM thực tế, giấy phép của đúng phiên bản checkpoint, chất lượng chuyển động và thời gian render; không giả định mọi model có cùng giấy phép hoặc chạy được trên mọi GPU.
- Dùng text-to-image hoặc keyframe ảnh tham chiếu để khóa nhân vật, trang phục, bảng màu và địa điểm. Sinh từng shot ngắn bằng image-to-video/reference-to-video để tăng tính nhất quán, sau đó ghép shot bằng pipeline hiện có.
- Giữ thoại, phụ đề, nhạc và SFX ở các track riêng. Không yêu cầu model vẽ chữ hay phụ đề vào khung hình.
- Duy trì Blender như công cụ phụ để tạo storyboard, proxy/blocking hoặc reference image nếu hữu ích; không dùng render Minecraft 3D làm phương án video mặc định.

## Cấu trúc đầu ra mới

Xem [sơ đồ dự án](../PROJECT_MAP.md). Bản thử nghiệm phải nằm trong `output/ai_video/projects/<project-id>/`, có prompt, workflow, model/version, seed, manifest và kết quả QC để có thể tái tạo.

## Tài liệu trong mục này

- [Prompt nâng cấp và tiêu chí nghiệm thu](UPGRADE_PROMPT.md)

## Tài liệu tham khảo chính thức

- [ComfyUI](https://github.com/Comfy-Org/ComfyUI)
- [Wan 2.1](https://github.com/Wan-Video/Wan2.1)
- [LTX-Video](https://github.com/Lightricks/LTX-Video)

Model và workflow thay đổi nhanh; kiểm tra trang phát hành, license checkpoint, yêu cầu VRAM và cách dùng mới nhất trước khi khóa lựa chọn.
