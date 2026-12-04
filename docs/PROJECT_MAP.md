# Sơ đồ thư mục dự án

Dự án giữ nguyên các đường dẫn mã nguồn hiện tại để không làm hỏng lệnh chạy và liên kết tài nguyên. Tài liệu mới được gom theo mục đích trong `docs/`.

| Thư mục | Nội dung |
|---|---|
| `ui/` | Web editor, giao diện timeline, server API và agent hỗ trợ UI (Codex) |
| `scripts/` | Script điều phối, âm thanh, scraper, CTA; `scripts/blender/` là pipeline Blender (Antigravity) |
| `skills/` | Hướng dẫn và quy trình tạo nội dung |
| `assets/` | Tài nguyên nguồn: hình, âm thanh, font, dữ liệu benchmark |
| `references/` | Tư liệu và prompt tham khảo hiện có |
| `output/` | Video render, manifest, project editor và kết quả sinh ra; không dùng làm nơi chứa mã nguồn |
| `docs/ai-video/` | Định hướng chuyển sang quy trình tạo video AI, prompt nâng cấp và checklist chất lượng |
| `docs/superpowers/` | Spec và kế hoạch kỹ thuật đã có |
| `.agents/teamwork/` | Điều phối và bàn giao giữa Codex với Antigravity |

## Quy ước đầu ra AI video

Khi pipeline AI video được triển khai, đặt dữ liệu theo cấu trúc sau (tạo các thư mục khi cần):

```text
output/ai_video/
  projects/<project-id>/
    brief.json
    storyboard.json
    prompts/
    references/
    clips/
    audio/
    renders/
    qc/
```

Giữ shot clip, âm thanh, manifest và render master riêng nhau. Không ghi đè `output/3d_shots/` hoặc master hiện tại trong khi thử pipeline mới; so sánh bằng project/manifest riêng trước khi thay đổi mặc định.

## Quy ước tài liệu

- Định hướng, kiến trúc và prompt AI video: `docs/ai-video/`.
- Đánh giá chất lượng biên tập: `docs/EDITORIAL_ASSESSMENT_REPORT.md`.
- Spec/kế hoạch tính năng: `docs/superpowers/specs/` và `docs/superpowers/plans/`.
- Prompt tham khảo cũ tiếp tục ở `references/` cho tới khi đường dẫn được cập nhật có kiểm soát.
