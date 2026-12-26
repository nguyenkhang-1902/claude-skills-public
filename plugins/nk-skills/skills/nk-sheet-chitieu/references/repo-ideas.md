# Ý tưởng lấy từ repo (không chép code)

Nội dung dưới đây dựa trên trang repo đã đọc, không phải toàn bộ mã. Phần lớn repo **không ghi license**, nên chỉ lấy ý tưởng và tự thiết kế lại; không sao chép công thức, file hay mã.

| Repo | License | Lấy ý tưởng gì | Đã dùng ở đâu trong spec |
|---|---|---|---|
| [edwincaceres24/personal-expenses-dashboard](https://github.com/edwincaceres24/personal-expenses-dashboard) (Apps Script + Sheet) | trang không ghi | Hạn mức chi theo % thu nhập; ngân sách theo danh mục với trạng thái on track / ahead of pace / over budget / no budget; dự báo tổng chi cuối tháng; kiểm tra chất lượng dữ liệu (số tiền không hợp lệ, chi không có ngân sách); xu hướng 6 tháng | Cột Trạng thái, dự báo cuối tháng, khối Kiểm tra dữ liệu, tab Theo năm |
| [Themyui/Excel-Budget-tracker](https://github.com/Themyui/Excel-Budget-tracker) (Excel) | trang không ghi | KPI: tổng thu, tổng chi, tiết kiệm, tỷ lệ tiết kiệm; nhập giao dịch bằng dropdown loại và danh mục; bộ biểu đồ cột theo danh mục, đường theo tháng, tròn thu so với chi; bộ lọc theo tháng, loại, danh mục | Hàng chỉ số, dropdown ở Giao dịch, bộ biểu đồ Tổng quan |
| [RobisonTorres/Personal_Finance](https://github.com/RobisonTorres/Personal_Finance) (Excel, 6 sheet) | trang không ghi | Nhập **một dòng** là mọi bảng và biểu đồ tự cập nhật; tách sheet cấu hình danh mục khỏi sheet giao dịch; sheet phân tích theo mô tả giao dịch | Cấu trúc Giao dịch là nguồn duy nhất; Ngân sách là sheet cấu hình |
| [nayanmehta03/spendwise-gas](https://github.com/nayanmehta03/spendwise-gas) (Apps Script) | **MIT** | Chi trung bình mỗi ngày; so sánh các tháng; khoản định kỳ (tiền thuê nhà, đăng ký, trả góp) có ngày đến hạn và nhắc trước | Chỉ số Chi trung bình mỗi ngày, tab Chi định kỳ |

## Chuẩn và repo cho bố cục báo cáo, file và sheet báo cáo

Dùng để định hình bố cục chuẩn doanh nghiệp/DA trong `layout-spec.md`. Thông tin lấy từ trang repo hoặc bài viết đã đọc.

| Nguồn | Loại / license | Dùng cho |
|---|---|---|
| [FAST Standard](https://www.fast-standard.org/) | Chuẩn thiết kế bảng tính, không phải repo GitHub | Sắp tab theo vai trò (Input, Foundation, Calculation, Presentation); mỗi hàng 1 mục đích; mỗi đầu vào 1 nguồn duy nhất; tab Control chứa các phép kiểm tra. Có phản biện rằng tách quá cứng làm lặp dòng nên chỉ coi là hướng dẫn, vì vậy skill không tạo tab tính toán riêng |
| [Data Organization in Spreadsheets](https://www.tandfonline.com/doi/full/10.1080/00031305.2017.1375989) (Broman và Woo) và [bài học Data Carpentry trên GitHub](https://datacarpentry.github.io/spreadsheets-socialsci/01-format-data.html) | Bài báo và giáo trình | Tab dữ liệu thô: 1 hàng tiêu đề, 1 hình chữ nhật, 1 giá trị mỗi ô, ngày chuẩn, không gộp ô, không dùng màu làm dữ liệu |
| [Hướng dẫn thiết kế dashboard (DataCamp)](https://www.datacamp.com/tutorial/dashboard-design-tutorial), [Analyst Toolkit](https://www.analysttoolkit.com/dashboard-design-best-practices-for-analysts/) | Bài viết | Bố cục từ trên xuống KPI, xu hướng, chi tiết; 5 đến 9 chỉ số; thẻ KPI gồm nhãn, giá trị, so sánh; tab README đứng đầu; thứ tự README, Dashboard, tính toán, tra cứu, dữ liệu |
| [jmcnamara/XlsxWriter](https://github.com/jmcnamara/XlsxWriter) | BSD-2-Clause, thư viện Python tạo file .xlsx | Dự phòng khi cần xuất file Excel báo cáo (biểu đồ, định dạng có điều kiện, dropdown, bộ lọc). Skill này dựng thẳng trên Google Sheets nên không cần |
| [robin900/gspread-formatting](https://github.com/robin900/gspread-formatting) | MIT, định dạng Google Sheets qua gspread | Dự phòng nếu phải dựng bằng Python thay connector: định dạng ô, quy tắc có điều kiện, dropdown, đóng băng, độ rộng cột, gom nhiều lệnh vào 1 `batchUpdate` |
| [dream-num/Univer](https://github.com/dream-num/univer) | Apache-2.0; định dạng có điều kiện và kiểm tra dữ liệu là mã nguồn mở, biểu đồ và pivot thuộc bản Pro trả phí | Chỉ tham khảo, không dùng |

## Chưa dùng, nên để bước sau (cần Apps Script, chỉ làm khi người dùng yêu cầu)
- Nhập chi tiêu nhanh qua Google Form (edwincaceres24) hoặc lệnh chat (spendwise-gas).
- Tự ghi khoản định kỳ vào ngày đến hạn, email nhắc và báo cáo tuần (spendwise-gas).
- Bộ lọc slicer theo tháng/loại/danh mục (Themyui) nếu người dùng thích lọc trực tiếp trên bảng.

## Đã bỏ qua
- `MatthewCalligaro/PersonalFinanceSpreadsheet`: theo kết quả tìm kiếm dùng GPL-3.0 (copyleft), chưa xem nội dung; tránh để khỏi vướng nghĩa vụ license.
- Đơn vị tiền, múi giờ và định dạng ngày của các repo là của tác giả (PEN, MM-DD-YYYY...); sheet này dùng VND và `dd/mm/yyyy`.
