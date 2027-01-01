---
name: nk-fix
description: "Orchestrator \"gọi 1 lần\" cho SỬA BUG có kỷ luật — tự điều phối: debug hệ thống (tái hiện → cô lập → chẩn đoán căn nguyên, không đoán bừa) → viết test đỏ tái hiện lỗi rồi sửa cho xanh (TDD) → review → commit/push an toàn. Dùng khi gặp bug, test fail, hành vi sai bất thường và muốn đi trọn quy trình sửa chuẩn thay vì vá vội. Chứng minh đã hết lỗi bằng output thật trước khi coi là xong."
metadata:
  author: "Nguyễn Khang"
---

# /nk-fix — Orchestrator sửa bug (có kỷ luật)

Điều phối chuỗi skill để **sửa đúng căn nguyên**, không vá triệu chứng. Nguyên tắc: *tái hiện được → sửa → chứng minh đã hết bằng output thật* (Definition of Done cho bug).

## Bước 1 — Debug hệ thống (KHÔNG đoán)
→ Gọi **`superpowers:systematic-debugging`**. Tái hiện lỗi → cô lập vùng nghi ngờ → tìm **căn nguyên** trước khi đề xuất fix. Không sửa khi chưa hiểu vì sao hỏng.

> **Bug lúc có lúc không, hoặc chạy chậm dần:** trước khi đoán nguyên nhân, dựng **một lệnh** tái hiện đúng triệu chứng trong vài giây.
> - Lỗi chập chờn: chạy lặp nhiều lần, cố định thời gian và số ngẫu nhiên để tỷ lệ gặp lỗi đủ cao.
> - Lỗi hiệu năng: đo mốc ban đầu, mỗi lần chỉ đổi một thứ rồi đo lại.
> - Sau đó cắt dần dữ liệu và bước, tới khi bỏ thêm gì nữa là hết lỗi.
>
> *(Ý từ `diagnosing-bugs` của [Matt Pocock](https://github.com/mattpocock/skills), MIT.)*

## Bước 2 — TDD: test đỏ trước, sửa cho xanh
→ Gọi **`superpowers:test-driven-development`**. Viết 1 test **tái hiện đúng bug** (đỏ) → sửa code tối thiểu để xanh → giữ test đó làm hàng rào chống tái phát.

## Bước 3 — Review
→ **`/code-review`**: soi fix có gây hồi quy / bỏ sót edge case không. (Fix nhỏ vẫn nên soi — bug thường ẩn ở rìa.)

## Bước 4 — Commit & Push
→ Mất công mới tìm ra nguyên nhân → **`nk-memory`** (Phần 3) để ghi 1 dòng bài học.
→ **`git-sync-helper`**: commit (`fix: ...` — Conventional Commits) → rebase → **test trên bản gộp và soát chéo** theo `nk-review-ship` Bước 6–8 → **hỏi trước khi push**.

## Tóm tắt chuỗi
`systematic-debugging → test-driven-development → /code-review → commit → test bản gộp + soát chéo → push`
