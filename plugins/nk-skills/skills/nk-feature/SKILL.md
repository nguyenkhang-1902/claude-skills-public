---
name: nk-feature
description: "Orchestrator \"gọi 1 lần\" cho làm TÍNH NĂNG MỚI end-to-end — tự điều phối chuỗi skill theo đúng thứ tự vòng đời: hiểu đúng (nk-think) → spec/plan (nk-project-conventions) → build từng task → làm gọn (simplify) → thiết kế & chạy test trên code đã gọn → review đúng-sai (code-review) → commit/push an toàn. Dùng khi bắt đầu một tính năng/chức năng mới nhiều bước và muốn đi trọn quy trình chuẩn thay vì tự nhớ gọi lẻ từng skill."
metadata:
  author: "Nguyễn Khang"
---

# /nk-feature — Orchestrator làm tính năng mới (end-to-end)

Skill này **điều phối** (gọi lần lượt các skill khác), không tự viết code bừa. Mỗi bước là một **checkpoint** — chỉ sang bước sau khi bước trước đạt. Mô hình: *hiểu đúng trước khi code* (spec-driven).

## Bước 0 — Chọn nhánh (on-ramp)
- Việc **gọn trong 1 session**, rõ ràng, ít rủi ro → **bỏ spec**, nhảy thẳng Bước 3 (build) rồi Bước 4-7.
- Việc **nhiều bước / mơ hồ / nhiều rủi ro** → đi full từ Bước 1.

## Bước 1 — Hiểu đúng yêu cầu
→ Gọi **`nk-think`**. Mài ý tưởng theo "biên" (chỉ hỏi câu đã đủ tiên quyết, kèm đáp án đề xuất). **Không code khi chưa chốt thiết kế.**

## Bước 2 — Spec / Plan / Tasks
→ Gọi **`nk-project-conventions`**. Viết spec ("làm cái gì") → plan → tasks có thứ tự (ticket A chặn B). Chốt phạm vi.

## Bước 3 — Thi công (từng task một)
Làm lần lượt từng task theo plan, không nhảy cóc. Ưu tiên đơn vị nhỏ, rõ interface. Bám convention code của dự án.
> **Trước khi viết:** đi thang 7 bậc, gọi `ponytail:ponytail` nếu đã cài plugin **ponytail** (cần tồn tại? → có sẵn trong repo? → stdlib/native/dep đã cài? → 1 dòng? → mới viết tối thiểu) — chặn code thừa từ đầu.
> **Task độc lập → chạy SONG SONG:** khi plan có nhiều mảng không phụ thuộc (frontend/backend, hoặc build + hạ tầng) → bung **nhiều subagent trong 1 message** (mỗi cái context riêng, nhanh hơn tuần tự).
> Giao việc cho subagent (brief, báo cáo 4 trạng thái, leo thang sau 3 lần thất bại, **ghi nhật ký mỗi subagent** làm gì/vì sao/kết quả vào `research.md`/`findings.md`) → theo `references/subagent-protocol.md` của skill `nk-project-conventions` (mục 6).
> Cần TDD cho phần logic quan trọng → dùng `superpowers:test-driven-development` (viết test trước).

## Bước 4 — Làm gọn (trục gọn-đẹp) — TRƯỚC khi test
**`/simplify`** (kèm `ponytail:ponytail-review` nếu đã cài): reuse, đơn giản hoá, hiệu quả + soi bẫy over-engineer (component khi HTML đủ, dep khi stdlib đủ, trừu tượng hoá sớm).
> Làm ở đây vì test phải chạy trên **code cuối cùng**. Làm gọn sau khi test xong thì phải test lại.

## Bước 5 — Test (trên code đã gọn)
→ Chọn loại test và liệt kê ca: **`nk-test-plan`** (nó tự chỉ sang `pict-test-designer` khi input nhiều biến). Rồi **chạy test thật** (test pass hoặc chạy app xác nhận — theo Definition of Done). Không báo done khi chưa chạy.

## Bước 6 — Review đúng-sai (RIÊNG BIỆT, sau test)
**`/code-review`** — trục **đúng-sai** (correctness, bug, edge case, bảo mật) trên code đã gọn và đã có test.
> Gọn-đẹp (Bước 4) và đúng-sai (Bước 6) là **2 lượt riêng** — đừng gộp, dễ bỏ sót (bài học từ askmatt). Nếu review bắt buộc sửa code đáng kể → chạy lại Bước 5.

## Bước 7 — Commit & Push
→ Gọi **`git-sync-helper`**: quét secret → commit (Conventional Commits, tiếng Anh) → rebase → **test trên bản gộp và soát chéo** theo `nk-review-ship` Bước 6–8 → **hỏi trước khi push** (ranh giới an toàn: không tự push).

## Tóm tắt chuỗi
`nk-think → spec → build → /simplify → test → /code-review → commit → test bản gộp + soát chéo → push`
