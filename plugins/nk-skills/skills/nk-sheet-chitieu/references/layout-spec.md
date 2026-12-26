# Layout spec — sheet quản lý chi tiêu

Mặc định để dựng; người dùng đổi ý thì theo họ. Vị trí ô là gợi ý, giữ nhất quán giữa các tab.

## Nguyên tắc bố cục (chuẩn báo cáo doanh nghiệp và DA)
Nguồn trong `repo-ideas.md`. Áp dụng như sau:
1. **Thứ tự tab: Hướng dẫn, Tổng quan, Theo năm, Chi định kỳ, Ngân sách, Giao dịch.** Mở file là thấy trang giới thiệu rồi dashboard; cấu hình và dữ liệu thô nằm cuối.
2. **Tách vai trò từng tab:** Hướng dẫn (README + kiểm tra), Tổng quan (dashboard), Theo năm (báo cáo), Chi định kỳ (theo dõi), Ngân sách (cấu hình/tra cứu, nơi duy nhất nhập ngân sách), Giao dịch (dữ liệu thô). Không tạo tab tính toán riêng; công thức nằm ở tab hiển thị.
3. **Dashboard đọc từ trên xuống:** tiêu đề, bộ lọc, thẻ KPI, biểu đồ và bảng so sánh, chi tiết giao dịch cuối cùng. **5 đến 9 chỉ số**, ở đây là 6.
4. **Nhất quán:** thanh tiêu đề, ô bộ lọc, thẻ KPI và tiêu đề cột đặt cùng vị trí, cùng style ở mọi tab.
5. **Dữ liệu thô gọn (tidy):** 1 hàng tiêu đề ở hàng 1, mỗi cột 1 biến, mỗi hàng 1 giao dịch, 1 giá trị mỗi ô, ngày là kiểu ngày thật, không gộp ô, không công thức trong dữ liệu thô, không dùng màu làm tín hiệu (trạng thái nằm ở cột chữ).
6. **Một nguồn cho mỗi đầu vào:** ngân sách, ngưỡng, mục tiêu chỉ nhập 1 chỗ ở tab Ngân sách, công thức khác tham chiếu về đó. Đặt tên vùng: `NguongCanhBao`, `MucTieuTietKiem`, `ThangBatDau`, `DanhSachThang`, `DanhSachChon`.
7. **Kiểm tra tổng:** ô "Kiểm tra tổng" ở tab Hướng dẫn báo Đạt hoặc Cần xem lại, dựa trên các phép đối chiếu bên dưới.
8. **Không dùng màu làm tín hiệu duy nhất:** cột Trạng thái luôn có chữ (Ổn, Sắp hết, Vượt, Chưa đặt).

## Palette (6 bảng màu của người dùng, chữ đen)
Chỉ dùng các mã dưới đây. **Mọi chữ màu đen `#000000`**, kể cả ô nhập liệu; ô nhập phân biệt bằng nền.

| Vai trò | Hex |
|---|---|
| Nền trang, ô trống | `#FFFFFF` |
| Nền xen kẽ hàng, khung nhẹ | `#F9F6F2` |
| Thanh tiêu đề tab | `#809BCE` (chữ đen, đậm) |
| Tiêu đề khối và tiêu đề cột | `#95B8D1` (chữ đen, đậm) |
| Ô nhập liệu | `#FCF5C7` |
| Viền ô, đường kẻ | `#D1D1D1`; phụ `#E2E2E2` |
| Trạng thái Ổn | `#B8E0D2` |
| Trạng thái Sắp hết | `#FFEE93` |
| Trạng thái Vượt | `#FFC09F` (chữ đậm) |
| Trạng thái Chưa đặt | `#E2E2E2` |
| Thẻ KPI: Tổng thu / Tổng chi / Còn lại | `#B8E0D2` / `#FFC09F` / `#95B8D1` |
| Thẻ KPI: Tỷ lệ tiết kiệm / Chi TB ngày / Dự báo cuối tháng | `#FFEE93` / `#DDEDEA` / `#E8DFF5` |

Dãy màu biểu đồ (11 danh mục theo thứ tự): `#809BCE #95B8D1 #B8E0D2 #ADF7B6 #FFEE93 #FFC09F #EAC4D5 #E8DFF5 #A0CED9 #E8D1C5 #DAEAF6`. Cột "Ngân sách" `#B8E0D2`, cột "Đã chi" `#809BCE`. Đường biểu đồ dày 3px, thêm nhãn dữ liệu vì màu pastel nhạt trên nền trắng. Thang màu nhiệt (Theo năm): từ `#FFFFFF` đến `#95B8D1`, giữ chữ đen đọc được.

Màu API là `red/green/blue` 0 đến 1, đổi từ hex.

