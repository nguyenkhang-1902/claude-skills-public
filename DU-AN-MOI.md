# 🧭 Bắt đầu dự án mới: gọi skill nào, lúc nào

Mỗi lúc chỉ gọi **một** skill. Có đủ thứ ở cột "Xong khi" rồi mới sang bước sau.

> [!NOTE]
> Cài **cả plugin** thì gõ có tiền tố: `/nk-skills:nk-think`. Cài **skill lẻ** thì gõ thẳng: `/nk-think`. Bảng dưới viết dạng ngắn. Không muốn gõ lệnh thì nói bằng lời thường cũng được.

## Các bước

| # | Bạn gõ | Để làm gì | Xong khi |
|---|---|---|---|
| 1 | `/nk-think` + ý tưởng | Hỏi cho ra vấn đề thật, chọn hướng | Viết được 3 câu: làm gì, cho ai, **không** làm gì |
| 2 | `/nk-project-conventions` | Trả lời 8 câu hỏi, dựng khung dự án | Có luật chung, nhật ký tiến độ, danh sách chờ duyệt |
| 3 | "Viết spec cho chức năng đầu tiên" | Mô tả cái cần làm, chưa nói kỹ thuật | Bạn đã đọc và **duyệt** spec |
| 4 | `/constraint-driven-development` | Đặt ngưỡng chất lượng, có lệnh kiểm | Có `CONSTRAINTS.md` |
| 5 | `/nk-test-plan` | Viết điều không bao giờ được xảy ra, chọn loại test | Có bảng ca test, ghi rõ ưu tiên |
| 6 | `/nk-feature` + tên chức năng | Lập kế hoạch, viết code, test, review, commit | Test xanh, đã review, đã commit |
| ↻ | | Lặp bước 3, 5, 6 cho từng chức năng | |
| 7 | `/nk-security` | Rà cả hệ thống | Không còn lỗi 🔴, đã quyết từng lỗi 🟠 |
| 8 | `/nk-review-ship` | Soát lần cuối, xét sẵn sàng production, đẩy code | Có kết luận "lên được" kèm đường lùi |
| 9 | `/observability-and-instrumentation` | Gắn log, số đo, cảnh báo | Biết app hỏng trước khi người dùng báo |

**Chen vào bất cứ lúc nào**

| Khi | Gõ |
|---|---|
| Có lỗi, test đỏ | `/nk-fix` |
| Sắp chọn thứ khó quay lại: database, đăng nhập, thanh toán | `/doubt-driven-development` |
| Context sắp đầy, vừa gỡ xong lỗi khó | `/nk-memory` |
| Nghỉ, mai làm tiếp | `/nk-handoff` |
| Không biết đang ở đâu | `/using-this-collection` |

Bước 4 và 9, `/doubt-driven-development` cần plugin `nk-quality`.

## Dự án nhỏ thì bớt bước

| Cỡ | Đi các bước |
|---|---|
| Thử ý tưởng, 1–2 ngày | 1 → 6 |
| App nhỏ, vài người dùng | 1 → 2 → 3 → 6 → 7 → 8 |
| Có tiền, dữ liệu cá nhân, nhiều người dùng | Đủ 9 bước |

## Dự án AI, RAG, Agent: thêm 4 việc

1. **Trước khi viết code (bước 5):** gom 30–50 câu hỏi **thật** kèm đáp án người duyệt, có cả câu bot phải từ chối. Chưa có bộ này thì chưa chỉnh prompt.
2. **Khi tách dữ liệu từ văn bản:** thử regex trước, chỉ đưa phần khó cho LLM. Xem [regex-vs-llm-structured-text](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/regex-vs-llm-structured-text/SKILL.md).
3. **Trước khi cho agent tự chạy nhiều vòng:** đọc [loop-design-check](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/loop-design-check/SKILL.md). Vòng lặp phải có đủ 4 thứ:
   - điều kiện dừng mà **máy** chấm được, ví dụ "test xanh và sai lệch dưới 1%";
   - trần số vòng và trần chi phí;
   - người chấm tách khỏi người viết: agent viết code **không được sửa bộ test**;
   - quá 3 lần hỏng thì dừng và gọi người.
4. **Ở bước 7:** chọn nhánh "App có LLM" của `/nk-security`: cài thử câu lệnh lừa vào tài liệu bot đọc, và kiểm link, số liệu, trích dẫn bằng code.

Hai skill ở mục 2 và 3 là của [Affaan Mustafa](https://github.com/affaan-m/ECC), cài theo repo gốc.

## Mẫu câu để dán

```text
/nk-think Tôi muốn làm <sản phẩm> cho <ai>, vì họ đang <khó khăn>. Ràng buộc: <máy, thời gian, tiền>.
```

```text
/nk-project-conventions Bắt đầu dự án <tên>. Hỏi tôi đủ 8 câu trước khi viết file nào.
```

```text
/nk-feature <chức năng>, theo spec ở <đường dẫn>. Dừng cho tôi duyệt kế hoạch trước khi viết code.
```
