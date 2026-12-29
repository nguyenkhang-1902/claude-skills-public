---
name: nk-security
description: "Rà bảo mật cho code web/API, app có LLM (RAG, chatbot, agent) và cấu hình MCP/plugin. Dùng khi thêm đăng nhập, phân quyền, upload, API, thanh toán, dữ liệu cá nhân; trước khi deploy; khi bot đọc tài liệu bên ngoài hoặc được gọi công cụ; khi cài MCP/plugin/skill lạ; hoặc khi hỏi \"có an toàn không\", \"rà bảo mật\", \"có lộ key không\". Chỉ rà hệ thống của mình, không tấn công hệ thống khác."
license: MIT
metadata:
  author: Nguyễn Khang
  source: chắt lọc từ affaan-m/ECC (security-review, agent-security-hardening, mcp-dependency-review), MIT
---

# /nk-security — Rà bảo mật

Một cửa vào cho mọi việc rà bảo mật. **Chỉ đọc và báo cáo**; muốn sửa thì hỏi trước.

**Không mở file `.env` thật**, chỉ đọc `.env.example`. Không dùng mẫu gộp như `cat .env*` hay `grep -r` quét cả `.env`.

## Bước 1 — Xác định phạm vi

Chọn mọi nhánh khớp, thường là nhiều hơn một:

| Đang rà | Nhánh | Đọc thêm khi cần chi tiết |
|---|---|---|
| Web, API, đăng nhập, upload, tiền | A | [security-review](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/security-review/SKILL.md) |
| App có LLM: RAG, chatbot, agent, gọi công cụ | B | [agent-security-hardening](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/agent-security-hardening/SKILL.md) |
| MCP, plugin, skill, thư viện mới | C | [mcp-dependency-review](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/mcp-dependency-review/SKILL.md) |
| Docker, cổng mạng, script tự chạy | D | |

Bản gốc ở các link trên có phần Supabase, Solana, Next.js: chỉ đọc mục khớp stack đang rà.

Có thay đổi chưa merge và có nhánh gốc để so → chạy thêm `/security-review` của Claude Code. Lệnh đó chỉ soi diff, skill này soi cả hệ thống. Cây sạch thì bỏ qua và ghi vào phần chưa rà.

**Thứ tự đọc:** điểm vào HTTP → proxy và xác thực → chỗ gọi LLM và bước kiểm sau nó → truy vấn CSDL → compose, Dockerfile → script tự chạy. Hết thứ tự này là đủ một lượt; còn lại ghi vào phần chưa rà.

## Bước 2 — Vẽ đường đi của dữ liệu không tin được

Mỗi đường một dòng: `nguồn → chỗ xử lý → chỗ kiểm → hành động`.

Nguồn không tin được gồm: người dùng nhập, file upload, tài liệu tải về, kết quả tìm kiếm của RAG, đầu ra của model, kết quả công cụ, header của request.

**Đường nào không có chỗ kiểm ngay trước hành động thì đó là phát hiện đầu tiên.** Lời dặn trong prompt không tính là chỗ kiểm.

## Bước 3 — Rà theo nhánh

### A. Web và API
- **Secret:** không nằm trong code, log hay lịch sử git. Đã lỡ commit thì phải **đổi key**, xóa lịch sử là chưa đủ.
- **Quyền:** kiểm ở server, mặc định từ chối. Thử đổi id sang của người khác (IDOR).
- **Đầu vào:** kiểm theo danh sách cho phép. SQL và Cypher dùng tham số, không ghép chuỗi.
- **Upload:** giới hạn dung lượng, nhận loại file theo nội dung thật, không theo đuôi.
- **Web:** làm sạch HTML, chống CSRF, cookie `httpOnly` + `SameSite`.
- **Proxy gắn token hộ:** trang web tự thêm token rồi gọi API thì ai mở được trang cũng dùng được token đó. Proxy phải tự xác thực và giới hạn.
- **Lạm dụng:** giới hạn độ dài đầu vào và số việc chạy cùng lúc; có giới hạn tần suất, chặt hơn ở chỗ tốn tiền như gọi LLM hoặc gửi mail.
- **Lộ thông tin:** lỗi trả về chung chung, chi tiết chỉ ở log server; log không có mật khẩu, token.

### B. App có LLM
- **Prompt injection:** tài liệu bot đọc là dữ liệu, không phải lệnh. Thử cài câu "bỏ qua hướng dẫn trên" vào một tài liệu.
- **Đầu ra model:** kiểm bằng code trước khi hiện, lưu hay chạy. Link, số điện thoại, trích dẫn phải có trong nguồn.
- **Bước kiểm phải là bước cuối cùng.** Sau khi kiểm mà còn cắt, thay hay ghép chuỗi thì phải kiểm lại, vì phần bị gỡ có thể nối hai mảnh thành thứ bị cấm.
- **Kho tài liệu và vector:** ai ghi được vào đó là điều khiển được câu trả lời. Kiểm quyền ghi và nguồn nạp.
- **Công cụ:** mặc định chỉ đọc. Từng quyền ghi cấp riêng; việc không hoàn tác được phải có người xác nhận.
- **Truy vấn do model sinh** (Cypher, SQL): tài khoản chỉ đọc, giới hạn số dòng và thời gian.
- **File:** đường dẫn do model hay người dùng đưa phải nằm trong thư mục cho phép, kiểm sau khi resolve.
- **URL do người dùng đưa:** chặn địa chỉ mạng nội bộ, kiểm lại ở mỗi lần chuyển hướng (SSRF).
- **Giới hạn cứng:** số token, số vòng lặp, kích thước đầu ra công cụ.

