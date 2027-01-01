---
name: nk-review-ship
description: "Orchestrator \"gọi 1 lần\" cho SOÁT + PHÁT HÀNH — tự điều phối: review 2 trục riêng biệt (code-review cho đúng-sai, simplify cho gọn-đẹp) → rà bảo mật → soát sẵn sàng production → commit → test trên bản gộp ở môi trường riêng → soát chéo nhiều model → push an toàn (không force). Dùng khi đã code xong và muốn soát kỹ rồi đưa lên/phát hành theo đúng kỷ luật, hoặc khi hỏi \"đưa lên prod được chưa\", \"lên thật thì hỏng gì\"."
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

## Bước 5 — Commit ở máy
→ **`git-sync-helper`**: quét secret → commit → `git fetch origin` → cập nhật theo nhánh chính: nhánh **chưa đẩy** thì `git rebase origin/<nhánh chính>`, **đã đẩy** thì `git merge origin/<nhánh chính>` (rebase sẽ phải đẩy ép). **Dừng trước bước push.**

## Bước 6 — Test trên bản gộp (cổng chặn đẩy)
→ Tạo worktree tạm (`git worktree add --detach`) từ nhánh chính mới nhất, gộp nhánh này vào (`git -c rerere.enabled=false merge`), chép sang container dùng một lần không có mạng rồi chạy trọn bộ test. Xung đột về logic thì dừng và hỏi. Báo kèm mã commit đã test.

**Chưa xanh ở bước này thì chưa được đề nghị đẩy.** Phần nào chưa test được thì nói thẳng với người dùng.

## Bước 7 — Soát chéo nhiều model
Chỉ làm khi Bước 6 đã xanh và thay đổi có code. Mỗi model có điểm mù riêng, nên phải có ít nhất một model khác với model đã viết code; lượt trùng model viết chỉ để tham khảo.

1. Ghi diff ra file tạm: `git diff origin/<nhánh chính>...HEAD > <thư mục tạm>/soat.diff`.
   **Codex gửi nội dung ra OpenAI.** Xem diff có gì thuộc về công ty không (code, quy trình, đường dẫn nội bộ), kể cả khi repo là của cá nhân. Ghi file riêng `soat-codex.diff`, bỏ phần đó ra (`-- . ':(exclude)<thư mục>'`); tách không được thì bỏ hẳn Codex. Chỉ gửi khi người dùng xác nhận công ty đã đồng ý.
2. Gửi **song song**, mỗi bên không thấy kết quả của bên kia:

| Người soát | Cách gọi |
|---|---|
| Opus | Subagent chỉ đọc (Read, Grep, Glob), đặt `model: opus`, giao đường dẫn diff và repo |
| Sonnet | Subagent như trên, đặt `model: sonnet` |
| Codex (gói miễn phí) | Git Bash, đứng ở một thư mục trống: `codex exec -s read-only --skip-git-repo-check "Review the diff on stdin. Do not run commands. List bugs as file:line - problem." < "/duong-dan-day-du/soat-codex.diff"` |

3. **Codex hết lượt hoặc lỗi** → đi tiếp với Opus và Sonnet, ghi "Codex: không chạy, vì …".
4. Gộp phát hiện: bỏ trùng, xếp mức nặng; ghi model thật đã chạy của từng bên. **Kiểm chứng từng lỗi** (tái hiện hoặc chỉ ra đường chạy) rồi mới sửa; nhiều model cùng nói vẫn phải kiểm.
5. Có sửa → **commit (Bước 5)** rồi làm lại Bước 6 và ghi diff mới; chưa commit thì test và soát vẫn nhìn code cũ. **Dừng khi hết lỗi nặng, tối đa 3 vòng.** Hết 3 vòng vẫn còn lỗi nặng → báo người dùng, không đẩy.

## Bước 8 — Đẩy
`git fetch` lại. `git status` còn thay đổi của việc này chưa commit, nhánh chính hoặc nhánh này có commit mới so với lúc test → về Bước 5. Còn nguyên → báo kết quả test và soát chéo, **hỏi trước khi push**, rồi push thường (**không force**).

## Tóm tắt chuỗi
`/code-review → /simplify → rà bảo mật → soát production → commit → test trên bản gộp → soát chéo → hỏi → push`

> Ý tưởng vòng soát chéo lấy từ một sơ đồ có logo "Tài Heo"; số vòng tối đa và bước kiểm chứng theo sơ đồ đó.
