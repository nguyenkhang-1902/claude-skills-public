<p align="center">
  <img src="assets/banner.svg" alt="Claude Skills, bộ tổng hợp skill cho Claude Code" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-D97757" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/skill_trong_repo-18-2F6F6B" alt="18 skill trong repo">
  <img src="https://img.shields.io/badge/plugin_bên_thứ_ba-6-3B5B92" alt="6 plugin bên thứ ba">
  <img src="https://img.shields.io/badge/license-MIT-555" alt="MIT">
</p>

> [!IMPORTANT]
> **Skill có tên `nk-...` là do Nguyễn Khang tự viết lại bằng tiếng Việt.** Nhiều skill dựa trên ý tưởng của tác giả khác, và mỗi dòng trong bảng bên dưới đều ghi **skill gốc, tác giả và link**. Skill của người khác thì repo này chỉ trỏ tới repo gốc, không chép lại. Ngoại lệ duy nhất là [2 agent của Affaan Mustafa](#ecc-agents-hai-agent-soát-code), chép nguyên văn kèm license. Xem đủ ở [ATTRIBUTIONS.md](ATTRIBUTIONS.md).

*A curated Claude Code plugin marketplace, plus some personal skills by Nguyễn Khang. Every skill credits its author. The skills are written in Vietnamese.*

## 🔍 Kiểm tra trước khi cài

> [!WARNING]
> **Skill là lời dặn mà Claude sẽ làm theo trên máy bạn, plugin còn có thể kèm lệnh tự chạy.** Hãy kiểm tra trước khi cài, kể cả với repo này.

1. **Đọc `SKILL.md`** của skill định cài. File chỉ là chữ, đọc vài phút là xong.
2. **Tìm thứ tự chạy:** folder `hooks/`, `scripts/`, file `.mcp.json`. Skill trong repo này không có hook; `nk-project-conventions` có 2 file Python nhỏ, chỉ chạy khi được gọi.
3. **Nhờ Claude soi giúp** trước khi cài, chỉ đọc chứ không chạy:

```text
Đọc folder <đường dẫn>, chỉ đọc, không chạy gì. Skill này bảo Claude làm gì, có ghi file, gửi dữ liệu ra ngoài hay xin quyền thừa không?
```

4. **Thử ở một dự án nháp** trước, ưng rồi mới dùng cho dự án thật.

## 🚀 Cài đặt

| Bạn muốn | Chọn cách |
|---|---|
| Thử một skill xem hợp không | **Cách 1: skill lẻ** |
| Thử cả bộ mà chưa cài gì | **Cách 2: nạp cho một phiên** |
| Dùng lâu dài | **Cách 3: plugin** |

### Cách 1: thử một skill lẻ

Tải repo về một chỗ:

```text
git clone --depth 1 https://github.com/nguyenkhang-1902/claude-skills-public
```

Mở terminal ở **dự án nháp** rồi chép đúng một folder. Ví dụ với `nk-security`:

```powershell
# Windows (PowerShell)
New-Item -ItemType Directory -Force .claude\skills
Copy-Item -Recurse <nơi-tải>\claude-skills-public\plugins\nk-skills\skills\nk-security .claude\skills\
```

```bash
# macOS, Linux
mkdir -p .claude/skills
cp -r <nơi-tải>/claude-skills-public/plugins/nk-skills/skills/nk-security .claude/skills/
```

Mở phiên Claude Code mới trong dự án đó và gõ `/nk-security`. Không ưng thì xóa folder vừa chép. Skill nào chạy một mình được thì cột **Cài lẻ** ghi ✅.

### Cách 2: nạp cả bộ cho một phiên

```text
claude --plugin-dir <nơi-tải>/claude-skills-public/plugins/nk-skills
```

Đóng phiên là hết, không để lại gì. Cách này không tự kèm superpowers, nên `nk-feature` và `nk-fix` sẽ thiếu vài bước.

### Cách 3: cài cả bộ bằng plugin

Mở Claude Code và gõ lần lượt:

```text
/plugin marketplace add nguyenkhang-1902/claude-skills-public
```

```text
/plugin install nk-skills@nguyenkhang
```

Khởi động lại Claude Code rồi cứ mô tả việc bằng lời thường. Không biết bắt đầu từ đâu thì gõ:

```text
/nk-skills:using-this-collection
```

Đã thử skill lẻ rồi thì xóa bản lẻ trước khi cài plugin, để không có hai bản cùng tên.

> [!NOTE]
> `nk-skills` cài kèm plugin [superpowers](https://github.com/obra/superpowers) của Jesse Vincent, vì `nk-feature` và `nk-fix` dùng skill của nó. Superpowers có một hook chạy lúc mở phiên. Nếu bạn đã cài superpowers từ nguồn khác, hãy giữ một bản để tránh trùng.

## 🧠 Toàn cảnh

```mermaid
mindmap
  root((Bộ skill))
    Bắt đầu
      using-this-collection
      nk-think
      nk-project-conventions
    Làm
      nk-feature
      nk-fix
    Test
      nk-test-plan
      nk-property-test
    Bảo mật và phát hành
      nk-security
      nk-review-ship
      git-sync-helper
    Ghi nhớ
      nk-memory
      nk-handoff
      nk-recap
    Chất lượng nk-quality
      doubt-driven
      constraint-driven
      source-driven
      observability
    Khác
      nk-sheet-chitieu
```

## 🧭 Dùng thế nào

> 🆕 **Đang bắt đầu một dự án?** Làm theo [hướng dẫn 9 bước](DU-AN-MOI.md): mỗi bước gõ lệnh gì, và khi nào được đi tiếp.

```mermaid
flowchart LR
    A(["Bạn mô tả việc"]) --> B{"Loại việc?"}
    B -->|"Chưa rõ hướng"| T["nk-think"]
    B -->|"Tính năng mới"| F["nk-feature"]
    B -->|"Có lỗi"| X["nk-fix"]
    B -->|"Code xong"| R["nk-review-ship"]
    B -->|"Lo bảo mật"| S["nk-security"]
    B -->|"Test gì đây"| Q["nk-test-plan"]
    T --> F
    F --> R
    X --> R
    Q --> F
    S --> X
```

| Bạn nói | Skill sẽ chạy |
|---|---|
| "Thiết kế phần này nên làm thế nào?" | `nk-think` |
| "Thêm tính năng xuất báo cáo" | `nk-feature` |
| "Trang này bị lỗi" | `nk-fix` |
| "Code xong rồi, soát lại giúp" | `nk-review-ship` |
| "App này có an toàn không?" | `nk-security` |
| "Test thế này đủ chưa?" | `nk-test-plan` |
| "Context sắp đầy", "ghi lại bài học này" | `nk-memory` |
| "Tôi không biết dùng skill nào" | `using-this-collection` |

**Tránh skill chạy chồng lên nhau:** mỗi việc chỉ có một skill cầm lái, và phải chốt thiết kế xong mới viết code. Luật này nằm trong `using-this-collection`. Đây là lời dặn cho Claude chứ không phải khóa kỹ thuật, nên hãy chỉ cài những plugin bạn thật sự dùng.

## 📦 Các plugin

### `nk-skills`: phần lõi, nên cài đầu tiên

> 📘 **Khác gì với skill của tác giả khác, vì sao viết riêng, dùng thế nào?** Đọc [báo cáo chi tiết](BAO-CAO.md).

> ✍️ Mọi skill trong bảng do **Nguyễn Khang tự viết lại**. Cột "Skill gốc và nguồn" ghi ý tưởng lấy từ đâu; hãy ghé và gắn sao cho tác giả gốc nếu thấy có ích.

| Skill | Dùng để | Người viết | Skill gốc và nguồn | Cài lẻ |
|---|---|---|---|---|
| [`using-this-collection`](plugins/nk-skills/skills/using-this-collection/SKILL.md) | Bản đồ chọn skill và luật tránh chạy chồng | Nguyễn Khang | Tự viết từ đầu | Cần cả bộ |
| [`nk-think`](plugins/nk-skills/skills/nk-think/SKILL.md) | Suy luận, chốt thiết kế trước khi code | Nguyễn Khang | [brainstorming](https://github.com/obra/superpowers/tree/main/skills/brainstorming) của Jesse Vincent, [grilling](https://github.com/mattpocock/skills) của Matt Pocock, [antialgorithm](https://github.com/mankidev/antialgorithm) của mankidev | ✅ |
| [`nk-project-conventions`](plugins/nk-skills/skills/nk-project-conventions/SKILL.md) | Khung spec, plan, tasks và quy ước cho dự án mới | Nguyễn Khang | Trình tự của [spec-kit](https://github.com/github/spec-kit) (GitHub), cách báo cáo của [subagent-driven-development](https://github.com/obra/superpowers/tree/main/skills/subagent-driven-development) (Jesse Vincent) | ✅ |
| [`nk-feature`](plugins/nk-skills/skills/nk-feature/SKILL.md) | Làm tính năng mới từ ý tưởng tới commit | Nguyễn Khang | Thang 7 bậc của [ponytail](https://github.com/DietrichGebert/ponytail) (DietrichGebert); phần nối chuỗi tự viết | Cần cả bộ |
| [`nk-fix`](plugins/nk-skills/skills/nk-fix/SKILL.md) | Sửa bug: tái hiện, tìm căn nguyên, viết test, sửa | Nguyễn Khang | Cách xử lý bug chập chờn của [diagnosing-bugs](https://github.com/mattpocock/skills) (Matt Pocock); phần nối chuỗi tự viết | Cần cả bộ |
| [`nk-review-ship`](plugins/nk-skills/skills/nk-review-ship/SKILL.md) | Soát code, rà bảo mật, xét sẵn sàng production rồi phát hành | Nguyễn Khang | Bước soát production từ [production-audit](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/production-audit/SKILL.md) của Affaan Mustafa; phần còn lại tự viết | Nên cài cả bộ |
| [`nk-security`](plugins/nk-skills/skills/nk-security/SKILL.md) | Rà bảo mật web, API, app có LLM, MCP và plugin lạ | Nguyễn Khang | [security-review](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/security-review/SKILL.md), [agent-security-hardening](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/agent-security-hardening/SKILL.md), [mcp-dependency-review](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/mcp-dependency-review/SKILL.md) của Affaan Mustafa | ✅ |
| [`nk-test-plan`](plugins/nk-skills/skills/nk-test-plan/SKILL.md) | Chọn loại test, liệt kê ca cần test, kể cả app có LLM | Nguyễn Khang | [ai-regression-testing](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/ai-regression-testing/SKILL.md), [python-testing](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/python-testing/SKILL.md), [e2e-testing](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/e2e-testing/SKILL.md), [eval-harness](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/eval-harness/SKILL.md) của Affaan Mustafa | ✅ |
| [`nk-memory`](plugins/nk-skills/skills/nk-memory/SKILL.md) | Nhớ gì, ghi vào đâu, khi nào nén context, rút bài học | Nguyễn Khang | [strategic-compact](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/strategic-compact/SKILL.md), [growth-log](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/skills/growth-log/SKILL.md) của Affaan Mustafa | ✅ |
| [`nk-property-test`](plugins/nk-skills/skills/nk-property-test/SKILL.md) | Test theo hợp đồng cho Python, TypeScript, Java | Nguyễn Khang | Cảm hứng từ [rattle](https://github.com/anthropics/rattle) của Anthropic | ✅ |
| [`git-sync-helper`](plugins/nk-skills/skills/git-sync-helper/SKILL.md) | Pull, commit, push an toàn, không force push | Nguyễn Khang | Tự viết từ đầu | ✅ |
| [`nk-handoff`](plugins/nk-skills/skills/nk-handoff/SKILL.md) | Bàn giao việc dở sang phiên khác | Nguyễn Khang | Tự viết từ đầu | ✅ |
| [`nk-recap`](plugins/nk-skills/skills/nk-recap/SKILL.md) | Tóm tắt cả phiên trong một dòng | Nguyễn Khang | Tự viết từ đầu | ✅ |
| [`nk-sheet-chitieu`](plugins/nk-skills/skills/nk-sheet-chitieu/SKILL.md) | Dựng Google Sheet quản lý chi tiêu | Nguyễn Khang | Tự viết; ý tưởng bố cục lấy từ [các repo mã nguồn mở này](plugins/nk-skills/skills/nk-sheet-chitieu/references/repo-ideas.md) | ✅ |

### `nk-quality`: nâng chất lượng

```text
/plugin install nk-quality@nguyenkhang
```

> ✍️ Bản gốc của **Addy Osmani**, Nguyễn Khang chắt lọc và viết lại bằng tiếng Việt.

| Skill | Dùng để | Người viết | Skill gốc và nguồn | Cài lẻ |
|---|---|---|---|---|
| [`doubt-driven-development`](plugins/nk-quality/skills/doubt-driven-development/SKILL.md) | Cho một reviewer độc lập phản biện quyết định khó | Nguyễn Khang (chắt lọc) | [doubt-driven-development](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |
| [`constraint-driven-development`](plugins/nk-quality/skills/constraint-driven-development/SKILL.md) | Chốt ngưỡng chất lượng, bắt việc hạ chuẩn âm thầm | Nguyễn Khang (chắt lọc) | [constraint-driven-development](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |
| [`source-driven-development`](plugins/nk-quality/skills/source-driven-development/SKILL.md) | Viết code theo tài liệu chính thức, có trích nguồn | Nguyễn Khang (chắt lọc) | [source-driven-development](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |
| [`observability-and-instrumentation`](plugins/nk-quality/skills/observability-and-instrumentation/SKILL.md) | Log, metric, tracing và cảnh báo cho production | Nguyễn Khang (chắt lọc) | [observability-and-instrumentation](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |

### `ecc-agents`: hai agent soát code

> 📦 **Của Affaan Mustafa, không phải do Nguyễn Khang viết.** Chép nguyên văn từ [ECC](https://github.com/affaan-m/ECC), license [MIT](plugins/ecc-agents/LICENSE). Tách thành plugin riêng để ai cần mới cài.

**Agent khác gì skill?** Skill như *cuốn sổ hướng dẫn* mà Claude mở ra làm theo. Agent như *một người soát được mời riêng*: đọc code trong khung nhớ riêng rồi chỉ gửi báo cáo về, nên không làm đầy cuộc trò chuyện chính.

| Agent | Dùng để | Tác giả | Bản gốc |
|---|---|---|---|
| [`rag-pipeline-reviewer`](plugins/ecc-agents/agents/rag-pipeline-reviewer.md) | Soát hệ thống RAG: chia đoạn, tìm kiếm, rerank, trích dẫn, bộ đánh giá | **Affaan Mustafa** | [ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/rag-pipeline-reviewer.md) |
| [`silent-failure-hunter`](plugins/ecc-agents/agents/silent-failure-hunter.md) | Tìm lỗi bị nuốt im lặng, giá trị mặc định che lỗi thật | **Affaan Mustafa** | [ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/silent-failure-hunter.md) |

#### Cài

**Bước 1. Đọc trước.** Mở hai file ở bảng trên, mỗi file chỉ là một trang chữ.

**Bước 2. Chọn một trong hai cách**, đừng dùng cả hai để khỏi có hai bản trùng.

*Cách A, cài bằng plugin.* Mở Claude Code và gõ lần lượt:

```text
/plugin marketplace add nguyenkhang-1902/claude-skills-public
```

```text
/plugin install ecc-agents@nguyenkhang
```

*Cách B, chép một agent lẻ.* Tải repo như ở [Cách 1](#cách-1-thử-một-skill-lẻ), mở terminal ở dự án của bạn rồi chép đúng một file:

```powershell
# Windows (PowerShell)
New-Item -ItemType Directory -Force .claude\agents
Copy-Item <nơi-tải>\claude-skills-public\plugins\ecc-agents\agents\silent-failure-hunter.md .claude\agents\
```

```bash
# macOS, Linux
mkdir -p .claude/agents
cp <nơi-tải>/claude-skills-public/plugins/ecc-agents/agents/silent-failure-hunter.md .claude/agents/
```

Muốn dùng cho mọi dự án thì chép vào `~/.claude/agents/` thay cho `.claude/agents/`.

**Bước 3. Mở phiên Claude Code mới**, gõ `@` và tìm tên agent. Thấy tên là đã cài xong. Cài bằng plugin thì tên có thêm tiền tố, ví dụ `ecc-agents:silent-failure-hunter`.

#### Dùng

Cứ nói bằng lời thường, nêu **tên agent**, **chỗ cần soát** và câu **"chỉ đọc"**:

```text
Dùng agent silent-failure-hunter soát thư mục src/api. Chỉ đọc, không sửa gì.
```

```text
Dùng agent rag-pipeline-reviewer soát phần tìm kiếm và trích dẫn của dự án này. Chỉ đọc, không sửa gì.
```

| Agent | Gọi khi | Bạn nhận về |
|---|---|---|
| `silent-failure-hunter` | App "chạy bình thường" mà kết quả sai hoặc trống, log không có gì | Danh sách lỗi: vị trí, mức nặng nhẹ, hậu quả, cách sửa |
| `rag-pipeline-reviewer` | Vừa sửa RAG, hoặc bot trả lời sai, thiếu dẫn chứng | Kết luận duyệt, duyệt có điều kiện hoặc chặn, kèm 1 đến 3 lỗi chính |

Hai agent này gọi bằng `@` hoặc lời thường, **không** gọi bằng `/` như skill.

> [!WARNING]
> - **Vẫn chạy được lệnh.** Cả hai không có công cụ sửa file, nhưng có Bash, mà lệnh Bash thì sửa được file. `silent-failure-hunter` không có câu dặn "chỉ đọc" nào bên trong, nên bạn hãy tự thêm.
> - **Kiểm lại trước khi sửa.** Báo cáo của agent là gợi ý, có thể báo nhầm. Mở đúng dòng code nó nêu rồi mới quyết định.
> - **Nhắc tới agent chưa cài.** `rag-pipeline-reviewer` có thể bảo chuyển việc cho agent khác của ECC như `security-reviewer`. Repo này không kèm các agent đó; phần bảo mật có thể dùng `nk-security`.

**Gỡ:** cài bằng plugin thì gõ `/plugin uninstall ecc-agents@nguyenkhang`, chép tay thì xóa file vừa chép.

### Plugin của tác giả khác

> 🔎 **Có nên tải không?** Xem [đánh giá từng skill](DANH-GIA.md): dùng để làm gì, hợp với ai, lưu ý gì trước khi cài.

Repo này không chép lại code của các plugin dưới đây. Mỗi mục trỏ thẳng tới repo gốc, ghim ở một commit cố định. Cần cái nào thì cài cái đó:

```text
/plugin install <tên-plugin>@nguyenkhang
```

**Vẫn nên [kiểm tra trước khi cài](#-kiểm-tra-trước-khi-cài):** nhận xét ở đây là của một người, tại một phiên bản.

| Plugin | Dùng để | Tác giả | License | Nên tải? |
|---|---|---|---|---|
| [`superpowers`](https://github.com/obra/superpowers) | TDD, debug có hệ thống, viết và chạy plan. Được cài kèm `nk-skills` | **Jesse Vincent** | MIT | [✅ Nên tải](DANH-GIA.md#superpowers) |
| [`mattpocock-skills`](https://github.com/mattpocock/skills) | Grilling, spec, ticket, domain modeling, prototype | **Matt Pocock** | MIT | [✅ Nên tải](DANH-GIA.md#mattpocock-skills) |
| [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Tra cứu thiết kế UI/UX, kèm skill banner, slide, thương hiệu | **nextlevelbuilder** | MIT | [🟡 Tùy nhu cầu](DANH-GIA.md#ui-ux-pro-max) |
| [`planning-with-files`](https://github.com/OthmanAdi/planning-with-files) | Giữ kế hoạch trong file để không mất khi hết context | **OthmanAdi** | MIT | [🟡 Tùy nhu cầu](DANH-GIA.md#planning-with-files) |
| [`caveman`](https://github.com/JuliusBrussee/caveman) | Chế độ trả lời cực ngắn, tự bật sau khi cài | **Julius Brussee** | Apache-2.0 | [⏸️ Chưa cần](DANH-GIA.md#caveman) |
| [`pict-test-designer`](https://github.com/omkamal/pypict-claude-skill) | Thiết kế test case theo cặp (pairwise) | **omkamal** | MIT | [🟡 Tùy nhu cầu](DANH-GIA.md#pict-test-designer) |

> [!WARNING]
> `superpowers`, `planning-with-files` và `caveman` có hook tự chạy lệnh trên máy bạn. Riêng `caveman` tự bật chế độ nói ngắn ngay sau khi cài. Hãy đọc [đánh giá](DANH-GIA.md) và repo gốc trước.

### Đáng xem thêm

Cài theo hướng dẫn của từng tác giả:

| Skill | Dùng để | Tác giả | Nên tải? |
|---|---|---|---|
| [archify](https://github.com/tt-a1i/archify) | Vẽ sơ đồ kiến trúc dạng HTML | **tt-a1i** | ✅ |
| [playwright-cli](https://github.com/microsoft/playwright-cli) | Điều khiển trình duyệt bằng lệnh | **Microsoft** | ✅ |
| [rattle](https://github.com/anthropics/rattle) | Ngôn ngữ giống Rust, bắt buộc chứng minh code đúng với hợp đồng đã ghi. **Đã có `nk-property-test` tương tự** cho Python, TypeScript, Java | **Anthropic** | [⏸️](DANH-GIA.md#rattle-và-antt) |
| [good-readme](https://github.com/adewale/good-readme) | Viết và soát README | **adewale** | ✅ |
| [ECC](https://github.com/affaan-m/ECC) | Kho hơn 300 skill. `nk-security`, `nk-test-plan`, `nk-memory` viết lại từ đây | **Affaan Mustafa** | [🟡 Lấy lẻ](DANH-GIA.md#ecc) |
| [git-guardrails-claude-code](https://github.com/mattpocock/skills/tree/main/skills/misc/git-guardrails-claude-code) | Chặn lệnh git nguy hiểm bằng hook | **Matt Pocock** | ✅ |
| [file-organizer](https://github.com/ComposioHQ/awesome-claude-skills/tree/master/file-organizer) | Dọn dẹp, sắp xếp file | **ComposioHQ** | 🟡 |
| [prompt-engineering](https://github.com/NeoLabHQ/context-engineering-kit) | Viết prompt, command, skill | **NeoLabHQ** | 🟡 |

### 🖥️ App hữu ích cho máy Windows

Đây là app cho máy tính, **không phải skill**. Repo này chỉ dẫn link, không chứa file cài:

| App | Dùng để | Tác giả | License | Nên tải? |
|---|---|---|---|---|
| [smooth](https://github.com/fursonek/smooth) | Thay taskbar, Start và Alt+Tab của Windows 11 bằng giao diện mượt, đẹp hơn | **fursonek** | GPL-3.0 | [🟡](DANH-GIA.md#smooth) |
| [argus](https://github.com/Ray-lea/Argus) | Thay Task Manager: xem lại lúc máy chậm, tìm app chiếm cổng hoặc giữ file | **Ray-lea** | AGPL-3.0 | [🟡](DANH-GIA.md#argus) |

<p align="center">
  <a href="DANH-GIA.md#smooth"><img src="https://raw.githubusercontent.com/fursonek/smooth/0b93af734ee2cc3ff02f89d10e24eb874bd22107/docs/images/dark.jpg" width="49%" alt="smooth giao diện tối: cài đặt nhanh, bảng chính và Start nằm trên thanh taskbar mới"></a>
  <a href="DANH-GIA.md#smooth"><img src="https://raw.githubusercontent.com/fursonek/smooth/0b93af734ee2cc3ff02f89d10e24eb874bd22107/docs/images/light.jpg" width="49%" alt="smooth giao diện sáng: thời tiết, bảng chính và Start"></a>
</p>

*smooth, giao diện tối và sáng. Ảnh: [fursonek/smooth](https://github.com/fursonek/smooth).*

<p align="center">
  <a href="DANH-GIA.md#argus"><img src="https://raw.githubusercontent.com/Ray-lea/Argus/f5dcdf717a2207e322218ed03a403c9b4dbb54e8/docs/images/screenshot-en-dark.png" width="85%" alt="Argus: biểu đồ CPU, RAM, ổ đĩa, mạng, GPU và danh sách app kèm mức dùng tài nguyên"></a>
</p>

*Argus 0.10, trang chính. Ảnh: [Ray-lea/Argus](https://github.com/Ray-lea/Argus).*

> [!WARNING]
> Cả hai app đều can thiệp sâu vào Windows và từng bị phần mềm diệt virus cảnh báo ở vài bản. `smooth` chưa có chữ ký số, và "Smooth Pro" không phải bản của tác giả gốc. Hãy đọc đánh giá và cách tải an toàn của [smooth](DANH-GIA.md#smooth) và [argus](DANH-GIA.md#argus) trước.

## 🤝 Góp ý và gửi skill hay

- 💡 [Đề xuất một skill](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=de-xuat-skill.yml)
- 💬 [Góp ý hoặc báo lỗi](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=gop-y.yml)
- 🔧 Muốn tự sửa: đọc [CONTRIBUTING.md](CONTRIBUTING.md)

## 🛣️ Roadmap

| Trạng thái | Việc |
|---|---|
| ✅ | Plugin nhỏ, thử lẻ được từng skill, ghi rõ skill gốc |
| ✅ | Bảo mật, kế hoạch test, ghi nhớ context |
| ✅ | [Hướng dẫn bắt đầu dự án mới](DU-AN-MOI.md) |
| 💡 | Đo xem Claude có chọn đúng skill không |
| 💡 | Ví dụ trước và sau, bản tiếng Anh |

Chi tiết ở [ROADMAP.md](ROADMAP.md).

## 📄 License

Skill của Nguyễn Khang dùng [MIT](LICENSE). `ecc-agents` là của Affaan Mustafa, [MIT](plugins/ecc-agents/LICENSE). Plugin bên thứ ba giữ license của tác giả gốc.
