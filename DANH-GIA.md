# 🔎 Đánh giá skill của các tác giả khác

Trang này trả lời hai câu: **skill dùng để làm gì** và **có nên tải không**.

> [!NOTE]
> Đây là ý kiến riêng của repo này, dựa trên việc đọc nội dung skill và hook ở đúng phiên bản được ghim (tháng 12/2026). Đây **không phải** kết quả đo hiệu năng hay kiểm tra bảo mật. Tác giả thấy chỗ nào chưa đúng, xin [góp ý](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=gop-y.yml).

| Ký hiệu | Nghĩa |
|---|---|
| ✅ **Nên tải** | Hữu ích cho phần lớn người viết code |
| 🟡 **Tùy nhu cầu** | Tốt khi bạn đúng là cần việc đó |
| ⏸️ **Chưa cần** | Trùng với thứ đã có, hoặc chỉ hợp một nhóm nhỏ |

Cài plugin là cài **toàn bộ** skill bên trong. Cột đánh giá ở từng skill giúp bạn biết nên dùng cái nào sau khi cài.

## Tóm tắt

| Plugin | Tác giả | Nên tải? | Hợp với ai | Lưu ý trước khi cài |
|---|---|---|---|---|
| [superpowers](#superpowers) | Jesse Vincent | ✅ | Người muốn làm việc bài bản: plan, TDD, debug | Đã cài kèm `nk-skills`. Có hook lúc mở phiên |
| [mattpocock-skills](#mattpocock-skills) | Matt Pocock | ✅ | Người làm dự án có issue, spec, ticket | Nhiều skill cần chạy bước cấu hình trước |
| [ui-ux-pro-max](#ui-ux-pro-max) | nextlevelbuilder | 🟡 | Người làm giao diện, thương hiệu | 7 skill tự bật. Cần Python để tra cứu |
| [planning-with-files](#planning-with-files) | OthmanAdi | 🟡 | Việc dài qua nhiều phiên | Hook chạy ở hầu hết thao tác |
| [pict-test-designer](#pict-test-designer) | omkamal | 🟡 | Người test chức năng có nhiều tùy chọn | Cần cài thư viện `pypict` |
| [rattle và antt](#rattle-và-antt) | Anthropic | ⏸️ | Người nghiên cứu chứng minh chương trình | Đã có `nk-property-test` tương tự. Phải viết bằng ngôn ngữ riêng, chỉ chạy trên Linux |
| [caveman](#caveman) | Julius Brussee | ⏸️ | Người thích câu trả lời thật ngắn | **Tự bật chế độ nói ngắn sau khi cài** |

### Đã có skill tương tự trong repo này

Nếu đã cài `nk-skills`, bạn có sẵn các skill bên trái. Chỉ tải thêm bên phải khi cần đúng phần khác biệt. So sánh chi tiết nằm trong [báo cáo](BAO-CAO.md).

| Đã có | Skill tương tự của tác giả khác | Khi nào vẫn nên tải thêm |
|---|---|---|
| `nk-think` | `brainstorming`, `grilling`, `grill-me`, `grill-with-docs` | Muốn dùng bản gốc tiếng Anh, hoặc muốn luôn ghi lại thuật ngữ và quyết định (`grill-with-docs`) |
| `nk-fix` | `diagnosing-bugs` | Bug khó tái hiện hoặc lỗi hiệu năng |
| `nk-property-test` | [`rattle`](#rattle-và-antt) | Cần **chứng minh** chương trình đúng, không chỉ kiểm bằng nhiều mẫu |
| `nk-handoff` | `handoff`, `planning-with-files` | Muốn tiến độ được ghi liên tục, không chỉ lúc bàn giao (`planning-with-files`) |
| `nk-project-conventions` | `to-spec`, `to-tickets`, `writing-plans` | Muốn đẩy spec và ticket thẳng lên GitHub Issues (`to-spec`, `to-tickets`) |
| `using-this-collection` | `ask-matt` | Đang dùng nhiều skill của Matt Pocock |

---

## superpowers

**Tác giả:** [Jesse Vincent](https://github.com/obra/superpowers) · MIT · 15 skill · ✅ **Nên tải**

Bộ quy trình viết code có kỷ luật, viết rất kỹ. Đổi lại, nó khá nghiêm: việc nhỏ cũng dễ bị kéo vào quy trình dài. Nếu dùng cùng `nk-skills`, hãy để `nk-think` lo phần suy luận thay cho `brainstorming` để tránh hỏi hai lần.

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `systematic-debugging` | Tìm căn nguyên trước khi sửa bug | ✅ Rất đáng dùng, `nk-fix` dựa vào skill này |
| `test-driven-development` | Viết test đỏ trước, code sau | ✅ Kỷ luật rõ ràng, nhưng nghiêm với code thử nghiệm |
| `verification-before-completion` | Bắt chạy kiểm chứng trước khi báo xong | ✅ Ngắn, lợi ngay |
| `writing-plans` | Biến spec thành plan chia bước nhỏ | ✅ Tốt cho việc nhiều bước |
| `receiving-code-review` | Kiểm lại góp ý trước khi làm theo | ✅ Tránh sửa theo góp ý sai |
| `executing-plans` | Tự chạy plan trong phiên hiện tại | 🟡 Khi đã có plan |
| `subagent-driven-development` | Giao từng task cho subagent, có người soát | 🟡 Chất lượng tốt nhưng tốn token |
| `dispatching-parallel-agents` | Chia việc độc lập chạy song song | 🟡 Khi các việc thật sự không đụng nhau |
| `requesting-code-review` | Gọi một reviewer độc lập | 🟡 Chọn một, skill này hoặc `/code-review` có sẵn |
| `finishing-a-development-branch` | Chốt nhánh: merge, PR hay giữ lại | 🟡 Khi làm việc theo nhánh |
| `using-git-worktrees` | Tách chỗ làm việc riêng cho từng nhánh | 🟡 Khi làm nhiều nhánh cùng lúc |
| `brainstorming` | Hỏi làm rõ ý tưởng trước khi làm | 🟡 `nk-think` đã chắt lọc ý tưởng từ skill này, đã dùng `nk-think` thì không cần chạy thêm |
| `writing-skills` | Viết skill và thử nghiệm skill | 🟡 Dành cho người tự viết skill |
| `diagnosing-superpowers` | Tìm hiểu vì sao một phiên superpowers chạy tệ | ⏸️ Chỉ khi có sự cố |
| `using-superpowers` | Nhắc Claude luôn tìm skill trước khi trả lời | ⏸️ Tự chạy, bạn không cần gọi |

## mattpocock-skills

**Tác giả:** [Matt Pocock](https://github.com/mattpocock/skills) · MIT · 27 skill · ✅ **Nên tải**

Nhiều skill ngắn và rõ việc. Hơn một nửa phải gõ tay mới chạy nên ít tranh nhau. Nhóm spec và ticket cần chạy `setup-matt-pocock-skills` một lần cho mỗi dự án.

**Suy nghĩ và thiết kế**

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `grill-with-docs` | Phỏng vấn làm rõ thiết kế, ghi lại thuật ngữ và quyết định | ✅ Tốt nhất nhóm khi làm trong một repo. `nk-think` đã chắt lọc ý tưởng từ skill này, đã dùng `nk-think` thì không cần chạy thêm |
| `grill-me` | Như trên nhưng không ghi tài liệu | ✅ Dùng được cả cho việc ngoài code. `nk-think` đã chắt lọc ý tưởng từ skill này, đã dùng `nk-think` thì không cần chạy thêm |
| `prototype` | Dựng bản nháp dùng xong bỏ để trả lời một câu hỏi thiết kế | ✅ Rẻ hơn tranh luận suông |
| `codebase-design` | Nguyên tắc thiết kế module gọn, dễ test | ✅ Nền tảng tốt |
| `domain-modeling` | Thống nhất thuật ngữ, ghi quyết định kiến trúc | 🟡 Dự án có nghiệp vụ phức tạp |
| `improve-codebase-architecture` | Tìm chỗ nên tái cấu trúc, xuất báo cáo HTML | 🟡 Codebase đã lớn |
| `wayfinder` | Chia việc rất lớn thành các quyết định | 🟡 Việc kéo dài nhiều phiên |
| `to-questionnaire` | Tạo bảng câu hỏi gửi người khác trả lời | 🟡 Khi người biết đáp án không phải bạn |
| `grilling` | Phần lõi mà hai skill `grill-*` gọi tới | ⏸️ Gọi `grill-me` là đủ. `nk-think` đã chắt lọc ý tưởng từ skill này, đã dùng `nk-think` thì không cần chạy thêm |

**Viết code và soát**

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `diagnosing-bugs` | Dựng cách tái hiện bug thật nhanh rồi mới tìm nguyên nhân | ✅ Rất tốt cho bug khó. Đã có `nk-fix` tương tự, chọn một |
| `tdd` | Thế nào là test tốt, đặt test ở đâu | ✅ Mềm hơn bản của superpowers |
| `code-review` | Soát theo hai trục: đúng chuẩn và đúng spec | 🟡 Hay khi dự án có spec |
| `implement` | Làm theo spec hoặc ticket | 🟡 Cần có spec. Tự commit khi xong |
| `implement-spec` | Giao cả bộ ticket cho nhiều subagent | 🟡 Tốn token, chỉ cho việc lớn |
| `pr` | Mẫu viết mô tả pull request | ✅ Ngắn, dễ áp dụng |
| `research` | Nghiên cứu từ nguồn gốc, ghi ra file có trích dẫn | ✅ Chạy nền, không chen ngang |

**Spec, ticket và quản lý**

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `to-spec` | Biến cuộc trò chuyện thành spec | ✅ Hợp với nhóm dùng issue |
| `to-tickets` | Chia spec thành ticket có thứ tự phụ thuộc | ✅ Đi cặp với `to-spec` |
| `triage` | Phân loại issue và PR | 🟡 Dành cho người giữ repo |
| `setup-matt-pocock-skills` | Cấu hình nơi lưu issue và tài liệu | 🟡 Bắt buộc nếu dùng nhóm này |
| `retro` | Rút kinh nghiệm sau một phiên làm việc | 🟡 Đáng thử cuối dự án |
| `handoff` | Ghi bàn giao cho phiên khác | 🟡 Đã có `nk-handoff` tương tự, chọn một |

**Khác**

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `writing-for-agents` | Viết skill, `CLAUDE.md` cho rõ | ✅ Đáng đọc nếu bạn tự viết skill |
| `wizard` | Tạo script dẫn người dùng qua các bước phải làm tay | 🟡 Hay khi cài đặt dịch vụ ngoài |
| `teach` | Dạy một chủ đề qua nhiều buổi | 🟡 Dành cho việc học |
| `wait-what` | Bắt Claude giải thích lại cho dễ hiểu | ✅ Nhỏ mà tiện |
| `ask-matt` | Chỉ đường trong bộ skill này | 🟡 Khi mới dùng |

## ui-ux-pro-max

**Tác giả:** [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · MIT · 7 skill · 🟡 **Tùy nhu cầu**

Kho dữ liệu thiết kế lớn, tra bằng script Python. Nên tải nếu bạn hay làm giao diện, không cần nếu chỉ viết backend. Cả 7 skill đều tự bật nên chiếm chỗ kể cả khi không dùng.

<p align="center">
  <img src="https://raw.githubusercontent.com/nextlevelbuilder/ui-ux-pro-max-skill/990fab94e83bd0d1d1e7815bbfd1a0599dca398b/screenshots/website.png" width="75%" alt="Trang giới thiệu UI UX Pro Max: nền tối, liệt kê số phong cách, bảng màu, cặp font">
</p>

*Trang giới thiệu của skill, không phải giao diện do skill tạo ra. Ảnh: [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).*

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `ui-ux-pro-max` | Tra phong cách, màu, font, nguyên tắc UX | ✅ Phần giá trị nhất của bộ |
| `ui-styling` | Dựng giao diện với shadcn/ui và Tailwind | 🟡 Chỉ khi dùng đúng hai công cụ này |
| `design-system` | Xây bộ token màu, khoảng cách, component | 🟡 Dự án cần giao diện thống nhất |
| `brand` | Giọng văn, nhận diện thương hiệu | 🟡 Làm marketing |
| `banner-design` | Banner quảng cáo, mạng xã hội | 🟡 Làm marketing |
| `slides` | Bài trình chiếu HTML có biểu đồ | 🟡 Khi cần slide dạng web |
| `design` | Logo, icon, bộ nhận diện | 🟡 Tạo ảnh bằng AI cần khóa API riêng, có thể mất phí |

## planning-with-files

**Tác giả:** [OthmanAdi](https://github.com/OthmanAdi/planning-with-files) · MIT · 1 skill · 🟡 **Tùy nhu cầu**

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `planning-with-files` | Lưu kế hoạch, phát hiện và tiến độ ra file để không mất khi hết context | 🟡 Rất hợp việc dài nhiều ngày, thừa với việc ngắn |

Hook của nó chạy lúc mở phiên, mỗi lần bạn gửi tin, và quanh hầu hết thao tác đọc, ghi, chạy lệnh. Nếu bạn chỉ cần bàn giao cuối buổi, `nk-handoff` nhẹ hơn.

## pict-test-designer

**Tác giả:** [omkamal](https://github.com/omkamal/pypict-claude-skill) · MIT · 1 skill · 🟡 **Tùy nhu cầu**

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `pict-test-designer` | Chọn ít test case nhất mà vẫn phủ mọi cặp tùy chọn | 🟡 Rất hợp form nhiều trường, nhiều cấu hình. Hàm đơn giản thì không cần |

Skill cần thư viện `pypict`. Hướng dẫn của nó dùng cờ `--break-system-packages`, có thể ảnh hưởng Python của hệ thống. Nên cài trong môi trường ảo (venv).

## caveman

**Tác giả:** [Julius Brussee](https://github.com/JuliusBrussee/caveman) · Apache-2.0 · 22 skill · ⏸️ **Chưa cần với đa số**

> [!WARNING]
> Cài xong là **chế độ nói ngắn tự bật** ở mọi phiên. Gõ `stop caveman` để tắt trong phiên, hoặc đặt biến môi trường `CAVEMAN_DEFAULT_MODE=off` để tắt mặc định.

Ý tưởng hay nếu bạn thích trả lời cụt mà đủ ý. Nhưng plugin kèm nhiều skill ngoài mục đích đó, gồm 5 skill dành cho dịch vụ thương mại Caveman Cloud.

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `caveman` | Trả lời ngắn, bỏ lời thừa, giữ nội dung kỹ thuật | 🟡 Hợp người đã quen việc, không hợp người đang học |
| `ultracave` | Ngắn hơn nữa | ⏸️ Dễ khó hiểu |
| `megacave` | Trả lời bằng Hán văn cổ | ⏸️ Gần như chỉ để vui |
| `caveman-commit` | Viết commit message ngắn, đúng chuẩn | 🟡 Gọn |
| `caveman-review` | Góp ý code, mỗi lỗi một dòng | 🟡 Dễ đọc lướt |
| `caveman-compress` | Rút gọn file như `CLAUDE.md` | 🟡 Ghi đè file gốc (có bản sao) và gửi nội dung tới nhà cung cấp AI |
| `caveman-explore`, `cavecrew` | Tìm code, giao việc cho subagent trả lời ngắn | 🟡 Khi codebase lớn |
| `caveman-learn`, `caveman-stats` | Xem token đã dùng vào đâu | 🟡 Khi cần giảm chi phí |
| `investigate-first`, `surgical-patch`, `safe-refactor`, `migration`, `lean-build`, `verify-and-stop` | Nhắc nhanh cách làm cho từng loại việc | 🟡 Ngắn gọn, nhưng trùng với `nk-skills` và superpowers |
| `caveman-setup`, `caveman-discover`, `caveman-evidence-review`, `caveman-manage`, `caveman-optimize` | Dùng với Caveman Cloud | ⏸️ Chỉ khi bạn dùng dịch vụ này |
| `caveman-help` | Bảng tra lệnh | ⏸️ Tra khi cần |

---

## rattle và antt

**Tác giả:** [Anthropic](https://github.com/anthropics/rattle) · Apache-2.0 · 2 skill · ⏸️ **Chưa cần với đa số**

Rattle là một **ngôn ngữ lập trình mới**, cú pháp giống Rust. Điểm đặc biệt: mỗi hàm đi kèm một "hợp đồng" ghi rõ cần gì ở đầu vào (`requires`) và cam kết gì ở đầu ra (`ensures`). Trình biên dịch bắt bạn **chứng minh bằng toán học** rằng code luôn giữ đúng hợp đồng. Hai skill này dạy Claude viết ngôn ngữ đó.

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `rattle` | Viết chương trình `.rt`, viết hợp đồng, xử lý những chỗ chưa chứng minh được | ⏸️ Chỉ có ích khi bạn viết bằng ngôn ngữ Rattle |
| `antt` | Viết và sửa phần chứng minh toán học mà Rattle dùng | ⏸️ Đi kèm `rattle`, ít khi cần riêng |

> [!TIP]
> **Đã có skill tương tự: `nk-property-test`.** Skill này lấy cùng ý tưởng hợp đồng `requires`/`ensures` của Rattle, nhưng dùng được ngay cho Python, TypeScript và Java. Dùng `nk-property-test` rồi thì đa số dự án không cần tải Rattle.

Hai cách này **không mạnh ngang nhau**:

| | `nk-property-test` | `rattle` |
|---|---|---|
| **Cách kiểm** | Tự sinh rất nhiều đầu vào rồi chạy thử | Chứng minh bằng toán học |
| **Kết quả nói lên điều gì** | Chưa tìm thấy lỗi trong các mẫu đã thử | Đúng với mọi đầu vào, trong phạm vi hợp đồng và các giả định đã nêu |
| **Ngôn ngữ** | Python, TypeScript/JavaScript, Java | Chỉ Rattle, phải viết lại code |
| **Máy cần có** | Máy chạy được dự án của bạn | Linux x86-64 có AVX2, RAM 16 GB, khoảng 10 GB ổ đĩa, Bazel |
| **Hợp với** | Dự án hằng ngày | Nghiên cứu, học về chứng minh chương trình |

**Lưu ý trước khi tải**
- Tác giả ghi rõ đây là bản nghiên cứu, **không bảo trì**, chưa được kiểm tra bảo mật và **không nên dùng cho sản phẩm thật**.
- Rattle không cài được bằng `/plugin install` từ repo này. Hãy làm theo [hướng dẫn của Anthropic](https://github.com/anthropics/rattle#getting-started). Chỉ chép hai skill thì chưa chạy được gì, vì còn cần bộ công cụ Rattle.
- Trên Windows, tải cả repo có thể lỗi vì trong đó có file tên `con.rs`, tên mà Windows không cho phép.

---

## Skill chỉ giới thiệu bằng link

| Skill | Tác giả | Dùng để | Nên tải? |
|---|---|---|---|
| [archify](https://github.com/tt-a1i/archify) | tt-a1i | Vẽ sơ đồ kiến trúc, luồng xử lý dạng HTML, xuất được ảnh | ✅ Rất hợp khi cần trình bày. Ghi chú nhanh thì Mermaid là đủ |
| [playwright-cli](https://github.com/microsoft/playwright-cli) | Microsoft | Cho Claude mở và thao tác trình duyệt | ✅ Nên có nếu làm web. Cần Node.js 20 trở lên |
| [good-readme](https://github.com/adewale/good-readme) | adewale | Viết README, chấm README theo thang 100 điểm | ✅ Nên có nếu bạn mở mã nguồn |
| [git-guardrails-claude-code](https://github.com/mattpocock/skills/tree/main/skills/misc/git-guardrails-claude-code) | Matt Pocock | Dựng hook chặn lệnh git nguy hiểm | ✅ Rào chắn thật, không chỉ là lời dặn. Mặc định chặn cả `git push` thường |
| [prompt-engineering](https://github.com/NeoLabHQ/context-engineering-kit) | NeoLabHQ | Kỹ thuật viết prompt cho người và cho agent | 🟡 Khi bạn hay viết prompt. License GPL-3.0 |
| [file-organizer](https://github.com/ComposioHQ/awesome-claude-skills/tree/master/file-organizer) | ComposioHQ | Dọn thư mục, tìm file trùng | 🟡 Thỉnh thoảng mới cần. Hãy xem kỹ danh sách trước khi cho xóa |

<p align="center">
  <img src="https://raw.githubusercontent.com/tt-a1i/archify/ab678e7194050b6ee8bdf7d834b04c43b83b4ffb/docs/assets/archify-demo-reach.png" width="75%" alt="Sơ đồ luồng làm việc của agent do archify vẽ, bấm vào một khối để xem các khối liên quan">
</p>

*Sơ đồ mẫu do archify vẽ, bấm vào từng khối để xem liên kết. Ảnh: [tt-a1i/archify](https://github.com/tt-a1i/archify).*

## Skill chắt lọc từ Addy Osmani

Bốn skill này đã nằm trong plugin `nk-quality`. [Bản gốc](https://github.com/addyosmani/agent-skills) bằng tiếng Anh, đầy đủ hơn.

| Skill | Dùng để | Đánh giá |
|---|---|---|
| `doubt-driven-development` | Nhờ một reviewer độc lập phản biện quyết định khó | ✅ Trước khi làm việc khó quay lại |
| `source-driven-development` | Code theo tài liệu chính thức, có trích nguồn | ✅ Khi dùng thư viện thay đổi nhanh |
| `constraint-driven-development` | Chốt ngưỡng chất lượng, bắt việc hạ chuẩn âm thầm | 🟡 Dự án làm lâu dài |
| `observability-and-instrumentation` | Log, metric, cảnh báo | 🟡 Khi có dịch vụ chạy thật |

## ECC

[affaan-m/ECC](https://github.com/affaan-m/ECC) · **Affaan Mustafa** · MIT · 🟡 **Lấy lẻ, đừng cài cả bộ**

**Là gì:** kho rất lớn: hơn 300 skill, kèm agent, command và hook. Ba skill `nk-security`, `nk-test-plan`, `nk-memory` và bước xét production của `nk-review-ship` viết lại từ đây.

**Vì sao không nên cài cả bộ** (thử ở bản 2.2.3, tháng 12/2026)
- Quá nhiều skill nên Claude phải cắt bớt mô tả. Trong lần thử, 20 trên 65 skill đang có bị mất mô tả, tức Claude khó biết lúc nào nên gọi.
- Nhiều hook chạy ở hầu hết thao tác, có hook chặn lần sửa đầu tiên của mỗi file.
- Hook ghi lại lệnh đã chạy ra file trên máy. Key giả đúng mẫu thì được che, mật khẩu viết bằng câu tiếng Việt thì không.

**Nên lấy lẻ**

| Skill | Khi nào |
|---|---|
| [loop-design-check](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/loop-design-check/SKILL.md) | Cho agent tự chạy nhiều vòng |
| [regex-vs-llm-structured-text](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/regex-vs-llm-structured-text/SKILL.md) | Tách dữ liệu từ văn bản có cấu trúc |
| [database-migrations](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/database-migrations/SKILL.md) | Đổi cấu trúc bảng trên production |
| [prisma-patterns](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/prisma-patterns/SKILL.md) | Dùng Prisma |
| [fastapi-patterns](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/fastapi-patterns/SKILL.md), [docker-patterns](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/docker-patterns/SKILL.md) | Viết FastAPI, Docker |

**Hai agent đã có sẵn trong repo này:** `rag-pipeline-reviewer` và `silent-failure-hunter`, chép nguyên văn vào plugin `ecc-agents`. Xem [cách cài và dùng](README.md#ecc-agents-hai-agent-soát-code).

**Ngoài skill, ECC còn bốn phần**

Nhìn như một công ty: skill là *sách hướng dẫn*, rules là *nội quy treo tường*, hook là *cổng bảo vệ*, MCP là *đường dây ra ngoài*. **Harness là cả bộ máy** bao quanh model, gồm bốn thứ đó cộng với vòng lặp, bộ chấm và trí nhớ.

| Phần | Có gì | Nên lấy gì |
|---|---|---|
| **Hook** (32 lệnh tự chạy) | Chặn lệnh nguy hiểm, giữ file cấu hình, nhắc nén context, ghi chi phí | 🟡 Mượn ý "không cho AI sửa file cấu hình lint để qua cổng kiểm". Đừng bật cả bộ, nó chạy ở hầu hết thao tác |
| **Rules** (122 file, 22 nhóm ngôn ngữ) | Quy ước viết code, test, bảo mật, git | 🟡 Mượn cách gắn `paths:` để luật chỉ nạp khi mở đúng loại file. Nhóm `common` nặng khoảng 20KB và nạp ở mọi phiên |
| **MCP** (danh mục 38 máy chủ) | GitHub, Jira, Supabase, tìm web, trình duyệt... | 🟡 Đây là danh mục để chọn. Mỗi dự án chỉ bật cái đang dùng, và rà trước vì MCP chạy code hoặc gửi dữ liệu ra ngoài |
| **Harness** | Cách thiết kế công cụ cho agent, vòng lặp viết và chấm, agent tự chạy | 🟢 [agent-harness-construction](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/agent-harness-construction/SKILL.md) ngắn, hợp khi tự làm agent. 🔴 `autonomous-agent-harness` cho agent chạy không người trông, chưa nên dùng |

Phần này là nhận xét sau khi đọc, chưa chạy thử từng hook hay từng máy chủ MCP.

**Cách lấy lẻ:** đọc `SKILL.md` ở link trên trước, tải repo gốc, rồi chép đúng folder skill đó vào `.claude/skills/` của dự án.

## smooth

**[fursonek/smooth](https://github.com/fursonek/smooth)** · tác giả fursonek · GPL-3.0 · 🟡 Tùy nhu cầu

Đây là app Windows, không phải skill. Nó thay taskbar, Start và Alt+Tab của Windows 11, viết bằng Rust. Đánh giá này xem bản **v0.7.1** (29/12/2026): đọc README, ghi chú phát hành, vài phần mã nguồn và dùng thật, **chưa** kiểm tra bảo mật toàn bộ.

<p align="center">
  <img src="assets/smooth-0.7.1-vi.webp" width="100%" alt="smooth 0.7.1 bằng tiếng Việt: lịch có ngày âm bên dưới ngày dương, Start có thư mục ứng dụng, bảng thời tiết và thanh taskbar mới">
</p>

*Bản 0.7.1 bằng tiếng Việt: lịch kèm âm lịch, Start có thư mục, thời tiết và thanh taskbar. Ảnh ghép từ lệnh `--render` có sẵn trong app, dùng dữ liệu mẫu của tác giả. Giao diện: [fursonek/smooth](https://github.com/fursonek/smooth).*

<p align="center">
  <a href="https://github.com/fursonek/smooth"><img src="https://raw.githubusercontent.com/fursonek/smooth/0b93af734ee2cc3ff02f89d10e24eb874bd22107/docs/images/dark.jpg" width="49%" alt="smooth giao diện tối: cài đặt nhanh, bảng chính và Start nằm trên thanh taskbar mới"></a>
  <a href="https://github.com/fursonek/smooth"><img src="https://raw.githubusercontent.com/fursonek/smooth/0b93af734ee2cc3ff02f89d10e24eb874bd22107/docs/images/light.jpg" width="49%" alt="smooth giao diện sáng: thời tiết, bảng chính và Start"></a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/fursonek/smooth/0b93af734ee2cc3ff02f89d10e24eb874bd22107/docs/images/clipboard.jpg" width="75%" alt="smooth: danh sách những gì đã copy và ảnh chụp màn hình vừa tạo">
</p>

*Giao diện tối, giao diện sáng và lịch sử copy. Ảnh: [fursonek/smooth](https://github.com/fursonek/smooth).*

**Có gì mới từ 0.6.0 lên 0.7.1:**

- Lịch sử copy được mã hóa trên ổ đĩa, và bỏ qua đoạn trông giống API key. Đây là lý do chính nên cập nhật.
- Lịch thứ hai, có âm lịch Việt Nam (mặc định tắt, bật ở **Settings → General**). Start có thư mục ứng dụng.
- Phần trăm pin, pin thiết bị Bluetooth, số thông báo trên icon, thanh dọc ở cạnh màn hình.
- Có bản cho máy ARM. Bản 0.7.1 sửa lỗi thông báo đến chậm của 0.7.0.

| Điểm tốt | Điểm cần cân nhắc |
|---|---|
| Một file khoảng 4 MB, không cần quyền admin | Dự án mới ra đời ngày 24/12/2026 |
| Có tiếng Việt | File chưa có chữ ký số, Windows có thể cảnh báo |
| Có tiến trình canh để trả lại taskbar khi app lỗi | Nhiều người báo Defender chặn v0.4.1 và v0.5.0 vì nghi trojan. Tác giả nói là báo nhầm |
| README ghi không thu thập dữ liệu | Nghe phím bấm, đọc clipboard và thông báo |
| Có bằng chứng build từ mã nguồn công khai | Chưa thử kỹ với bộ gõ như Unikey. Cài xong tự bật cùng Windows |

> [!WARNING]
> **"Smooth Pro" không phải bản nâng cấp chính thức.** Đó là các bản do người khác sửa lại từ mã nguồn mở của smooth, tác giả gốc không phát hành bản Pro nào. Bản [100dayvibecoding/smooth-pro](https://github.com/100dayvibecoding/smooth-pro) 1.1.0 (29/12/2026) có thêm bộ cài MSI và nhiều tùy chỉnh, nhưng khi đối chiếu mã nguồn thì chưa thấy phần mã hóa lịch sử copy và lọc API key của 0.7.

**Hợp với:** người dùng Windows 11 thích giao diện đẹp và chấp nhận app còn mới. **Không nên** cài lên máy công ty khi chưa hỏi bộ phận IT.

Cách tải an toàn, cần [GitHub CLI](https://cli.github.com):

```powershell
gh release download v0.7.1 --repo fursonek/smooth --pattern smooth.exe --dir "$HOME\Downloads\smooth"
gh attestation verify "$HOME\Downloads\smooth\smooth.exe" --repo fursonek/smooth
& "$HOME\Downloads\smooth\smooth.exe" --try
```

Dòng 2 phải báo thành công mới chạy dòng 3. `--try` chạy cạnh taskbar cũ, chưa cài gì. Ưng thì chạy lại với `--install`, gỡ bằng `--uninstall`. Nếu Defender chặn thì dừng, đừng thêm ngoại lệ. Đã cài bản cũ thì bấm **Update now** ngay trong app.

## argus

**[Ray-lea/Argus](https://github.com/Ray-lea/Argus)** · tác giả Ray-lea · AGPL-3.0 · 🟡 Tùy nhu cầu

Đây là app Windows, không phải skill. Nó làm việc của Task Manager nhưng nhanh và chi tiết hơn, viết bằng Rust. Đánh giá này xem bản **v0.10.1** (29/12/2026): đọc tài liệu, kiểm file tải về và chạy thử bản không cần cài bằng quyền thường, **chưa** kiểm tra bảo mật toàn bộ.

<p align="center">
  <a href="https://github.com/Ray-lea/Argus"><img src="https://raw.githubusercontent.com/Ray-lea/Argus/f5dcdf717a2207e322218ed03a403c9b4dbb54e8/docs/images/screenshot-en-dark.png" width="100%" alt="Argus, trang Processes: biểu đồ CPU, RAM, ổ đĩa, mạng, GPU ở trên và danh sách app kèm mức dùng tài nguyên ở dưới"></a>
</p>

*Trang chính: app nào đang dùng bao nhiêu CPU, RAM, ổ đĩa, mạng và GPU.*

<p align="center">
  <a href="https://github.com/Ray-lea/Argus"><img src="https://raw.githubusercontent.com/Ray-lea/Argus/f5dcdf717a2207e322218ed03a403c9b4dbb54e8/docs/images/guide/history-en-dark.png" width="49%" alt="Argus, trang History: biểu đồ CPU theo thời gian và danh sách tiến trình bận nhất"></a>
  <a href="https://github.com/Ray-lea/Argus"><img src="https://raw.githubusercontent.com/Ray-lea/Argus/f5dcdf717a2207e322218ed03a403c9b4dbb54e8/docs/images/guide/connections-en-dark.png" width="49%" alt="Argus, trang Connections: app nào đang dùng cổng nào"></a>
</p>

*Trái: xem lại lúc máy chậm thì app nào ngốn tài nguyên. Phải: app nào đang chiếm cổng nào. Ảnh: [Ray-lea/Argus](https://github.com/Ray-lea/Argus).*

| Điểm tốt | Điểm cần cân nhắc |
|---|---|
| Lưu lịch sử 30 ngày, bấm vào biểu đồ để xem app bận nhất lúc đó | Chưa có tiếng Việt |
| Tìm nhanh app đang giữ một file hoặc chiếm một cổng | Chạy thử tốn khoảng 160 MB RAM, CPU khoảng 0,1% |
| Cho AI đọc số liệu máy qua MCP: chỉ đọc, mặc định tắt | ESET từng báo độc bản 0.10.0. Tác giả nói là báo nhầm |
| Chính sách riêng tư ghi không thu thập dữ liệu sử dụng | Bản 0.5.0 từng gây màn hình xanh trên máy dùng driver Intel RST VMD ([Ray-lea/Argus#133](https://github.com/Ray-lea/Argus/issues/133)) |
| Có bản một file, không cần cài | File có chữ ký hợp lệ của JadeNet Technology Ltd, nhưng README chưa giải thích công ty này là ai |

**Đừng bật khi chưa cần:** cảm biến kernel (cài thêm driver PawnIO, gỡ Argus thì driver vẫn còn), dịch vụ đặc quyền, và thay Task Manager.

**Hợp với:** người hay chạy nhiều dịch vụ như Docker, database, LLM local và cần biết cái gì chiếm cổng hay ngốn RAM. Chỉ thỉnh thoảng mới cần thì Task Manager có sẵn là đủ. Máy công ty thì hỏi bộ phận IT trước.

Cách tải an toàn, cần [GitHub CLI](https://cli.github.com):

```powershell
gh release download v0.10.1 --repo Ray-lea/Argus --pattern Argus_0.10.1_x64.exe --pattern SHA256SUMS.txt --dir "$HOME\Downloads\argus"
(Get-FileHash "$HOME\Downloads\argus\Argus_0.10.1_x64.exe").Hash
Select-String "_x64.exe" "$HOME\Downloads\argus\SHA256SUMS.txt"
```

Mã ở dòng 2 phải trùng mã ở dòng 3 (không phân biệt hoa thường) thì mới mở file. Khi muốn gỡ, vào **Settings → Permissions**, bấm **Clean up system components** trước rồi mới xóa file. Trong mục issue của repo từng có kẻ đăng lệnh chứa virus, đừng chạy lệnh nào người lạ để lại ở đó.

## Chưa biết chọn gì?

- **Mới bắt đầu:** chỉ cần `nk-skills`, superpowers đã đi kèm.
- **Làm web:** thêm `playwright-cli` và `ui-ux-pro-max`.
- **Làm nhóm, dùng GitHub Issues:** thêm `mattpocock-skills`.
- **Sợ Claude chạy nhầm lệnh git:** thêm `git-guardrails-claude-code`.

Càng cài nhiều, Claude càng dễ chọn nhầm skill. Hãy thử từng cái một, không dùng thì gỡ.
