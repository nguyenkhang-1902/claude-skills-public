---
name: using-this-collection
description: "Bản đồ chọn skill: mô tả việc bằng lời thường, skill này chỉ ra MỘT skill nên chạy và thứ tự các bước. Dùng khi không nhớ nên gọi skill nào, khi hai skill trở lên cùng khớp một việc, hoặc khi hỏi 'bắt đầu từ đâu'. KHÔNG dùng khi người dùng đã gọi đích danh một skill."
license: MIT
metadata:
  author: "Nguyễn Khang"
---

# Chọn đúng một skill

Việc của skill này là chọn skill và nói lý do trong một câu, rồi chuyển sang skill đó. Không tự làm thay.

## Luật tránh chạy chồng

1. **Một skill cầm lái.** Mỗi yêu cầu chỉ có một skill điều phối. `nk-feature`, `nk-fix`, `nk-review-ship` tự gọi các skill con theo thứ tự, nên đang chạy một cái thì không mở thêm cái khác.
2. **Nghĩ xong mới code.** Skill suy luận (`nk-think`) phải chốt với người dùng trước khi skill viết code bắt đầu.
3. **Một người sửa một file.** Nếu chia việc cho nhiều subagent, mỗi subagent giữ một nhóm file riêng.
4. **Hai skill cùng khớp thì lấy cái ở bảng dưới.** Không chạy cả hai để "cho chắc".
5. **Người dùng gọi đích danh thì theo người dùng.** Quy định trong `CLAUDE.md` của dự án cũng đứng trên bảng này.

Đây là lời dặn cho Claude, không phải khóa kỹ thuật. Thấy hai skill chạy chồng thì dừng lại và hỏi người dùng muốn giữ cái nào.

## Muốn làm gì thì gọi gì

| Người dùng nói | Gọi | Thay cho |
|---|---|---|
| "Nên làm thế nào", "phản biện giúp" | `nk-think` | `superpowers:brainstorming`, `grilling` |
| "Làm tính năng X" | `nk-feature` | tự ghép từng skill lẻ |
| "Bị lỗi", "test fail" | `nk-fix` | `superpowers:systematic-debugging`, `diagnosing-bugs` |
| "Code xong rồi, soát giúp", "phát hành" | `nk-review-ship` | gọi lẻ từng lượt review |
| "Dựng dự án mới", "viết spec" | `nk-project-conventions` | |
| "Test gì đây", "test đủ chưa" | `nk-test-plan` | |
| "Test kỹ hàm này" | `nk-property-test` | |
| "Có an toàn không", "rà bảo mật" | `nk-security` | `/security-review` (chỉ soi phần vừa sửa) |
| "Context sắp đầy", "ghi lại bài học" | `nk-memory` | |
| "Code này có thừa không" | `/simplify` | plugin `ponytail` |
| "Pull", "commit", "push" | `git-sync-helper` | |
| "Mai làm tiếp", "bàn giao" | `nk-handoff` | |
| "Tóm lại nãy giờ làm gì" | `nk-recap` | |
| "Làm sheet chi tiêu" | `nk-sheet-chitieu` | |

Khi đã cài plugin `nk-quality`:

| Tình huống | Gọi |
|---|---|
| Quyết định khó quay lại (đổi database, đăng nhập, phát hành) | `doubt-driven-development` |
| Dự án chưa có ngưỡng chất lượng | `constraint-driven-development` |
| Code theo framework, cần đúng phiên bản | `source-driven-development` |
| Đưa dịch vụ lên production | `observability-and-instrumentation` |

Skill được chọn chưa cài thì nói rõ và đưa lệnh cài, không giả vờ là đã chạy.

## Luồng đầy đủ

`nk-think` → `nk-feature` (spec, code, làm gọn, test, review) → `nk-review-ship`

**Dự án mới:** `nk-think` → `nk-project-conventions` (hỏi đủ 8 câu) → viết spec, người dùng duyệt → `constraint-driven-development` → `nk-test-plan` → `nk-feature` cho từng chức năng → `nk-security` → `nk-review-ship`. Mỗi lần chỉ nêu bước kế tiếp, không chạy một mạch.

Việc nhỏ, rõ ràng thì làm luôn, không cần skill nào.
