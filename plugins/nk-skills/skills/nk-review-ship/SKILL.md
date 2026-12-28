---
name: nk-review-ship
description: "Orchestrator \"gọi 1 lần\" cho SOÁT + PHÁT HÀNH — tự điều phối: review 2 trục riêng biệt (code-review cho đúng-sai, simplify cho gọn-đẹp) → rà bảo mật → soát sẵn sàng production → commit + rebase + push an toàn (không force). Dùng khi đã code xong và muốn soát kỹ rồi đưa lên/phát hành theo đúng kỷ luật, hoặc khi hỏi \"đưa lên prod được chưa\", \"lên thật thì hỏng gì\"."
metadata:
  author: "Nguyễn Khang"
---

# /nk-review-ship — Orchestrator soát & phát hành

Điều phối các bước cuối trước khi đưa code lên. Trọng tâm: **soát 2 trục riêng** + **bảo mật** + **sẵn sàng production** + **push an toàn**.

## Bước 1 — Review trục ĐÚNG-SAI
→ **`/code-review`**: correctness, bug, edge case, xử lý lỗi. Sửa các phát hiện trước khi đi tiếp.

## Bước 2 — Review trục GỌN-ĐẸP
→ **`/simplify`** (kèm `ponytail:ponytail-review` nếu đã cài): reuse, đơn giản hoá, hiệu quả, đúng "altitude" + soi bẫy over-engineer (component/dep/trừu-tượng-hoá thừa). Đây là **lượt riêng**, không gộp với Bước 1.

## Bước 3 — Rà bảo mật
- App có đăng nhập, phân quyền → rà đủ: secret chỉ ở env · enforce server · deny-by-default/fail-closed · IDOR · sanitize HTML · chống leo thang quyền.
- App thường → rà secret lộ, injection, input chưa validate. Dùng `/security-review`.
- Có đăng nhập, dữ liệu cá nhân, tiền, hoặc app có LLM → gọi **`nk-security`** để soi cả hệ thống, không chỉ phần vừa đổi.

## Bước 4 — Sẵn sàng lên production?
Chỉ làm khi thay đổi này sẽ chạy cho người dùng thật. Trả lời từng câu **kèm bằng chứng** (file, lệnh đã chạy). Không có bằng chứng thì ghi "chưa biết", không ghi "ổn".

| Mảng | Câu phải trả lời được |
|---|---|
| **Dữ liệu** | Migration chạy thử trên bản sao chưa? Hỏng giữa chừng thì cứu bằng gì? Đã thử khôi phục backup chưa? |
| **Gọi lặp** | Webhook, job, nút bấm chạy 2 lần có bị trừ tiền hay tạo bản ghi 2 lần không? |
| **Vận hành** | Cài từ máy sạch theo tài liệu có lên không? Thiếu biến môi trường thì có báo lỗi ngay không? Có health check không? |
| **Đường lùi** | Quay về bản cũ bằng lệnh nào, mất bao lâu, ai làm? |
| **Người dùng** | Luồng chính đã chạy thử từ đầu tới cuối chưa? Lúc lỗi người dùng thấy gì? |

**Chặn phát hành** nếu: dữ liệu nhạy cảm thiếu kiểm quyền · secret lọt vào code hoặc log · thanh toán chạy 2 lần được · migration không có cách cứu · bản có ảnh hưởng lớn mà không có đường lùi. CI xanh **không** có nghĩa là sẵn sàng.

Kết luận một câu: **lên được / lên nhóm nhỏ trước / chưa được**, kèm việc cần sửa đầu tiên và phần chưa kiểm được.

> Chắt lọc từ `production-audit` của [Affaan Mustafa, ECC](https://github.com/affaan-m/ECC), MIT. Bản gốc: [production-audit](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/production-audit/SKILL.md).

## Bước 5 — Commit & Push an toàn
→ **`git-sync-helper`**: quét secret → commit → **rebase trước** → push thường (**không force**) → **hỏi trước khi push**.

## Tóm tắt chuỗi
`/code-review → /simplify → rà bảo mật → soát production → git-sync-helper`

> Nếu `/simplify` sửa code → chạy lại test trước khi push.