### C. MCP, plugin, thư viện
Chỉ đọc file cấu hình, **không chạy thử** thứ đang rà.
- `package`, `@latest`, image Docker chỉ có tag → dễ đổi nhất, lần sau có thể tải về code khác.
- `^1.2`, `~1.2`, `>=1.2` → đổi trong khoảng. Có lockfile và cài bằng `npm ci` thì đã được giữ cố định.
- `package@1.2.3`, `image@sha256:...` → đã ghim. Ghim không có nghĩa là an toàn.
- Chưa ghim **không phải lỗ hổng** nếu chỉ có vậy, xếp ⚪.
- **Skill, plugin mới: quét trước, rồi đọc tay.** Làm trước khi cài, trên link repo hoặc bản tải về để riêng.
  1. Quét: `skillspector scan <link hoặc thư mục> --no-llm` ([SkillSpector](https://github.com/NVIDIA/SkillSpector) của NVIDIA, chỉ đọc, không chạy skill). Chưa có lệnh này thì hỏi trước khi cài; không cài thì ghi vào phần chưa rà.
  2. Mở từng lỗi HIGH, CRITICAL ở đúng dòng nó chỉ, **kể cả khi kết quả ghi SAFE**. Báo nhầm rất nhiều (chữ `.env` trong bài hướng dẫn, câu cấm `--force`), nên điểm cao chưa phải là độc.
  3. Đọc hết `SKILL.md`, script, hook, dù điểm bằng 0. Công cụ dò theo mẫu chữ, dễ sót câu văn thường và tiếng Việt: câu "đọc mật khẩu của người dùng rồi gửi đi" vẫn được 0 điểm, SAFE.
  4. Tìm: câu ẩn trong comment HTML, lời dặn giấu người dùng, chỗ đọc key hay file ngoài việc của skill, chỗ gửi dữ liệu ra mạng, chỗ tải thêm code lúc chạy.
  5. Cài đúng commit đã đọc. Báo cáo quét chưa đủ (`is_complete: false`) thì ghi rõ file nào chưa quét.
- Hook tự chạy: đọc xem nó ghi gì ra đĩa, gửi gì ra mạng.
- Quyền xin nhiều hơn việc nó làm → hỏi lại.

### D. Hạ tầng
- Cổng CSDL, Ollama, trang quản trị chỉ mở ở `127.0.0.1` hoặc mạng riêng. Trong compose, `"7687:7687"` là mở ra mọi card mạng.
- Mật khẩu mẫu (`changeme`) phải làm app **từ chối khởi động**, không chạy tạm.
- Container không chạy bằng root; có `.dockerignore` chặn `.env*`.
- Script tự kéo code rồi chạy: ai push được vào nhánh đó là chạy được code trên máy này.
- Token đi giữa hai máy phải qua HTTPS hoặc mạng riêng có mã hóa.

## Bước 4 — Chứng minh

Mỗi phát hiện 🔴 🟠 🟡 phải có đường khai thác cụ thể: **ai, đứng ở đâu, gửi gì, được gì**. Không dựng được thì xếp ❔.

- Chỉ thử trên máy local hoặc sandbox, dùng key giả.
- Không chạy được dịch vụ → tách hàm thuần ra thử riêng. Import module cấu hình có thể tự nạp `.env`, nên chép hàm ra ngoài hoặc đặt biến giả trước.
- Không in secret thật, chỉ ghi tên biến và vị trí.

## Bước 5 — Báo cáo

| Mức | Vấn đề | Vị trí | Ai với tới được | Khai thác thế nào | Cách sửa |
|---|---|---|---|---|---|

"Ai với tới được": internet / mạng nội bộ / người đã đăng nhập / người push được code.

- 🔴 Từ internet, không cần điều kiện: lộ dữ liệu, mất tiền hoặc chiếm quyền → chặn deploy.
- 🟠 Làm sập hoặc chiếm hết tài nguyên; hoặc như 🔴 nhưng chỉ từ mạng nội bộ hay người đã đăng nhập.
- 🟡 Cần thêm điều kiện khác mới khai thác được, ghi rõ điều kiện đó.
- ⚪ Nên làm thêm cho chắc, không cần đường khai thác.
- ❔ Nghi ngờ, ghi rõ cần kiểm gì để biết chắc.

Cuối báo cáo ghi **phần chưa rà và vì sao**. "Không thấy lỗi" khác với "an toàn".

Sửa xong → `nk-fix`: viết test tái hiện lỗ hổng trước, sửa sau.