## Định dạng chung
- Font Arial 10; thanh tiêu đề 16 đậm; tiêu đề khối 11 đậm; giá trị thẻ KPI 20 đậm; chú thích 9.
- Tiền `#,##0` (locale `vi_VN` hiển thị `1.250.000`), tiêu đề cột ghi "(VND)". Phần trăm `0%`; mức thay đổi `+0%;-0%;0%`. Ngày `dd/mm/yyyy`; tháng `mm/yyyy`.
- Viền mảnh `#D1D1D1` quanh bảng; banding `#FFFFFF`/`#F9F6F2` cho bảng dữ liệu, dải chạy quá hàng cuối để dòng mới thừa hưởng.
- Ẩn đường lưới (`hideGridlines`) ở Hướng dẫn, Tổng quan, Theo năm; giữ ở Chi định kỳ, Ngân sách, Giao dịch.
- Đóng băng: Giao dịch hàng 1; các tab còn lại hàng tiêu đề. Độ rộng cột đủ để nhãn không bị cắt.
- Gộp ô chỉ dùng ở phần trình bày (thanh tiêu đề, thẻ KPI), không gộp trong bảng dữ liệu.
- Tùy chọn: bảo vệ các vùng công thức ở chế độ chỉ cảnh báo (`warningOnly`).

## Tab 1 — Hướng dẫn
- Thanh tiêu đề "Quản lý chi tiêu cá nhân".
- Khối **Mục đích** (2 dòng) và **Cách dùng** (3 bước: chỉnh Ngân sách; nhập giao dịch ở tab Giao dịch; chọn tháng ở Tổng quan).
- **Chú giải màu:** ô nền `#FCF5C7` là ô nhập liệu; 3 màu trạng thái và ý nghĩa.
- **Nguồn dữ liệu:** tự nhập. **Cập nhật lần cuối:** ô nhập dạng chữ, không dùng `TODAY()`. **Lịch sử thay đổi:** bảng Ngày | Thay đổi, có sẵn 1 dòng "Tạo file".
- **Kiểm tra tổng:** `Đạt` khi cả 3 phép kiểm tra bên dưới đúng, ngược lại `Cần xem lại`, kèm 3 ô con hiện từng phép:
  1. Không có giao dịch thiếu ngày, loại, danh mục hoặc số tiền.
  2. Tổng cột Đã chi của bảng danh mục cộng chi không có ngân sách bằng Tổng chi của tháng đang xem.
  3. Mọi danh mục trong Giao dịch đều có trong danh sách chọn ở Ngân sách.

## Tab 2 — Tổng quan (dashboard)
Từ trên xuống:
1. **Thanh tiêu đề** `#809BCE`.
2. **Dải bộ lọc:** `A2` nhãn "Tháng xem", `B2` ô nhập, dropdown lấy từ `DanhSachThang`.
3. **6 thẻ KPI** trải ngang, mỗi thẻ gồm nhãn, giá trị lớn, dòng so sánh nhỏ; làm 1 thẻ cho chuẩn rồi nhân bản.
   - Tổng thu, Tổng chi: dòng so sánh là % thay đổi so với tháng trước.
   - Còn lại = thu trừ chi.
   - Tỷ lệ tiết kiệm = `IF(thu=0,0,(thu-chi)/thu)`; dòng so sánh ghi mục tiêu từ `MucTieuTietKiem`.
   - Chi trung bình mỗi ngày và Dự báo chi cuối tháng: tháng hiện tại chia theo số ngày đã qua (dùng `TODAY()`, ghi chú rằng ô đổi theo ngày), tháng đã đóng dùng số thực tế. Dòng so sánh của Dự báo là % so với tổng ngân sách.
   - Tổng thu/chi dùng `SUMIFS` theo khoảng ngày: `Giao dịch!A2:A >= $B$2` và `< EDATE($B$2,1)`, cộng điều kiện Loại tham chiếu ô nhãn Thu/Chi.
4. **Bảng ngân sách theo danh mục** (khối tiêu đề `#95B8D1`): Danh mục | Ngân sách | Đã chi | Còn lại | % dùng | Tiến độ | Trạng thái, 1 hàng tổng ở cuối.
   - Danh mục, Ngân sách tham chiếu tab Ngân sách; Đã chi = `SUMIFS` theo danh mục, loại Chi, khoảng ngày của tháng xem.
   - % dùng = `IF(ngân sách=0,0,đã chi/ngân sách)`.
   - Tiến độ: `SPARKLINE(% dùng,{"charttype","bar";"max",1;"color1","#809BCE"})`.
   - Trạng thái: `Chưa đặt` khi ngân sách 0; `Vượt` khi > 100%; `Sắp hết` từ `NguongCanhBao` đến 100%; `Ổn` còn lại. Định dạng có điều kiện tô theo chữ ở cột này.
