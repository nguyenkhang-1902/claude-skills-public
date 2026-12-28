# 🛣️ Roadmap

Mục 💡 là ý tưởng, chưa phải cam kết.

```mermaid
timeline
    title Đã đi và sẽ đi
    Nền móng : Chia plugin nhỏ : Ghi tác giả từng skill : Bản đồ chọn skill
    Tháng 12/2026 : Bảo mật nk-security : Test nk-test-plan : Ghi nhớ nk-memory : Hướng dẫn dự án mới
    Đang cân nhắc : Đo hiệu quả thật : Ví dụ trước và sau : Bản tiếng Anh
```

## ✅ Đã có

| Mảng | Việc |
|---|---|
| Đóng gói | Hai plugin `nk-skills`, `nk-quality`, và `ecc-agents` chứa 2 agent của Affaan Mustafa. Từng skill nằm trong một folder riêng, thử lẻ được |
| Nguồn gốc | Mỗi skill ghi người viết, skill gốc và link. Plugin của người khác trỏ tới repo gốc, ghim phiên bản |
| Chọn skill | [`using-this-collection`](plugins/nk-skills/skills/using-this-collection/SKILL.md) và luật tránh chạy chồng |
| Bảo mật, test, ghi nhớ | `nk-security`, `nk-test-plan`, `nk-memory`; thêm bước xét sẵn sàng production vào `nk-review-ship` |
| Hướng dẫn | [Bắt đầu dự án mới](DU-AN-MOI.md), [đánh giá skill của người khác](DANH-GIA.md), [báo cáo so sánh](BAO-CAO.md) |
| Cộng đồng | Mẫu góp ý, mẫu đề xuất skill |

## 💡 Đang cân nhắc

| Việc | Vì sao |
|---|---|
| Bộ câu hỏi mẫu để đo Claude có chọn đúng skill không | Chưa có số đo nào chứng minh skill ở đây giúp làm tốt hơn |
| Ví dụ trước và sau cho từng skill | Để người mới thấy khác biệt trước khi cài |
| Tự kiểm tra plugin mỗi khi có pull request | Bắt link hỏng, thiếu tác giả, nội dung lạ |
| Bản tiếng Anh cho `nk-skills` | Mở cho người không đọc tiếng Việt |

Muốn thêm mục nào, hãy [mở một issue](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=gop-y.yml).
