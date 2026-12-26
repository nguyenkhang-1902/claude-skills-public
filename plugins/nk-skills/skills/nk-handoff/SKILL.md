---
name: nk-handoff
description: "Kết thúc sớm một session mà KHÔNG xóa/đóng session — viết báo cáo bàn giao thành 1 file .md (mục tiêu, đã làm, đang dở, đã thử-thất-bại, file đã đụng, việc tiếp theo, ranh giới) kèm sẵn 1 prompt để dán vào session khác nắm bắt và làm tiếp đúng chỗ. Dùng khi người dùng nói \"kết thúc sớm\", \"dừng ở đây\", \"bàn giao session\", \"viết báo cáo công việc đã làm\", \"handoff\", \"sang session mới làm tiếp\", \"lưu lại tiến độ để mai làm tiếp\". Chỉ chạy khi người dùng yêu cầu rõ."
metadata:
  author: "Nguyễn Khang"
---

# /nk-handoff — Bàn giao session (không xóa session)

Mục tiêu: session khác đọc 1 file + dán 1 prompt là **làm tiếp đúng chỗ**, không phải hỏi lại, không lặp lại hướng đã hỏng. Session hiện tại **giữ nguyên**.

> [!IMPORTANT]
> **Tuyệt đối không** `/clear`, xóa, archive hay đóng session (kể cả qua công cụ quản lý session). Skill này chỉ: đọc → ghi 1 file → in 1 prompt.

## Bước 1 — Thu thập bằng chứng (chỉ đọc)
Không viết theo trí nhớ. Lấy sự thật từ:
- `git rev-parse --show-toplevel` · `git status -sb` · `git log --oneline -15` · `git diff --stat` (không phải repo git → bỏ qua, dựa vào hội thoại).
- Nếu có: `task_plan.md` / `progress.md` / `findings.md` (planning-with-files) hoặc `TIEN_DO.md` → đọc và gộp vào, không chép nguyên.
- Hội thoại: quyết định đã chốt, thứ đã thử mà hỏng, câu hỏi còn treo.

## Bước 2 — Ghi file
Đường dẫn: `<gốc git hoặc cwd>/HANDOFF-YYYYMMDD-HHMM.md` (lấy giờ bằng `date +%Y%m%d-%H%M`). Khuôn:

```markdown
# 📦 HANDOFF — <tên việc ngắn> (<YYYY-MM-DD HH:MM>)
> Thư mục làm việc: `<đường dẫn tuyệt đối>` · Nhánh: `<branch>` · Commit cuối: `<hash>`

## 🎯 Mục tiêu
<1–3 dòng: đang cố đạt điều gì, vì sao>

## ✅ Đã xong (có bằng chứng)
- <việc> — <commit hash / file / output đã chạy>

## 🚧 Đang dở
- <việc> — dừng ở đâu, còn thiếu gì

## 🐛 Đã thử nhưng KHÔNG được (đừng lặp lại)
- <cách thử> → <vì sao hỏng>

## ⏸️ Chờ người quyết định
- <câu hỏi / lựa chọn> (khuyến nghị: <...>)

## 📁 File đã đụng
- `<path>` — <đổi gì>  (đánh dấu: đã commit / chưa commit / chưa push)

## 🔒 Không được tự làm
<ranh giới còn hiệu lực: vd không push khi chưa hỏi, không xóa hàng loạt, không đụng prod…>

## ▶️ Việc tiếp theo (theo thứ tự)
1. <bước cụ thể đầu tiên>

## ⚠️ Chưa xác minh / giả định
- <thứ chưa chạy thử, chưa chắc> (không có thì ghi "không có")

## 🧪 Cách kiểm tra trạng thái nhanh
`<lệnh chạy test / xem trạng thái>`
```

Quy tắc viết:
1. Mỗi mục "đã xong" **phải** kèm bằng chứng. Không có bằng chứng → chuyển xuống "Chưa xác minh".
2. **Không ghi secret**: không dán nội dung `.env`, token, mật khẩu, khóa — chỉ tên biến. Soát lại file trước khi lưu.
3. Chỗ không biết → ghi `chưa rõ`, không bịa. Ngắn gọn (≲ 120 dòng), bullet, không kể lại hội thoại.
4. **Không stage/commit** file handoff. Chạy `git check-ignore -q <file>`; nếu chưa bị ignore → báo người dùng, đề xuất thêm `HANDOFF-*.md` vào `.gitignore` (hỏi trước, không tự sửa).

## Bước 3 — In kết quả cho người dùng
Chỉ gồm: đường dẫn file + prompt dưới đây (đã thay đường dẫn tuyệt đối thật) + 1 dòng "Session này vẫn còn nguyên".

```
Đọc <đường-dẫn-tuyệt-đối-HANDOFF>. Đây là bàn giao từ một session trước.
1) Đọc hết file, rồi tự xác minh trạng thái thật bằng git status / git log — đừng tin mô tả mù quáng; lệch thì báo.
2) Nói lại ≤ 5 dòng: mục tiêu, đã xong gì, đang dở gì, bước kế tiếp. Chờ tôi xác nhận rồi mới làm.
3) Giữ các ranh giới ở mục "Không được tự làm"; không lặp lại hướng ở mục "Đã thử nhưng KHÔNG được".
```

Đồng thời chép đúng prompt này vào cuối file handoff (mục `## 📋 Prompt cho session tiếp theo`) để không mất.
