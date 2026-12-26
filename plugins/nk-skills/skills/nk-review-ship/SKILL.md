---
name: nk-review-ship
description: "Orchestrator \"gọi 1 lần\" cho SOÁT + PHÁT HÀNH — tự điều phối: review 2 trục riêng biệt (code-review cho đúng-sai, simplify cho gọn-đẹp) → rà bảo mật → commit + rebase + push an toàn (không force). Dùng khi đã code xong và muốn soát kỹ rồi đưa lên/phát hành theo đúng kỷ luật, thay vì gọi lẻ từng bước."
metadata:
  author: "Nguyễn Khang"
---

# /nk-review-ship — Orchestrator soát & phát hành

Điều phối các bước cuối trước khi đưa code lên. Trọng tâm: **soát 2 trục riêng** + **bảo mật** + **push an toàn**.

## Bước 1 — Review trục ĐÚNG-SAI
→ **`/code-review`**: correctness, bug, edge case, xử lý lỗi. Sửa các phát hiện trước khi đi tiếp.

## Bước 2 — Review trục GỌN-ĐẸP
→ **`/simplify`** + **`write-less`**: reuse, đơn giản hoá, hiệu quả, đúng "altitude" + soi bẫy over-engineer (component/dep/trừu-tượng-hoá thừa). Đây là **lượt riêng**, không gộp với Bước 1.

## Bước 3 — Rà bảo mật
- App có đăng nhập, phân quyền → rà đủ: secret chỉ ở env · enforce server · deny-by-default/fail-closed · IDOR · sanitize HTML · chống leo thang quyền.
- App thường → rà secret lộ, injection, input chưa validate. (Nếu đã cài `security-scan`/`ck-security` thì dùng.)

## Bước 4 — Commit & Push an toàn
→ **`git-sync-helper`**: quét secret → commit → **rebase trước** → push thường (**không force**) → **hỏi trước khi push**.

## Tóm tắt chuỗi
`/code-review → /simplify → rà bảo mật → git-sync-helper`

> Nếu `/simplify` sửa code → chạy lại test trước khi push.
