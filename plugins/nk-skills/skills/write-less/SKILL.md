---
name: write-less
description: "Cửa chống over-engineering — ép viết CODE TỐI THIỂU. Chạy \"thang 7 bậc\" TRƯỚC khi viết code mới (cần tồn tại? → có sẵn trong repo? → stdlib? → native? → dep đã cài? → 1 dòng được? → mới viết bản tối thiểu), và soát diff xem có phần thừa (component khi HTML đủ, dep khi stdlib đủ, trừu tượng hoá sớm). CHỦ ĐỘNG gọi khi: sắp viết code/tính năng mới, review \"code này có bị thừa/over-engineer không\", \"đơn giản hoá\", \"sao dài vậy\", thêm thư viện mới. Chỉ cắt code THỪA — không bao giờ cắt validation/xử lý lỗi/bảo mật."
metadata:
  author: "Nguyễn Khang"
---

# write-less — viết code tối thiểu (chống over-engineering)

> Chưng cất từ **[ponytail](https://github.com/dietrichgebert/ponytail)** (dietrichgebert) sang tiếng Việt. Triết lý: *"code tốt nhất là code bạn không viết"* — nhưng **lười có kỷ luật**: chỉ bỏ code thừa, KHÔNG bỏ bước hiểu vấn đề.

## 🪜 Thang 7 bậc — chạy TRƯỚC khi viết code

Sau khi **đã hiểu rõ vấn đề**, dừng ở bậc đầu tiên thoả mãn:

1. **YAGNI** — Thứ này có cần tồn tại không? (đừng làm cho tương lai chưa tới)
2. **Reuse** — Đã có sẵn trong codebase chưa? → dùng lại
3. **Stdlib** — Thư viện chuẩn của ngôn ngữ có sẵn không?
4. **Native** — Tính năng nền tảng/framework lo được không? (vd `<input type="date">` thay vì component date-picker)
5. **Dep đã cài** — Package đang có trong dự án làm được không? → đừng cài mới
6. **1 dòng** — Viết gọn 1 dòng được không?
7. **Tối thiểu** — Chỉ tới đây mới viết, và viết **bản chạy được nhỏ nhất**

> ⚠️ Thang này chạy **SAU** khi hiểu vấn đề, KHÔNG thay thế bước phân tích.

## 🛡️ Luật an toàn — KHÔNG BAO GIỜ cắt

"Lười" = hiệu quả, không phải cẩu thả. Dù tối giản tới đâu, luôn giữ:

- **Hiểu trọn vấn đề** trước khi leo thang
- **Validate input** ở ranh giới tin cậy (trust boundary)
- **Xử lý lỗi** chống mất dữ liệu
- **Bảo mật & accessibility**
- Hiệu chỉnh cho **phần cứng thật** (vd ràng buộc RAM 16GB)
- Tôn trọng **yêu cầu rõ ràng** đã chốt

## 🧭 Nguyên tắc

- **Xoá hơn thêm; nhàm chán thắng khôn lỏi** (boring > clever).
- **Diff chạy được ngắn nhất thắng** — nhưng chỉ *sau khi* hiểu vấn đề.
- Yêu cầu phức tạp → hỏi lại "thật sự cần gì?" trước khi dựng đồ to.
- Logic không tầm thường → 1 check nhỏ chạy được (assert/demo, **không cần framework**); one-liner tầm thường thì miễn.

## ✂️ Khi review diff — soi các bẫy over-engineer

- Dựng **component/class** khi vài dòng HTML/hàm là đủ
- **Cài dep mới** khi stdlib/dep-cũ làm được
- **Trừu tượng hoá sớm** (interface/generic/config) cho 1 use-case duy nhất
- Code cho tình huống **chưa xảy ra** (YAGNI)
- Bọc nhiều lớp wrapper không thêm giá trị

## 📝 Đánh dấu chỗ cố tình cắt ngắn

Khi cố ý làm gọn có giới hạn → để comment `ponytail:` nêu **trần hiện tại + đường nâng cấp**:

```
// ponytail: in-memory rate-limit; đủ cho 1 instance. Nâng lên KV/Redis khi scale đa instance.
```

## 🔗 Cách dùng trong quy trình

- **Trước khi build** (`nk-feature` Bước 3, hay bất cứ lúc nào sắp viết code) → chạy thang 7 bậc.
- **Khi review** (`nk-feature` Bước 4 / `nk-review-ship` Bước 2, cạnh `/simplify`) → soi bẫy over-engineer ở trên. `/simplify` dọn *sau khi viết*; `write-less` chặn *trước khi viết* + soi diff.
- Khớp **Điều 1 hiến pháp** (`nk-project-conventions`: KISS/YAGNI, ưu tiên tính năng sẵn có).
