---
name: nk-sheet-chitieu
description: "Chuyên gia dựng hoặc làm đẹp Google Sheet quản lý chi tiêu cá nhân bằng VND - bảng màu pastel chữ đen, bố cục theo chuẩn báo cáo doanh nghiệp/DA (hướng dẫn, dashboard KPI, báo cáo, cấu hình, dữ liệu thô), ngân sách theo danh mục có cảnh báo vượt, nhật ký thu chi, tổng hợp theo năm, chi định kỳ; kết hợp ý tưởng từ các repo mã nguồn mở. Dùng khi người dùng muốn tạo, làm đẹp, nâng cấp sheet quản lý chi tiêu / sổ thu chi / ngân sách cá nhân trên Google Sheets, hoặc nói \"sheet chi tiêu xấu quá\", \"làm sheet theo dõi tiền\". Cần connector Google Sheets."
metadata:
  author: "Nguyễn Khang"
---

# /nk-sheet-chitieu — Dựng sheet quản lý chi tiêu

Mục tiêu: sheet **đẹp, dễ nhìn, nhiều chức năng**, mọi số tổng hợp là **công thức** truy vết được. Thiết kế và công thức chi tiết nằm ở 2 file tham chiếu, đọc trước khi dựng:
- `references/layout-spec.md` — nguyên tắc bố cục, palette (chữ đen), 6 tab, cột, công thức mẫu, biểu đồ.
- `references/repo-ideas.md` — ý tưởng và chuẩn lấy từ đâu (repo, bài viết), license ra sao.

## Bước 0 — Điều kiện
1. Tìm công cụ Google Sheets (`ToolSearch`: `get_spreadsheet update_formulas update_spreadsheet`). **Không có → dừng**, bảo người dùng bật connector Google Sheets cho chat này. Không tự chuyển sang tải file .xlsx lên Drive khi chưa hỏi.
2. Đọc skill `anthropic-skills:google-workspace` và `references/sheets.md` của nó **trước khi ghi ô đầu tiên** (field mask, chỉ số 0-based, dấu `'` giữ text, cách `update_formulas` parse input).
3. Hỏi 1 câu nếu chưa rõ: **đã có sheet hiện tại chưa?**
   - Có link → sửa **tại chỗ**, giữ dữ liệu và quy ước sẵn có của họ; chỉ đổi style và thêm chức năng. Không tạo file mới thay cho việc sửa.
   - Chưa có → tạo mới theo spec.

## Mặc định đã duyệt (người dùng đã chốt)
Google Sheets · VND · bảng màu pastel của người dùng, **chữ đen** · có ngân sách theo danh mục · 6 tab theo thứ tự: **Hướng dẫn, Tổng quan, Theo năm, Chi định kỳ, Ngân sách, Giao dịch** (Hướng dẫn là tab README thêm theo chuẩn báo cáo DA). Người dùng đổi ý thì theo họ.

## Bước 1 — Dựng (mỗi tab đúng 1 lượt ghi + 1 lượt định dạng)
1. Drive `create_file` loại `application/vnd.google-apps.spreadsheet` (tên: "Quản lý chi tiêu cá nhân").
2. `update_spreadsheet` lần đầu: `addSheet` đủ 6 tab đúng thứ tự trên với `sheetId` tự chọn, xóa/đổi tên `Sheet1`, đặt `locale` = `vi_VN` và `timeZone` = `Asia/Ho_Chi_Minh` (fields `locale,timeZone`).
3. `update_formulas`: mỗi tab ghi cả khối (tiêu đề, nhãn, công thức) từ ô góc trên trái, thứ tự **Ngân sách → Giao dịch → Tổng quan → Theo năm → Chi định kỳ → Hướng dẫn** (tab Hướng dẫn cuối vì cần tham chiếu các ô kiểm tra).
4. `update_spreadsheet` lần cuối cho mọi thứ còn lại: định dạng, đóng băng hàng, ẩn đường lưới ở các tab trình bày, độ rộng cột, tên vùng (named range), dropdown, định dạng có điều kiện, banding, biểu đồ. Dùng `sheets_helper.py format` của skill google-workspace để tạo request.

## Quy tắc công thức
- Số tổng hợp luôn là công thức; **không gõ cứng kết quả** tính ở ngoài. Ngưỡng cảnh báo và ngân sách là ô nhập có nhãn.
- Nhật ký giao dịch tăng dần: dùng **dải mở** (`D4:D`), không dải cố định.
- Cột chia cho số có thể bằng 0 dùng `IF(mẫu=0,0,tử/mẫu)`.
- Nhãn chiều (tháng, loại, danh mục) nằm ở ô tiêu đề, công thức tham chiếu ô đó, không viết literal trong `SUMIFS`.

## Quy tắc trình bày
- Một font (Arial), một bộ style cho cả 6 tab; kiểm tra từng tab trước khi báo xong.
- **Chữ luôn màu đen `#000000`; chỉ dùng mã màu trong palette của `layout-spec.md`** (6 bảng màu người dùng cung cấp). Không tự thêm màu khác, không dùng chữ xanh hay đỏ.
- Chữ trong file: tiếng Việt, **không emoji**, không dùng gạch ngang dài, tên tab và tiêu đề cột nêu đúng nội dung.
- Chú giải màu nằm ở tab Hướng dẫn: ô nền vàng nhạt `#FCF5C7` là ô nhập liệu. Có **1 dòng ví dụ** ở Giao dịch, ghi rõ là ví dụ để người dùng xóa. Ngân sách mẫu chỉ là ví dụ, nói rõ trong ghi chú ô.
- Không ẩn hàng/cột; cần gọn thì dùng nhóm.

## Bước 2 — Kiểm tra trước khi báo xong
1. `get_values` toàn bộ vùng đã dựng: **không có** `#REF! #NAME? #VALUE! #DIV/0! #N/A #ERROR!`.
2. Đọc lưới công thức (`includeGridData`) + `sheets_helper.py cells --errors-only`; soát ô tính toán đang là công thức `=...`, không phải số gõ.
3. Ô **Kiểm tra tổng** ở tab Hướng dẫn phải là `Đạt`. Thử logic bằng dòng ví dụ: Tổng quan phải cộng đúng thu, chi, % dùng, trạng thái vượt/sắp hết/ổn.
4. Liệt kê tab thực tế, không để tab rỗng.
5. Báo trung thực: **mình không thấy màn hình**, nên màu sắc và bố cục chưa được xem bằng mắt. Mời người dùng mở xem rồi nhận xét; sửa trong cùng file, giữ nguyên link.

## Ranh giới
- Không xóa hoặc trash file nào người dùng không yêu cầu.
- Không sao chép code từ repo; chỉ lấy ý tưởng (xem `repo-ideas.md`).
- Không ghi số liệu thật của người dùng ra ngoài file (chat, log, commit).
- Có nhu cầu ngoài phạm vi (email nhắc tự động, nhập qua Google Form, ghi định kỳ tự động) → đề xuất như bước sau bằng Apps Script, chỉ làm khi được yêu cầu.
