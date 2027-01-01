---
name: nk-test-plan
description: "Chọn đúng loại test cho phần vừa làm rồi viết danh sách ca cần test, kể cả lỗi AI hay mắc và app có LLM. Dùng khi hỏi \"test gì đây\", \"test thế này đủ chưa\", \"viết test cho phần này\", \"test xanh mà vẫn lỗi\", hoặc trước khi viết test cho API, giao diện, RAG/chatbot. Chỉ lên kế hoạch và chỉ đường, không tự viết test."
license: MIT
metadata:
  author: Nguyễn Khang
  source: chắt lọc từ affaan-m/ECC (ai-regression-testing, python-testing, e2e-testing, eval-harness), MIT
---

# /nk-test-plan — Test gì, bằng cách nào

## Bước 1 — Viết điều không bao giờ được xảy ra

3–7 câu **cho mỗi phần** đang test, lấy từ **đặc tả hoặc lời người dùng, không lấy từ code**. Ví dụ: "không trả lời khi không có điều luật nào làm căn cứ". Ghi nguồn từng câu (`file:dòng`).

Luật chỉ thấy trong code hoặc commit → vẫn ghi, đánh dấu **"chưa có đặc tả, cần người chốt"**, rồi làm tiếp. Đừng coi hành vi hiện tại của code là đúng.

## Bước 2 — Soát test đang có

1. Tìm trong thư mục test theo tên hàm và theo hành vi, ghi `file:dòng`.
2. Đọc phần kiểm của test đó. **Có tên test chưa phải là có phủ.**
3. Ca nghi là hở → thử nhanh bằng một lệnh nhỏ gọi thẳng hàm, dịch vụ ngoài thì giả lập. Ghi kết quả thật, đừng đoán.

## Bước 3 — Chọn loại test

| Phần cần test | Dùng | Đọc thêm |
|---|---|---|
| Logic mới, sửa bug | `superpowers:test-driven-development` | |
| Hàm thuần: parse, format, tính toán | `nk-property-test` | |
| Nhiều lựa chọn kết hợp (vai × trạng thái × loại) | `pict-test-designer` | |
| Viết bằng pytest: fixture, mock, async | | [python-testing](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/python-testing/SKILL.md) |
| API do AI viết hoặc sửa | Test hình dạng response (Bước 4) | [ai-regression-testing](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/ai-regression-testing/SKILL.md) |
| Luồng trên trình duyệt | `playwright-cli` | [e2e-testing](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/e2e-testing/SKILL.md) |
| Code kiểm đầu ra của LLM: trích dẫn, số liệu, nhãn tin cậy, bộ lọc | Unit test, đầu ra LLM viết tay sẵn. **Không cần chạy LLM** | |
| Chất lượng câu trả lời của prompt, RAG, chatbot | Bộ đánh giá (Bước 5) | [eval-harness](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/eval-harness/SKILL.md) |
| Phân quyền, đầu vào độc | `nk-security`, rồi biến phát hiện thành test | |

Chọn loại rẻ nhất bắt được lỗi. Đừng dùng test trình duyệt cho thứ unit test bắt được.

### Soát đủ 7 tầng

Dùng khi tính năng sắp lên cho người dùng thật. Mỗi tầng ghi: **làm** (ca nào) hoặc **bỏ** (vì sao).

| Tầng | Áp dụng khi | Tối thiểu phải có |
|---|---|---|
| 1. Từng phần | Luôn luôn | Unit test phần vừa sửa |
| 2. Tích hợp | Từ hai phần nói chuyện với nhau | Gọi thật qua API tới CSDL tạm |
| 3. Luồng nghiệp vụ | Có người dùng thao tác | Luồng chính và một luồng lỗi, từ đầu tới cuối |
| 4. Hiệu năng | Đặc tả có ngưỡng, hoặc đụng truy vấn, vòng lặp, dữ liệu lớn | Đo trước và sau trên cùng dữ liệu. Chưa có ngưỡng → hỏi |
| 5. Bảo mật | Có đăng nhập, dữ liệu cá nhân, tiền, upload, LLM | `nk-security` |
| 6. Trình duyệt thật | Có giao diện | `playwright-cli`: console không có lỗi, không request hỏng ngoài dự kiến, ảnh chụp ở máy tính và điện thoại |
| 7. Dữ liệu và khôi phục | Có CSDL, migration, job chạy nền | Chạy migration trên bản sao, khôi phục thử một backup, ngắt giữa chừng rồi chạy lại |

