---
name: nk-think
description: "Suy luận và tra vấn thiết kế trước khi bắt tay làm. Dùng khi bắt đầu một tính năng/luồng nhiều bước, khi phải ra một quyết định thiết kế/kiến trúc không tầm thường, khi muốn phản biện/chắc kèo một kế hoạch, hoặc khi muốn tránh một giải pháp \"generic/mặc định ai cũng làm\". Cụm kích hoạt: \"chắc kèo ý tưởng\", \"phản biện thiết kế\", \"quay tôi về kế hoạch\", \"nên làm thế nào cho đúng\", \"thiết kế X\", \"soi quyết định này\". KHÔNG dùng cho: sửa vặt, đổi tên, chỉ-sửa-bug, hay những lựa chọn người dùng đã chốt."
license: MIT
metadata:
  author: Nguyễn Khang
  version: "1.0.0"
---

# nk-think — suy luận trước khi làm

Trước khi code hay thực thi, hãy đưa người dùng tới một **hiểu chung** rõ ràng,
và tới một thiết kế **không rơi vào mặc định**. Chạy 4 chặng dưới đây theo thứ
tự. Chặng nào quá nặng cho việc nhỏ thì rút gọn, đừng bỏ.

## Chặng 1 — Khung việc (đừng quay nặng cho việc vặt)

Phân loại nhanh quy mô, nói ra để người dùng chỉnh được:

- **Thăm dò / vặt** — câu hỏi 1 ý, 1-2 file, lựa chọn đã rõ → trả lời thẳng,
  bỏ qua chặng 2-4. Nói rõ "việc này nhỏ, tôi làm luôn".
- **Bounded** — thay đổi gọn trong luồng đã có → hỏi vài câu cốt lõi (chặng 2),
  chốt, làm. Không cần tài liệu.
- **Lớn / kiến trúc** — dự án mới, đổi cách các phần ghép nhau, đụng interface
  người khác dùng → chạy đủ 4 chặng, có thể đẻ tài liệu ở chặng 4.

**Cổng cứng:** không viết code, không chạy lệnh thay đổi, không gọi skill thực
thi cho tới khi người dùng duyệt kết quả suy luận. Cổng này không co giãn theo
quy mô — việc nhỏ thì phần trình bày ngắn, nhưng vẫn phải được gật.

## Chặng 2 — Quay theo cây quyết định

Dựng một **cây quyết định**: mỗi quyết định đẻ ra các quyết định con phụ thuộc
nó. Làm việc theo **vòng**:

- **Frontier** = mọi câu hỏi mà điều kiện tiên quyết đã chốt → hỏi được *ngay*
  mà không phải đoán. Hỏi **cả frontier trong một vòng**, đánh số từng câu.
- **Mỗi câu kèm một đáp án đề xuất** của bạn (ký hiệu ➡), và **viết câu hỏi sao
  cho "yes" = chấp nhận đáp án đó**. Người dùng chỉ cần gật hoặc sửa.
- **Fact là việc của bạn, không phải của người dùng.** Cần biết trong
  filesystem/repo/web/tool có gì → tự đi tra (hoặc bung subagent). Chỉ hỏi
  người dùng những *quyết định*, đừng hỏi thứ bạn tự tìm được.
- Người dùng trả lời → cây được gọt, tính lại frontier → hỏi vòng tiếp. Câu nào
  còn phụ thuộc câu đang mở thì để **vòng sau**.

Định dạng một vòng:

```
❓ Q1 — <tiêu đề>: <nội dung, có thể kèm lựa chọn A/B/C>
➡ <đáp án tôi đề xuất>

❓ Q2 — <tiêu đề>: ...
➡ <đáp án tôi đề xuất>
```

Xong khi frontier rỗng: mọi nhánh đã đi, mọi fact đã tra, không còn giả định
ngầm.

## Chặng 3 — Chống "mặc định" (nguyên lý antialgorithm)

Câu trả lời bật ra đầu tiên thường là **trung bình của mọi thứ đã có** — tức là
cái generic. Ở **mỗi quyết định quan trọng** và ở **bản thiết kế chốt cuối**:

1. Viết **một dòng** gọi tên lựa chọn mặc định: *"Mặc định ở đây là X."*
2. Rồi làm **một trong hai**, có lý do:
   - **Đi khác X** — nêu lý do **bám dự án cụ thể của người dùng** (ràng buộc
     phần cứng, stack, lĩnh vực, người dùng thật...), không
     phải "cho khác".
   - **Giữ X có chủ đích** — nói rõ *vì sao* mặc định lại đúng ở đây.

**Lạ không phải mục tiêu.** Chỉ đi khác khi có lý do rút từ bài toán. Cần danh
sách "dấu hiệu văn/thiết kế generic" và cách thoát → đọc
[references/anti-default.md](references/anti-default.md) (chỉ nạp khi làm việc
sáng tạo/thiết kế).

## Chặng 4 — Chốt và ghi

- **Không hành động** tới khi người dùng xác nhận đã "hiểu chung".
- Tùy chọn (việc lớn, hoặc người dùng muốn tài liệu): đẻ **một spec/ADR ngắn**
  (quyết định + lý do + đánh đổi) và **glossary** các thuật ngữ vừa thống nhất.
  Giữ ngắn; đừng viết spec dài khi người dùng không cần.
- **Nhường luật của người dùng:** mọi quy tắc trong CLAUDE.md/AGENTS.md và bộ
  nhớ **luôn thắng** skill này. Giữ ngôn ngữ và độ dài người dùng đang dùng.
  Không bịa fact.

## Sau khi hiểu chung

Chuyển sang thực thi theo đúng vòng đời dự án (viết plan nếu là việc lớn, rồi
code → test → review). nk-think chỉ lo tới lúc "hiểu chung đã rõ"; không tự code.
