# 📘 Báo cáo: skill của repo này khác gì với skill của tác giả khác

[README](README.md) giới thiệu nhanh. [DANH-GIA](DANH-GIA.md) nhận xét skill của người khác. Trang này trả lời ba câu về **skill nằm trong repo này**:

1. Khác gì với skill của họ?
2. Tại sao lại viết riêng?
3. Nên dùng như thế nào?

> [!NOTE]
> Báo cáo dựa trên việc đọc và so sánh nội dung skill (tháng 12/2026). **Chưa có phép đo** nào cho thấy skill ở đây cho kết quả tốt hơn bản gốc. "Khác" nghĩa là phục vụ nhu cầu khác, không có nghĩa là "hơn".

## Tóm tắt

| Skill | Skill gần nhất của người khác | Khác ở điểm chính |
|---|---|---|
| [`nk-think`](#nk-think) | `brainstorming`, `grilling`, `antialgorithm` | Gom ba cách nghĩ vào một lượt hỏi |
| [`nk-feature`](#nk-feature) | `subagent-driven-development`, `implement` | Nối cả chuỗi từ ý tưởng tới commit |
| [`nk-fix`](#nk-fix) | `systematic-debugging`, `diagnosing-bugs` | Lo cả phần sau khi tìm ra lỗi |
| [`nk-review-ship`](#nk-review-ship) | `requesting-code-review`, `finishing-a-development-branch` | Soát hai lượt riêng, thêm bước bảo mật |
| [`nk-security`](#nk-security) | `security-review`, `agent-security-hardening` (ECC) | Một cửa vào cho web, app có LLM, MCP và hạ tầng |
| [`nk-test-plan`](#nk-test-plan) | `ai-regression-testing`, `eval-harness` (ECC) | Chọn loại test trước, không nhảy vào viết ngay |
| [`nk-memory`](#nk-memory) | `strategic-compact`, `growth-log` (ECC) | Chỉ rõ thông tin nào ghi vào đâu, không cài hook |
| [`nk-property-test`](#nk-property-test) | `rattle` | Dùng được cho Python, TypeScript, Java |
| [`nk-project-conventions`](#nk-project-conventions) | GitHub spec-kit, `writing-plans` | Có sẵn khuôn file tiếng Việt và cách làm nhóm |
| [`nk-handoff`](#nk-handoff) | `handoff` | Bắt buộc có bằng chứng, ghi cả cách đã thử mà hỏng |
| [`git-sync-helper`](#git-sync-helper) | `git-guardrails-claude-code` | Hướng dẫn cả quy trình, không chỉ chặn lệnh |
| [`nk-recap`](#nk-recap), [`nk-sheet-chitieu`](#nk-sheet-chitieu) | Không thấy skill tương tự trong số đã đánh giá | Giải quyết việc nhỏ, cụ thể |
| [4 skill `nk-quality`](#bốn-skill-trong-nk-quality) | Bản gốc của Addy Osmani | Rút gọn, viết lại bằng tiếng Việt |

## Tại sao không dùng luôn skill có sẵn?

Skill của các tác giả khác viết rất tốt, và repo này vẫn dựa vào chúng. Có bốn lý do để viết thêm:

1. **Nhiều skill cùng làm một việc.** Muốn làm rõ ý tưởng thì có ít nhất bốn skill. Cài hết thì Claude dễ gọi chồng, hỏi trùng, luật đá nhau. Repo này chọn một cái đứng ra lo từng việc.
2. **Thiếu phần nối.** Mỗi skill lo tốt một khâu, nhưng người dùng phải nhớ thứ tự gọi. `nk-feature`, `nk-fix`, `nk-review-ship` làm phần nối đó.
3. **Cần tiếng Việt.** Người dùng nói "bị lỗi", "mai làm tiếp", "soát lại giúp" thì skill cũng nên hiểu đúng cách nói đó.
4. **Giữ quyền quyết định cho người.** `nk-feature`, `nk-fix` và `nk-review-ship` đều dừng lại hỏi trước khi push. Có skill khác tự commit khi làm xong, ví dụ `implement`.

Đổi lại, viết riêng cũng có giá: khi bản gốc được cải tiến, repo này không tự hưởng theo mà phải đọc và cập nhật bằng tay.

## Cách dùng cả bộ

```mermaid
flowchart LR
    T["nk-think<br/>chốt hướng"] --> F["nk-feature<br/>làm tính năng"]
    X["nk-fix<br/>sửa lỗi"] --> R["nk-review-ship<br/>soát, phát hành"]
    F --> R
    R --> H["nk-handoff<br/>bàn giao nếu còn dở"]
```

- **Cứ nói bình thường.** "Trang này bị lỗi" là đủ để Claude nghĩ tới `nk-fix`.
- **Muốn chắc chắn thì gọi tên**, ví dụ `/nk-skills:nk-fix`.
- **Mỗi lúc chỉ một skill cầm lái.** `nk-feature` tự gọi `nk-think`, `git-sync-helper` đúng lúc, bạn không cần gọi thêm.
- **Việc nhỏ thì không cần skill nào.** Sửa một dòng mà chạy cả quy trình chỉ tốn thời gian.

---

## nk-think

**Làm gì:** giúp chốt thiết kế trước khi viết code.

**Khác gì**

| | `nk-think` | `brainstorming` | `grilling` | `antialgorithm` |
|---|---|---|---|---|
| Phân loại việc to hay nhỏ trước | Có | Có | Không | Không |
| Hỏi nhiều câu một vòng, kèm đáp án đề xuất | Có | Hỏi theo lối trò chuyện | Có | Không |
| Buộc gọi tên và tránh phương án mặc định | Có | Không phải trọng tâm | Không | Có, cho việc sáng tạo |
| Có bản xem trước trên trình duyệt | Không | Có | Không | Không |

**Tại sao viết riêng:** ba skill gốc bổ sung cho nhau, nhưng chạy cả ba thì bị hỏi ba lần. `nk-think` lấy ý chính của từng cái, viết lại thành một lượt. Nó **không gọi** ba skill kia. Phần tránh phương án mặc định cũng được đưa sang quyết định kỹ thuật, trong khi `antialgorithm` nói rõ là dành cho việc sáng tạo.

**Dùng thế nào**
- Nói: *"Phản biện giúp thiết kế này"*, *"Nên làm phần đăng nhập thế nào?"*
- Đồng ý với đáp án đề xuất thì chỉ cần trả lời "ok". Muốn khác thì sửa đúng câu đó.
- Kết thúc là một thiết kế đã chốt, chưa có dòng code nào.

**Khi nào nên dùng của họ:** cần xem hình mẫu giao diện trong lúc bàn (`brainstorming`), hoặc muốn luôn ghi lại thuật ngữ và quyết định vào dự án (`grill-with-docs`).

## nk-feature

**Làm gì:** dẫn một tính năng đi hết đường: chốt ý → spec → code → làm gọn → test → soát → commit.

**Khác gì:** `subagent-driven-development` và `implement` bắt đầu khi đã có plan hoặc spec. `nk-feature` bắt đầu từ lúc mới có ý tưởng. Thứ tự cũng có chủ đích: **làm gọn trước khi test**, vì test phải chạy trên bản code cuối cùng.

**Tại sao viết riêng:** từng khâu đã có skill tốt, nhưng không ai nhớ nổi thứ tự. Skill này là người điều phối, không thay thế các skill con.

**Dùng thế nào**
- Nói: *"Thêm tính năng xuất báo cáo Excel"*.
- Việc gọn, rõ ràng thì nó bỏ bước spec và vào thẳng phần code.
- Bạn được hỏi khi chốt thiết kế và trước khi push.

**Khi nào nên dùng của họ:** đã có plan chi tiết và nhiều task độc lập, muốn mỗi task có người làm và người soát riêng thì dùng `subagent-driven-development`.

**Cần có:** plugin `superpowers`, được cài kèm tự động.

## nk-fix

**Làm gì:** sửa bug từ gốc: tái hiện → tìm nguyên nhân → viết test bắt được lỗi → sửa → soát → commit.

**Khác gì:** `systematic-debugging` rất mạnh ở phần tìm nguyên nhân. `nk-fix` **gọi chính skill đó**, rồi lo tiếp phần sau: viết test chống tái phát, soát lại bản sửa, commit.

**Tại sao viết riêng:** tìm ra lỗi mới là nửa đường. Bản sửa cũng có thể gây lỗi mới, nên cần bước soát.

**Dùng thế nào**
- Nói: *"Bị lỗi khi lưu đơn hàng"* và dán thông báo lỗi. Càng nói rõ cách làm lại lỗi thì càng nhanh.
- Chỉ coi là xong khi có kết quả chạy thật.

**Khi nào nên dùng của họ:** lỗi lúc có lúc không, hoặc chạy chậm dần thì `diagnosing-bugs` của Matt Pocock hướng dẫn kỹ hơn về cách tái hiện.

## nk-review-ship

**Làm gì:** soát code rồi đưa lên.

**Khác gì:** tách thành **hai lượt riêng**, một lượt tìm lỗi sai (`/code-review`) và một lượt tìm chỗ thừa (`/simplify`), sau đó rà bảo mật, xét sẵn sàng production rồi mới push. Bước xét production viết lại từ `production-audit` của Affaan Mustafa: bỏ phần chấm điểm, giữ các câu phải có bằng chứng. `requesting-code-review` nhờ một reviewer độc lập xem chung một lượt. `finishing-a-development-branch` mạnh ở phần chọn merge, mở PR hay giữ nhánh.

**Tại sao viết riêng:** gộp "có đúng không" với "có gọn không" vào một lượt thì dễ bỏ sót một trong hai.

**Dùng thế nào**
- Nói: *"Code xong rồi, soát lại rồi đẩy lên giúp"*.
- Nếu lượt làm gọn có sửa code, test phải chạy lại.
- Luôn hỏi bạn trước khi push.

**Khi nào nên dùng của họ:** làm việc với nhiều nhánh, cần quyết định merge hay mở PR.

## nk-security

**Làm gì:** rà bảo mật cả hệ thống, chỉ đọc và báo cáo.

**Viết lại từ:** [ba skill trong ECC](DANH-GIA.md#ecc) của Affaan Mustafa: `security-review`, `agent-security-hardening`, `mcp-dependency-review`.

**Khác gì:** gộp ba skill thành một, chọn nhánh theo loại app. Bắt vẽ đường đi của dữ liệu không tin được trước khi tra checklist, và mỗi lỗi phải nói rõ ai khai thác được, bằng cách nào. Thêm nhánh hạ tầng (Docker, cổng mạng, script tự chạy) và lời cấm mở file `.env`.

**Tại sao viết riêng:** tên `security-review` của ECC trùng với lệnh có sẵn của Claude Code, và bản gốc có nhiều mẫu riêng cho Next.js, Supabase, Solana.

**Đã thử:** một lần trên một app hỏi đáp luật. Tìm ra một bộ lọc link bị lách được, đã xác nhận bằng cách chạy code thật.

**Khi nào nên dùng của họ:** cần mẫu code cụ thể cho Next.js hoặc Supabase.

## nk-test-plan

**Làm gì:** trả lời "test gì, bằng cách nào", rồi giao bảng ca test.

**Viết lại từ:** [bốn skill trong ECC](DANH-GIA.md#ecc): `ai-regression-testing`, `python-testing`, `e2e-testing`, `eval-harness`.

**Khác gì:** bản gốc là bốn tài liệu tra cứu dài. Bản này là quy trình: viết điều không được xảy ra, soát test đang có, chọn loại test rẻ nhất, rồi mới liệt kê ca. Ở app có LLM, bản này đòi câu quan trọng đúng **cả 3 lần**; bản gốc chấp nhận đúng 1 trong 3 cho một số loại.

**Đã thử:** một lần trên cùng app hỏi đáp luật. Lộ ra bộ kiểm số liệu bỏ sót cách viết "5 triệu đồng", "sáu tháng".

**Khi nào nên dùng của họ:** cần mẫu code pytest hoặc Playwright có sẵn.

## nk-memory

**Làm gì:** quyết định nhớ gì, ghi vào đâu, khi nào nén context, và rút bài học sau lỗi.

**Viết lại từ:** [hai skill trong ECC](DANH-GIA.md#ecc): `strategic-compact`, `growth-log`.

**Khác gì:** thêm bảng "cần nhớ tới khi nào thì ghi vào file nào", và bắt tìm bài học cũ trước khi ghi bài học mới. Bỏ phần cài hook của bản gốc.

**Hạn chế:** chưa thử trong dự án thật.

**Khi nào nên dùng của họ:** muốn có hook tự nhắc nén context.

## nk-property-test

**Làm gì:** thay vì viết vài ví dụ, bạn nêu quy tắc luôn đúng, máy tự sinh rất nhiều đầu vào để tìm chỗ sai rồi rút gọn về ca lỗi nhỏ nhất.

**Khác gì:** mượn cách nghĩ "hợp đồng" của [Rattle](DANH-GIA.md#rattle-và-antt), nhưng chạy bằng công cụ test quen thuộc: Hypothesis, fast-check, jqwik. Rattle chứng minh bằng toán học nên **bảo đảm mạnh hơn hẳn**. `nk-property-test` chỉ kiểm bằng mẫu.

**Tại sao viết riêng:** Rattle chỉ dùng được với code viết bằng ngôn ngữ Rattle, trên Linux. Đa số dự án không thể viết lại toàn bộ code, nhưng vẫn muốn tìm ra ca lỗi mà test ví dụ bỏ sót.

**Dùng thế nào**
- Nói: *"Test kỹ hàm định dạng tiền này"*.
- Hợp với hàm tính toán, chuyển đổi, đọc và ghi dữ liệu.
- Quy tắc phải lấy từ yêu cầu, đừng chép lại từ code, nếu không test sẽ sai y như code.

**Khi nào nên dùng của họ:** cần bảo đảm tuyệt đối và chấp nhận học ngôn ngữ mới. Cần chọn tổ hợp cấu hình để test thì dùng `pict-test-designer`.

## nk-project-conventions

**Làm gì:** bộ khung cho dự án mới: luật chung, spec, plan, danh sách việc, nhật ký tiến độ, sổ ghi bẫy.

**Khác gì:** trình tự làm việc theo [GitHub spec-kit](https://github.com/github/spec-kit). Phần thêm vào là khuôn file tiếng Việt, 8 câu hỏi khi mở dự án, luật làm nhóm, cách ghi bẫy để không vấp lại, và một script kiểm luồng tiền. `writing-plans` thì tập trung vào một việc: viết plan thật chi tiết.

**Tại sao viết riêng:** spec-kit cho quy trình, còn dự án thật cần thêm nhiều thứ quanh nó, ví dụ ai duyệt, đang làm tới đâu, lỗi nào từng gặp.

**Dùng thế nào**
- Nói: *"Bắt đầu dự án quản lý kho"*. Trả lời 8 câu hỏi trước khi viết bất cứ gì.
- Dự án nhỏ chỉ cần ba file: luật chung, nhật ký tiến độ, danh sách chờ duyệt.

**Khi nào nên dùng của họ:** nhóm quản lý việc bằng GitHub Issues thì `to-spec` và `to-tickets` tiện hơn.

**Hạn chế:** khá dài và có quan điểm riêng về cách trình bày. Nhóm đã có chuẩn thì nên theo chuẩn của nhóm.

## nk-handoff

**Làm gì:** ghi lại việc dở để phiên sau làm tiếp đúng chỗ.

**Khác gì**

| | `nk-handoff` | `handoff` của Matt Pocock |
|---|---|---|
| Nơi lưu | Trong thư mục dự án | Thư mục tạm của máy |
| Khuôn | Cố định, đủ mục | Tự do, rất gọn |
| Việc "đã xong" | Phải kèm bằng chứng | Không yêu cầu riêng |
| Cách đã thử mà hỏng | Có mục riêng | Không yêu cầu riêng |
| Gợi ý skill cho phiên sau | Không | Có |

**Tại sao viết riêng:** phiên sau hay lặp lại đúng cách đã hỏng, hoặc tin nhầm một việc chưa kiểm là đã xong. Hai mục bằng chứng và "đã thử nhưng không được" nhắm vào chuyện đó.

**Dùng thế nào**
- Nói: *"Dừng ở đây, mai làm tiếp"*.
- Bạn nhận một file và một đoạn prompt. Dán prompt vào phiên mới là xong.
- Phiên hiện tại không bị xóa. File bàn giao không tự commit.

**Khi nào nên dùng của họ:** chỉ cần ghi nhanh thì dùng `handoff`. Muốn tiến độ được ghi liên tục thì dùng `planning-with-files`.

## git-sync-helper

**Làm gì:** pull, commit, push đúng thứ tự, kiểm file nhạy cảm trước khi commit, không force push.

**Khác gì:** đây là **lời hướng dẫn**, còn `git-guardrails-claude-code` là **rào chắn thật** bằng hook. Rào chắn chặn được lệnh nguy hiểm nhưng không chỉ cách làm đúng, và mặc định chặn cả `git push` thường.

**Tại sao viết riêng:** lỗi hay gặp không chỉ là lệnh nguy hiểm, mà còn là quên lấy code mới về, commit nhầm file mật khẩu, hoặc xử lý xung đột vội vàng.

**Dùng thế nào**
- Nói: *"Đẩy code lên giúp"*, *"Push bị rejected"*.
- **Nên dùng cùng** `git-guardrails-claude-code`. Hai cái bổ sung cho nhau, không trùng.

**Hạn chế:** bước tìm file nhạy cảm chỉ dựa vào tên file và vài từ khóa, không thay được công cụ quét chuyên dụng như gitleaks.

## nk-recap

**Làm gì:** tóm tắt cả phiên trong đúng một dòng, phân biệt việc đã viết với việc đã chạy thử.

**Tại sao viết riêng:** cần một dòng để ghi nhật ký hoặc báo cáo nhanh, trong khi nhờ tóm tắt bình thường hay ra cả đoạn dài.

**Dùng thế nào:** nói *"Nãy giờ làm được gì?"*. Cần nhiều hơn một dòng thì dùng `nk-handoff`.

## nk-sheet-chitieu

**Làm gì:** dựng Google Sheet quản lý chi tiêu bằng tiền Việt: ngân sách, cảnh báo vượt, biểu đồ, tổng kết năm.

**Tại sao viết riêng:** các mẫu tham khảo dùng tiền tệ và định dạng ngày của tác giả, không phải của Việt Nam. Phần lớn không ghi license nên skill chỉ lấy ý tưởng và thiết kế lại. [Danh sách nguồn](plugins/nk-skills/skills/nk-sheet-chitieu/references/repo-ideas.md) có trong skill.

**Dùng thế nào**
- Nói: *"Làm sheet theo dõi chi tiêu"*. Đã có sheet cũ thì gửi link để sửa ngay trên đó.
- Cần bật kết nối Google Sheets trong Claude.

**Hạn chế:** phong cách và màu sắc theo sở thích cá nhân. Muốn khác thì nói ngay từ đầu.

## Bốn skill trong nk-quality

`doubt-driven-development`, `constraint-driven-development`, `source-driven-development` và `observability-and-instrumentation` là **của Addy Osmani**. Repo này chỉ chắt lọc và viết lại bằng tiếng Việt.

**Khác gì:** ngắn hơn nhiều. Bản gốc dài khoảng 1.500 đến 3.700 từ mỗi skill, bản ở đây khoảng 650 đến 850. Phần được giữ là quy trình và dấu hiệu làm sai. Phần được bỏ là danh sách các lý do hay dùng để bào chữa, cùng nhiều giải thích và ví dụ.

**Tại sao viết riêng:** để đọc nhanh hơn, tốn ít context hơn và dùng được bằng tiếng Việt.

**Dùng thế nào**

| Khi bạn | Gọi |
|---|---|
| Sắp làm việc khó quay lại: đổi database, sửa đăng nhập, phát hành | `doubt-driven-development` |
| Muốn dự án có ngưỡng chất lượng rõ ràng | `constraint-driven-development` |
| Dùng thư viện mà không chắc phiên bản | `source-driven-development` |
| Đưa dịch vụ cho người dùng thật | `observability-and-instrumentation` |

**Khi nào nên dùng của họ:** đọc tiếng Anh tốt và muốn bản đầy đủ thì [bản gốc](https://github.com/addyosmani/agent-skills) là lựa chọn tốt hơn.

## using-this-collection

**Làm gì:** không nhớ gọi skill nào thì gọi skill này. Nó chọn **một** skill và nói lý do.

**Khác gì:** `ask-matt` chỉ đường trong bộ của Matt Pocock. Skill này chỉ đường trong repo này, và có thêm luật tránh chạy chồng.

**Hạn chế:** luật tránh chạy chồng là lời dặn cho Claude, không phải khóa kỹ thuật.

---

## Giới hạn chung

- Chưa có bộ câu hỏi mẫu để đo xem Claude chọn đúng skill bao nhiêu phần trăm. Việc này nằm trong [roadmap](ROADMAP.md).
- Skill viết bằng tiếng Việt nên không hợp với nhóm chỉ dùng tiếng Anh.
- Skill là lời hướng dẫn. Việc cấm tuyệt đối thì cần hook, phân quyền hoặc CI.

Thấy chỗ nào so sánh chưa công bằng, hãy [góp ý](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=gop-y.yml).
