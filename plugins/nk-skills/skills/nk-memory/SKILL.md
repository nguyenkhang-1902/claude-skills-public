---
name: nk-memory
description: "Quyết định thông tin nào cần nhớ và ghi vào đâu để không mất khi nén context, đổi phiên hay sang dự án khác; kèm cách rút bài học sau lỗi. Dùng khi hỏi \"context sắp đầy\", \"có nên compact không\", \"nhớ điều này\", \"ghi lại bài học\", \"lần sau đừng lặp lại\", \"sao em quên rồi\", hoặc vừa xong một việc phải gỡ lỗi, làm lại, hoàn tác."
license: MIT
metadata:
  author: Nguyễn Khang
  source: chắt lọc từ affaan-m/ECC (strategic-compact, growth-log), MIT
---

# /nk-memory — Nhớ gì, ghi ở đâu

Context giống mặt bàn làm việc: rộng tới đâu cũng đầy. Thứ cần giữ phải cất vào **file**.

## Phần 1 — Ghi vào đâu

| Cần nhớ tới khi nào | Ghi vào | Bằng |
|---|---|---|
| Hết việc này, qua được lần nén context | `task_plan.md`, `findings.md`, `progress.md` | `planning-with-files` |
| Phiên sau làm tiếp | `HANDOFF-*.md` | `nk-handoff` (chỉ khi người dùng yêu cầu) |
| Suốt dự án | `TIEN_DO.md`, sổ bẫy trong `research.md`, `CLAUDE.md` của dự án | `nk-project-conventions` |
| Mọi dự án | `CLAUDE-memory.md`, 1 dòng | Phần 3 |
| Quan hệ giữa các file code | `graphify-out/` | `graphify` |

- Một thông tin chỉ ở **một nơi**, chỗ khác thì trỏ tới.
- Không ghi thứ đọc lại được từ code hoặc git.
- **Không bao giờ ghi secret**, chỉ ghi tên biến.
- Trí nhớ có thể đã cũ. Trước khi dựa vào "đang chờ" hay "đã xong" thì mở nguồn gốc kiểm lại.

## Phần 2 — Khi nào nén context

| Đang chuyển từ → sang | Nén? |
|---|---|
| Tìm hiểu → lập kế hoạch | Có |
| Kế hoạch **đã ghi ra file** → viết code | Có |
| Gỡ lỗi xong → việc khác | Có |
| Một hướng thử thất bại → hướng mới | Có, sau khi ghi lại vì sao hỏng |
| Viết code → test chính phần đó | Thường là không |
| Đang viết code dở | **Không** |

**Còn sau khi nén:** `CLAUDE.md`, file trên đĩa, git.
**Có thể mất:** lý do đằng sau quyết định, điều người dùng dặn miệng, nội dung file đã đọc, danh sách việc cần làm.

Trước khi nén, ghi đủ 5 ý ra file: mục tiêu, việc đã xong kèm bằng chứng, bước kế tiếp, hướng đã thử mà hỏng, **điều người dùng cấm**. Rồi đề nghị người dùng gõ:

`/compact giữ lại: <mục tiêu>, <bước kế tiếp>, <ranh giới>`

Claude không tự gõ lệnh này. Phiên đã nén nhiều lần mà vẫn chậm hoặc hay quên → đề xuất `nk-handoff` sang phiên mới.

## Phần 3 — Rút bài học

**Chỉ ghi khi** việc vừa rồi có gỡ lỗi, làm lại, hoàn tác hoặc một quyết định không hiển nhiên. Việc trôi chảy thì bỏ qua.

1. Hỏi "vì sao" tới khi ra nguyên nhân gốc.
2. **Tìm trong `CLAUDE-memory.md` trước.** Cùng nguyên nhân thì bổ sung vào dòng cũ, không thêm dòng mới.
3. Viết 1 dòng theo khuôn:

```
- **<Tên quy luật, không phải tên sự cố>:** khi thấy <dấu hiệu> → <làm gì>. (<nguyên nhân gốc>)
```

| Chưa đạt | Đạt |
|---|---|
| "Sửa lỗi export public" | "**Xuất lại sau khi sửa nguồn:** khi script báo REFUSED → commit repo đích rồi chạy lại. (Script không ghi đè repo đang có thay đổi)" |

4. Không viết được vế "khi thấy … → làm gì" thì chưa phải bài học, đừng ghi.
5. Lặp lại lần 2 hoặc gây hậu quả nặng → đề xuất đưa lên mục "Lỗi đã mắc" trong `CLAUDE.md`, **chờ người dùng duyệt**.

Đọc thêm: [strategic-compact](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/strategic-compact/SKILL.md), [growth-log](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/growth-log/SKILL.md). Phần cài hook trong bản gốc **không áp dụng** ở đây.
