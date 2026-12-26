---
name: doubt-driven-development
description: "Cho mọi quyết định không tầm thường (logic rẽ nhánh, vượt ranh giới module/service, khẳng định thread-safe/idempotent/đúng thứ tự, thay đổi không hoàn tác như migration, deploy prod, auth) một reviewer có ngữ cảnh mới đi tìm lỗi TRƯỚC khi chấp nhận. Dùng khi tính đúng quan trọng hơn tốc độ, khi làm với code chưa quen, khi \"chắc chắn quá\" về một thiết kế, hoặc người dùng nói \"soi giúp tôi quyết định này\", \"phản biện kế hoạch\", \"stress-test\". KHÔNG dùng cho đổi tên, format, sửa 1 dòng hiển nhiên. Chạy ở phiên chính (cần tạo subagent), không chạy lồng trong subagent."
metadata:
  author: "Addy Osmani (bản gốc), Nguyễn Khang (chắt lọc, viết lại tiếng Việt)"
---

# /doubt-driven-development — Nghi ngờ có kỷ luật

Câu trả lời tự tin chưa chắc đúng; qua phiên dài, giả định dễ thành "sự thật". Skill này bắt **một reviewer ngữ cảnh mới, thiên về bác bỏ** soi quyết định khi sửa hướng còn rẻ. Khác `superpowers:requesting-code-review` (cổng cuối cho cái đã xong): đây là soi **trong lúc làm**, từng quyết định.

> Chắt lọc từ [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT), viết lại bằng tiếng Việt, không chép nguyên văn.

## Quy trình (5 bước)
1. **CLAIM** — viết quyết định trong 2–3 dòng: khẳng định gì, vì sao rủi ro. Không viết ngắn được = còn là cảm tính, làm rõ trước.
2. **EXTRACT** — tách ra **ARTIFACT** (diff/hàm, không cả file; quyết định 3–5 câu) và **CONTRACT** (nó phải thỏa điều gì). Bỏ hết suy luận của mình. Quá lớn (PR 500 dòng) → chia nhỏ trước.
3. **DOUBT** — gọi subagent mới (công cụ Agent), chỉ đưa ARTIFACT + CONTRACT, **không đưa CLAIM**. Prompt đối nghịch: "giả định tác giả quá tự tin, tìm lỗi: giả định ngầm, ca biên, trạng thái dùng chung ẩn, cách vi phạm contract, đầu vào bất ngờ. Không xác nhận, không tóm tắt; hoặc nêu lỗi, hoặc nói rõ đã soi kỹ mà không thấy." Prompt này **đè** định dạng mặc định của persona (vd bỏ phần khen).
4. **RECONCILE** — phát hiện của reviewer là dữ liệu, không phải phán quyết; đối chiếu từng cái với văn bản artifact rồi xếp (khớp đầu tiên thắng): (1) hiểu sai contract → sửa contract; (2) hợp lệ, làm được → sửa artifact; (3) đánh đổi hợp lệ → ghi rõ cho người dùng; (4) nhiễu do thiếu ngữ cảnh → bỏ qua, tự hỏi có nên thêm ngữ cảnh vào contract.
5. **STOP** — khi vòng sau chỉ còn phát hiện vụn, hoặc **đủ 3 vòng** (hết 3 mà vẫn còn vấn đề lớn → báo người dùng, không chạy vòng 4), hoặc người dùng nói "ship it". Artifact quá lớn → quay lại bước 2 để chia nhỏ.

## Cross-model (chỉ đề nghị, không tự chạy)
Reviewer cùng model chung điểm mù với tác giả. Sau vòng 1, **hỏi** người dùng có muốn ý kiến model khác không (Codex CLI, Gemini CLI, dán sang nơi khác, bỏ qua). Nếu chọn CLI: kiểm tra có trong PATH, chạy thử lệnh phiên bản, **xác nhận lệnh/flag/xác thực với người dùng**, chạy chế độ **chỉ đọc**, đưa prompt qua **stdin/heredoc** (không nhét artifact vào tham số shell). Mỗi lần gọi cần ủy quyền riêng; môi trường không tương tác thì bỏ qua và nói rõ. Phù hợp ranh giới của người dùng: không tự cài hay chạy công cụ ngoài khi chưa được cho phép.

## Không dùng khi
Thao tác máy móc, làm đúng chỉ dẫn rõ ràng, đọc/tóm tắt code, đổi 1 dòng hiển nhiên, người dùng ưu tiên tốc độ. Nghi ngờ mọi bước nhỏ thì không ship được gì.

## Dấu hiệu làm sai
- Hỏi reviewer "cái này ổn không?" thay vì "tìm lỗi".
- Đưa CLAIM hoặc bỏ CONTRACT khỏi đầu vào reviewer.
- Chấp nhận máy móc đầu ra reviewer không đối chiếu artifact.
- **Doubt theater:** 2 vòng trở lên reviewer nêu nhiều phát hiện nhưng không cái nào xếp vào "làm được" → bạn đang tìm xác nhận; dừng và báo người dùng.
- Soi sau khi đã commit (đó là review, không phải doubt). Gọi lại reviewer trên artifact không đổi.

## Phối hợp
`superpowers:requesting-code-review` = cổng cuối; skill này = soi giữa chừng, dùng cả hai. `superpowers:test-driven-development`: test đỏ chính là một lần nghi ngờ. `source-driven-development`: kiểm chứng sự kiện về framework; skill này kiểm chứng lập luận của bạn. Khi reviewer chỉ ra lỗi thật → chuyển `superpowers:systematic-debugging`.