> Ý 7 tầng lấy từ một bảng hướng dẫn trên mạng, chưa rõ tác giả. Cột "áp dụng khi" và "tối thiểu" tự viết.

Các link ở cột bên là bản gốc, có phần viết cho Next.js. Khác với skill này thì theo skill này.

## Bước 4 — Lỗi AI hay mắc

AI viết rồi tự soát thì mang theo cùng một điểm mù. Với code AI viết, luôn hỏi 6 câu:

1. **Hai nhánh có khớp nhau không?** Bản mock/sandbox và bản thật, cờ bật và tắt, phải trả cùng các trường.
2. **Trường mới có đi hết đường không?** Câu truy vấn → model → response → giao diện.
3. **Lúc lỗi có sót dữ liệu cũ không?** Màn hình báo lỗi mà vẫn hiện kết quả trước.
4. **Hỏng giữa chừng có quay lại được không?** Ghi được bước 1, lỗi ở bước 2 thì dữ liệu còn đúng không, làm lại có bị trùng không.
5. **Giá trị rỗng có bị che không?** `None`, danh sách rỗng, chuỗi trắng.
6. **Dịch vụ ngoài quá giờ hoặc trả rỗng thì người dùng thấy gì?**

Bug đã gặp thì luôn có test riêng, đặt tên theo bug đó.

## Bước 5 — App có LLM

- **Tách tầng:** test phần tìm tài liệu riêng (không cần gọi LLM), test phần trả lời riêng.
- **Người chấm, theo thứ tự ưu tiên:** code → luật/regex → LLM chấm → người. Dùng LLM chấm thì phải so với người chấm trên một mẫu nhỏ trước.
- **Chạy lặp:** câu phải từ chối, câu dính tiền hoặc quyền lợi, câu từng sai → chạy 3 lần, phải đúng **cả 3**. **Tắt cache trước**, nếu không 3 lần chỉ là 1 kết quả đọc lại.
- **Bộ câu:** câu thật, có đáp án người duyệt, có cả câu bot **phải từ chối**. Tách dev và test.
- **Để agent tự chạy lặp** sửa → test → sửa: đọc [loop-design-check](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/loop-design-check/SKILL.md) trước. Phải có điều kiện dừng máy chấm được, trần số vòng, và **agent viết code không được sửa bộ test**.
- **Báo số kèm khoảng tin cậy.** Theo dõi cả thời gian trả lời, không chỉ điểm.

## Bước 6 — Lời dặn cho người viết test

1. Test mới phải **đỏ** trước khi sửa code.
2. Xanh rồi thì **cố tình phá code** (đổi dấu so sánh, bỏ một điều kiện). Test vẫn xanh là test vô dụng.
3. Mock phải khó tính như đồ thật: sai tham số thì báo lỗi, có quá giờ, có trả rỗng.
4. Test lúc đỏ lúc xanh → tìm nguyên nhân, không chạy lại cho tới khi xanh.

## Kết quả giao

| Ưu tiên | Điều phải đúng | Nguồn | Loại test | Ca cụ thể | Đã có (`file:dòng`) / cần thêm |
|---|---|---|---|---|---|

Ưu tiên: **P1** đã thử và thấy sai thật, hoặc gây hại cho người dùng · **P2** chưa có test ở phần quan trọng · **P3** còn lại.

Sau đó:
- Ca đã lộ lỗi thật → `nk-fix`, vì test sẽ đỏ cho tới khi sửa code.
- Ca chỉ thiếu test → viết test theo bảng này rồi chạy.

Ghi rõ phần nào **không** test và vì sao.

### Báo cáo lỗi sau mỗi vòng

Ghi vào một file `.md` mỗi vòng, để vòng sau đọc lại mà sửa. Dừng khi hết lỗi nặng, tối đa 3 vòng; vẫn còn thì báo người dùng.

| Mã | Mức | Cách tái hiện | Mong đợi | Thực tế | Bằng chứng | Trạng thái |
|---|---|---|---|---|---|---|

Trạng thái: mới · đã sửa, chờ test lại · đã test lại xanh · không sửa (lý do).
