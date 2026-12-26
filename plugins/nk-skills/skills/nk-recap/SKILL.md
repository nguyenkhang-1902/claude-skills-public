---
name: nk-recap
description: "Tóm tắt toàn bộ công việc đã làm trong cả session thành đúng 1 câu / 1 dòng tiếng Việt, không mở đầu, không markdown. Dùng khi người dùng nói \"tóm tắt session\", \"session này làm gì\", \"recap\", \"tóm 1 dòng\", \"tóm 1 câu\", \"nãy giờ làm được gì\", hoặc cần 1 dòng để ghi TIEN_DO / tên session / báo cáo nhanh."
metadata:
  author: "Nguyễn Khang"
---

# /nk-recap — Tóm tắt cả session trong 1 dòng

Trả về **đúng 1 dòng**. Không tiêu đề, không "Tóm tắt:", không bullet, không giải thích thêm.

## Khuôn
`<Kết quả chính đã đạt>; <việc quan trọng thứ 2 nếu có> (còn dở: <...>).`

- **≤ ~200 ký tự (~30 từ)**, tiếng Việt, thì quá khứ, mở bằng động từ (`Đã…`, `Viết…`, `Sửa…`). Giữ nguyên thuật ngữ tiếng Anh (commit, embedding, skill…).
- Lấy **kết quả**, bỏ quá trình: không kể "đã thử A rồi B".
- Nhiều việc rời nhau → gộp bằng `;`, ưu tiên việc người dùng quan tâm nhất, bỏ chi tiết vụn.

## Trung thực
- Phân biệt **đã viết** với **đã chạy/kiểm chứng**. Chưa chạy thử → thêm `(chưa chạy thử)`.
- Còn việc dở/chờ quyết định → thêm `(còn dở: …)`; không để người đọc tưởng đã xong.
- Chỉ nói điều có trong hội thoại. Phần đầu session đã bị nén mà không chắc → ghi `(phần đầu session chưa rõ)`.

## Cách làm
Không gọi công cụ, không ghi file — chỉ dựa vào hội thoại. Chỉ khi ngữ cảnh bị nén và không đủ căn cứ mới chạy 1 lần `git log --oneline -10` để đối chiếu.

Ví dụ: `Vendor 3 skill (archify, planning-with-files, caveman) vào repo, dọn gói cài thừa và gỡ nhãn công ty khỏi docs; push xong (còn dở: GitHub connector lỗi OAuth).`