5. **Biểu đồ** bên phải bảng: cột nhóm "Ngân sách và Đã chi" theo danh mục; vòng tròn "Cơ cấu chi tiêu" của Đã chi. Dữ liệu là tham chiếu bảng danh mục, không dán số.
6. **10 giao dịch gần nhất của tháng** (chi tiết, cuối trang): `=ARRAY_CONSTRAIN(SORT(FILTER(Giao dịch!A2:E, Giao dịch!A2:A>=$B$2, Giao dịch!A2:A<EDATE($B$2,1)),1,FALSE),10,5)`. Kiểm tra sau khi ghi.
7. **Kiểm tra dữ liệu** (khối nhỏ cuối trang): số giao dịch thiếu trường, tổng chi của danh mục chưa có ngân sách trong tháng.

## Tab 3 — Theo năm (báo cáo)
- Thanh tiêu đề; `B2` ô nhập **Năm**.
- Hàng tiêu đề: Danh mục | T1 … T12 | Cả năm. T1…T12 là công thức `DATE($B$2,n,1)` định dạng `mm/yyyy`, làm nhãn cho `SUMIFS` khoảng ngày (`>=` đầu tháng, `<EDATE(đầu tháng,1)`).
- Thân bảng: chi theo danh mục × tháng; cuối bảng: Tổng chi, Tổng thu, Tiết kiệm, Tỷ lệ tiết kiệm. Thang màu nhiệt cho vùng chi.
- Biểu đồ đường: Tổng chi và Tổng thu theo tháng.

## Tab 4 — Chi định kỳ
- Thanh tiêu đề; bảng từ hàng 4: Tên khoản | Danh mục | Số tiền (VND) | Chu kỳ (Hằng tháng, Hằng quý, Hằng năm) | Ngày đến hạn | Kỳ đến hạn kế tiếp | Còn lại (ngày) | Nhắc | Đang dùng (ô tick). Ô nhập nền `#FCF5C7`.
- Kỳ kế tiếp và Còn lại là công thức. Nhắc: `Sắp đến hạn` khi còn ≤ 7 ngày, `Quá hạn` khi âm, còn lại để trống; tô màu theo màu trạng thái.
- Cuối bảng: **Quy đổi theo tháng** của khoản đang dùng (hằng quý chia 3, hằng năm chia 12) bằng `SUMPRODUCT`.
- Sheet không tự ghi giao dịch; người dùng ghi tay vào tab Giao dịch. Tự động hóa thì đề xuất Apps Script ở bước sau.

## Tab 5 — Ngân sách (cấu hình, tra cứu)
Thanh tiêu đề rồi các khối từ hàng 4:
- **Danh mục chi và ngân sách** `A4:D15`: Danh mục | Nhóm | Ngân sách tháng (VND) | Ghi chú. 11 danh mục: Ăn uống, Nhà ở, Đi lại, Hóa đơn, Sức khỏe, Học tập, Giải trí, Mua sắm, Gia đình, Tiết kiệm, Khác. Nhóm: Thiết yếu, Linh hoạt, Tiết kiệm. Ngân sách mẫu là giá trị ví dụ, ghi rõ ở ghi chú ô tiêu đề cột C là cần sửa.
- **Nguồn thu** `F4:F9`: Lương, Thu nhập thêm, Lãi, Quà tặng, Thưởng, Khác.
- **Thiết lập** `H4:I7`: Ngưỡng cảnh báo (80%), Mục tiêu tỷ lệ tiết kiệm (20%), Tháng bắt đầu theo dõi (ngày mùng 1). Cả 3 là ô nhập, có tên vùng.
- **Danh sách tháng** `K4:K40`: hàng đầu = Tháng bắt đầu theo dõi, các hàng sau `=EDATE(ô trên,1)`. Nguồn dropdown cho Tổng quan.
- **Danh sách chọn gộp** `M4:M20`: danh mục cộng nguồn thu, tự cập nhật. Nguồn dropdown cột Danh mục ở Giao dịch. Nhóm lại, không ẩn.

## Tab 6 — Giao dịch (dữ liệu thô)
- Hàng 1 là tiêu đề duy nhất: Ngày | Loại | Danh mục | Số tiền (VND) | Ghi chú. Dữ liệu từ hàng 2, một hình chữ nhật liền, không gộp ô, không công thức.
- Kiểm tra dữ liệu: Ngày chỉ nhận ngày; Loại là danh sách `Thu`, `Chi`; Danh mục lấy từ `DanhSachChon`; Số tiền chỉ nhận số lớn hơn 0. Chỉ Ghi chú được để trống.
- 1 dòng ví dụ ở hàng 2 ghi "Ví dụ, xóa dòng này" trong Ghi chú. Mọi công thức ở tab khác dùng dải mở `Giao dịch!A2:A`.
