---
name: constraint-driven-development
description: "Chốt tiêu chuẩn chất lượng của dự án thành một hợp đồng bằng văn bản (CONSTRAINTS.md) có con số và lệnh kiểm tra, và theo dõi diff để bắt việc hạ chuẩn âm thầm (thêm @ts-ignore/eslint-disable/noqa, skip hoặc xóa test, xóa assertion, stub chưa làm, hạ ngưỡng). Dùng khi dự án chưa có chuẩn chất lượng được ghi lại, khi người dùng nói \"đặt chuẩn\", \"quality gate\", \"ngưỡng coverage\", khi agent viết nhiều code hơn người đọc nổi, hoặc trước khi chạy vòng lặp tự động. Cần người dùng trả lời phỏng vấn; không chạy trong CI hay /loop."
metadata:
  author: "Addy Osmani (bản gốc), Nguyễn Khang (chắt lọc, viết lại tiếng Việt)"
---

# /constraint-driven-development — Chuẩn chất lượng có thể kiểm tra

Spec quyết định *xây gì*, TDD chứng minh *chạy đúng*, skill này định nghĩa *đủ tốt để phát hành là bao nhiêu*, bằng con số và lệnh chạy được, tồn tại lâu hơn cuộc hội thoại. Agent viết nhiều hơn người đọc kịp nên việc đánh giá phải chuyển sang kiểm tra tự động.

> Chắt lọc từ [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT), viết lại bằng tiếng Việt, không chép nguyên văn.

## Quy trình
1. **Tự phát hiện trước khi hỏi:** đọc `package.json`/`pyproject.toml`/`go.mod`, test runner, linter, thư mục coverage, `.github/workflows`, `AGENTS.md`/`CLAUDE.md`. Báo lại 2 dòng, chỉ hỏi phần còn thiếu.
2. **Bốn câu, mỗi câu có mặc định** (hỏi từng câu một; "không biết" vẫn hợp lệ):
   - Ngoài mức sàn, ép buộc mục nào: coverage code mới / quét bảo mật / ngân sách hiệu năng / accessibility / ràng buộc kiến trúc? *(mặc định: coverage + bảo mật; hiệu năng và a11y cần URL đang chạy)*
   - Kiểm tra đỏ thì chặn hay chỉ cảnh báo? *(mặc định: chặn mức sàn, còn lại cảnh báo 2 tuần đầu)*
   - Đã có con số mục tiêu chưa, hay đo hiện trạng rồi giữ nguyên? *(mặc định: đo và giữ)*
   - Kiểm tra chậm nhất chấp nhận được? *(mặc định: 90 giây khi xong task, CI không giới hạn)*
3. **Viết `CONSTRAINTS.md` ở gốc repo:**
   - **Floor** (luôn ép): không comment suppression, không stub "Not implemented" / `catch` rỗng, không bỏ hoặc xóa test khi commit message không nêu lý do, không secret trong source, không làm yếu chính file này.
   - **Enforced with numbers:** bảng Dimension | Rule | Checked by (lệnh) | Runs at. Có con số mà không có lệnh = mong muốn, không phải ràng buộc.
   - **Measured, not yet enforced:** số hiện tại và chiều mong muốn (xem ratchet).
   - **Exceptions:** ID, rule, đường dẫn, lý do, người phụ trách, ngày hết hạn (mặc định 90 ngày).
   - Thêm 1 dòng vào `CLAUDE.md`/`AGENTS.md`: đọc CONSTRAINTS.md trước khi viết code, không làm yếu nó để qua kiểm tra.
4. **Gắn công cụ cho từng khía cạnh, dùng công cụ de facto đã có** (tsc/mypy, eslint/biome/ruff, vitest/jest/pytest-cov, semgrep, gitleaks `--redact`, osv-scanner, lighthouse, axe, dependency-cruiser). **Cài công cụ mới cần người dùng đồng ý trước** (máy 16 GB). Gói thành script `check:fast` (sau mỗi lần sửa, vài giây, chỉ file thay đổi), `check:task` (khi agent xong, dưới 90 giây, coverage dòng thay đổi), `check:full` (CI). CONSTRAINTS.md là nguồn chuẩn; script lệch thì file đúng.
5. **Chỉ kiểm tra trong diff** và đặt kiểm tra tốn kém ngoài vòng sửa (mutation test toàn repo mất hàng giờ; chỉ file đổi thì dưới 1 phút). Kiểm tra chậm trong vòng nhanh sẽ bị tắt, cổng bị tắt tệ hơn không có cổng.

## Mặc định khi chưa có ý kiến
Coverage dòng thay đổi ≥ 80%; coverage dự án = hiện tại, không giảm; dependency không có lỗ hổng mức high trở lên; LCP ≤ 2500 ms, CLS ≤ 0.1; a11y 0 lỗi critical/serious; dung sai ratchet 0.5%. **Luôn ghi lý do** cạnh con số.

## Ratchet
Codebase đang 62% mà đặt 80% thì build đỏ mãi rồi người ta học cách bỏ qua. Ghi hiện trạng vào "Measured", không cho tệ hơn, khi tốt lên thì nâng.

## Bảo vệ chính chuẩn (xem diff, chỉ cần `git diff`)
Tìm 5 kiểu: ngưỡng bị đổi/hạ; test bị làm dễ (`.skip`, xóa file, gỡ assertion); kiểm tra bị tắt (`@ts-ignore`, `eslint-disable`, `istanbul ignore`, `Stryker disable`, `nosemgrep`, `gitleaks:allow`); việc chưa xong (stub, `catch` rỗng, `TODO` thay code); dòng Exceptions mới chưa ai bàn. Siết chuẩn thì lặng lẽ, nới chuẩn thì phải ồn ào. Phải có **ít nhất 1 ràng buộc từ bên ngoài** (axe, osv-scanner, lighthouse), vì test do chính dự án viết là kiểm tra vòng tròn.

## Dấu hiệu làm sai
Hỏi quá 4 câu; ngân sách codebase hiện không đạt mà không có kế hoạch; có con số không có công cụ; tự viết checker trong khi đã có công cụ chuẩn; CONSTRAINTS.md bị sửa cùng commit với tính năng đang làm test đỏ; agent đề nghị nới ngưỡng thay vì sửa code; ngoại lệ không có người phụ trách hoặc hạn quá 1 năm.

## Phối hợp
`nk-project-conventions` (constitution = luật quản trị spec) và CONSTRAINTS.md (ngưỡng đo được) bổ sung cho nhau, không thay nhau. Dự án script dùng xong bỏ hoặc spike thì chỉ cần mức sàn.
