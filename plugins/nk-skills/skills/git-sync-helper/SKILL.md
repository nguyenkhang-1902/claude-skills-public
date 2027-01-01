---
name: git-sync-helper
description: "Hỗ trợ pull/push code an toàn - kiểm tra trạng thái, rebase trước khi push/pull, phát hiện file nhạy cảm trước khi commit, xử lý \"rejected/fetch first\" và conflict, không bao giờ force push. Dùng khi người dùng yêu cầu pull code mới nhất, đẩy/push code lên, đồng bộ nhánh, commit thay đổi, hoặc gặp lỗi khi push/pull."
metadata:
  author: "Nguyễn Khang"
---

# Git Sync Helper — pull/push an toàn

Hỗ trợ đồng bộ code (pull/push) đúng kỷ luật làm nhóm, tránh mất code của người khác, tránh commit nhầm secret. Áp dụng script/lệnh thật qua shell, không tự bịa lệnh nguy hiểm.

## Nguyên tắc cứng (không bao giờ phá)

1. **Không bao giờ `git push --force`** (kể cả `--force-with-lease`) trừ khi người dùng yêu cầu rõ ràng bằng lời và hiểu rủi ro.
2. **Luôn `git status` trước mọi thao tác có thể mất dữ liệu** (checkout, reset, clean, pull khi có uncommitted changes).
3. **Không tự ý commit khi có file khả nghi chứa secret** (`.env`, `*.key`, `*config.json` không phải `.example`, file có `password`/`token`/`api_key` trong nội dung) — dừng lại, hỏi người dùng trước.
4. **Không tự ý pull đè lên uncommitted changes** — luôn stash hoặc commit trước.

## Quy trình PULL (lấy code mới nhất)

```bash
git status                          # 1. xem có gì chưa commit không
# nếu có uncommitted changes → hỏi người dùng: commit hay stash trước
git stash push -u -m "wip trước khi pull"   # nếu chọn stash
git pull --rebase origin <branch>   # 2. luôn --rebase, không dùng merge mặc định
```

- Nếu rebase báo conflict: liệt kê file conflict (`git status`), đọc từng file, hỏi người dùng cách gỡ nếu không rõ ý định — **không tự đoán chọn bên nào thắng** khi có khác biệt logic (chỉ tự gộp khi rõ ràng "cả 2 bên đều thêm dòng mới, không đè nhau" như trường hợp file nhật ký/checklist).
- Sau khi rebase xong: `git stash pop` nếu trước đó có stash.
- Báo lại người dùng: đã pull bao nhiêu commit mới, có gì đáng chú ý (đổi schema, đổi dependency...).

## Quy trình PUSH (đẩy code lên)

```bash
git status                          # 1. xem đang thay đổi gì
git diff --stat                     # 2. tổng quan file bị đổi
# --- kiểm tra secret trước khi add ---
git diff --name-only | grep -iE '\.env$|password|secret|key\.json|token'  # cảnh giác
git add <file cụ thể>                # 3. add CÓ CHỌN LỌC, tránh git add -A mù quáng
                                      #    nếu chắc chắn mọi thay đổi đều an toàn mới add -A
git commit -m "<type>: <mô tả ngắn, ai/làm gì>"   # 4. commit rõ ràng (xem convention bên dưới)
git pull --rebase origin <branch>    # 5. LUÔN rebase lại trước khi push (tránh conflict với người khác)
git push origin <branch>             # 6. push thường, KHÔNG --force
```

- Nhánh đã merge nhánh chính vào → lệnh 5 dùng `git pull --rebase=merges origin <branch>`, để không chép lại commit của nhánh chính.
- **Thay đổi có code** → trước lệnh 5, làm `nk-review-ship` Bước 6–7 (test trên bản gộp, soát chéo) nếu chưa làm. Lệnh 5 kéo về commit mới → test lại rồi mới push.
- Nếu push bị `rejected (fetch first)`: **không** dùng `--force`. Chạy lại `git pull --rebase origin <branch>`, giải quyết conflict nếu có, test lại nếu thay đổi có code, rồi push lại.
- Nếu repo có quy ước "báo người kia trước khi push lên nhánh chính/prod" — nhắc người dùng gửi tin nhắn báo trước khi push, đặc biệt nếu diff đụng file cấu hình chung.

## Commit message convention (mặc định, dùng nếu dự án chưa có convention riêng)

```
<type>: <mô tả ngắn>

type ∈ {feat, fix, refactor, docs, chore, test, perf}
```
Ví dụ: `fix: sửa lỗi tính khấu hao khi thiếu ngày mua`. Nếu dự án đã có convention riêng (xem `CONTRIBUTING.md`/lịch sử commit gần nhất), dùng theo đúng convention đó thay vì áp đặt cái này.

## Trước khi thao tác — luôn xác nhận

- Đang ở đúng nhánh chưa (`git branch --show-current`).
- Repo có thay đổi từ remote chưa pull chưa (`git fetch && git status` để thấy "behind").
- Có file lớn bất thường bị add nhầm không (`git diff --stat` — file >5MB bất thường thường là build artifact/data dump lọt vào).

## Xử lý tình huống thường gặp

- **"Pull giúp tôi"** → chạy quy trình PULL ở trên, báo tóm tắt commit mới.
- **"Push giúp tôi" / "đẩy code lên"** → chạy quy trình PUSH ở trên; nếu chưa commit gì, hỏi người dùng commit message hoặc đề xuất theo convention.
- **"Đồng bộ code"** (không rõ pull hay push) → chạy `git status` + `git fetch` trước, báo hiện trạng (ahead/behind bao nhiêu commit), rồi hỏi người dùng muốn làm gì.
- **Xung đột (conflict)** → không tự động chọn bên thắng nếu 2 bên sửa cùng logic; chỉ tự gộp khi rõ ràng an toàn (file log/checklist dạng thêm dòng ở cuối).
- **Muốn tạo nhánh riêng + PR thay vì push thẳng main** → `git checkout -b <ten-nhanh>`, làm việc, push nhánh (`git push -u origin <ten-nhanh>`), rồi tạo PR (qua `gh pr create` nếu có GitHub CLI, hoặc hướng dẫn người dùng tạo trên GitHub web).

## Khi dự án có quy tắc riêng (vd nk-project-conventions)

Nếu project đã có constitution/quy ước làm nhóm riêng (rebase trước push, sandbox trước prod, báo người kia trước khi đụng tài nguyên chung...), **ưu tiên quy tắc đó** — skill này là baseline an toàn mặc định, không ghi đè quy tắc dự án cụ thể.
