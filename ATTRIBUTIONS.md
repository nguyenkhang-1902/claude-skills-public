# Tác giả và nguồn

Nếu bạn là tác giả và muốn sửa hoặc gỡ phần ghi công, hãy [mở một issue](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=gop-y.yml).

## Skill nằm trong repo

Skill `nk-...` do **Nguyễn Khang tự viết lại**. Cột "Skill gốc và nguồn" ghi ý tưởng lấy từ skill nào, của ai.

### nk-skills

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

### nk-quality

| Skill | Dùng để | Người viết | Skill gốc và nguồn | Cài lẻ |
|---|---|---|---|---|
| [`doubt-driven-development`](plugins/nk-quality/skills/doubt-driven-development/SKILL.md) | Cho một reviewer độc lập phản biện quyết định khó | Nguyễn Khang (chắt lọc) | [doubt-driven-development](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |
| [`constraint-driven-development`](plugins/nk-quality/skills/constraint-driven-development/SKILL.md) | Chốt ngưỡng chất lượng, bắt việc hạ chuẩn âm thầm | Nguyễn Khang (chắt lọc) | [constraint-driven-development](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |
| [`source-driven-development`](plugins/nk-quality/skills/source-driven-development/SKILL.md) | Viết code theo tài liệu chính thức, có trích nguồn | Nguyễn Khang (chắt lọc) | [source-driven-development](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |
| [`observability-and-instrumentation`](plugins/nk-quality/skills/observability-and-instrumentation/SKILL.md) | Log, metric, tracing và cảnh báo cho production | Nguyễn Khang (chắt lọc) | [observability-and-instrumentation](https://github.com/addyosmani/agent-skills) của Addy Osmani | ✅ |

## Agent chép nguyên văn

Hai agent trong plugin `ecc-agents` là của **Affaan Mustafa**, không chỉnh sửa gì, kèm [license MIT](plugins/ecc-agents/LICENSE).

| Agent | Dùng để | Tác giả | Bản gốc |
|---|---|---|---|
| [`rag-pipeline-reviewer`](plugins/ecc-agents/agents/rag-pipeline-reviewer.md) | Soát hệ thống RAG: chia đoạn, tìm kiếm, rerank, trích dẫn, bộ đánh giá | **Affaan Mustafa** | [ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/rag-pipeline-reviewer.md) |
| [`silent-failure-hunter`](plugins/ecc-agents/agents/silent-failure-hunter.md) | Tìm lỗi bị nuốt im lặng, giá trị mặc định che lỗi thật | **Affaan Mustafa** | [ECC](https://github.com/affaan-m/ECC/blob/88e768f5966094ce7ee163d205ce61c0a566ae31/agents/silent-failure-hunter.md) |

## Plugin trỏ tới repo gốc

Không có file nào của các plugin này nằm trong repo.

| Plugin | Dùng để | Tác giả | License | Nên tải? |
|---|---|---|---|---|
| [`superpowers`](https://github.com/obra/superpowers) | TDD, debug có hệ thống, viết và chạy plan. Được cài kèm `nk-skills` | **Jesse Vincent** | MIT | [✅ Nên tải](DANH-GIA.md#superpowers) |
| [`mattpocock-skills`](https://github.com/mattpocock/skills) | Grilling, spec, ticket, domain modeling, prototype | **Matt Pocock** | MIT | [✅ Nên tải](DANH-GIA.md#mattpocock-skills) |
| [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Tra cứu thiết kế UI/UX, kèm skill banner, slide, thương hiệu | **nextlevelbuilder** | MIT | [🟡 Tùy nhu cầu](DANH-GIA.md#ui-ux-pro-max) |
| [`planning-with-files`](https://github.com/OthmanAdi/planning-with-files) | Giữ kế hoạch trong file để không mất khi hết context | **OthmanAdi** | MIT | [🟡 Tùy nhu cầu](DANH-GIA.md#planning-with-files) |
| [`caveman`](https://github.com/JuliusBrussee/caveman) | Chế độ trả lời cực ngắn, tự bật sau khi cài | **Julius Brussee** | Apache-2.0 | [⏸️ Chưa cần](DANH-GIA.md#caveman) |
| [`pict-test-designer`](https://github.com/omkamal/pypict-claude-skill) | Thiết kế test case theo cặp (pairwise) | **omkamal** | MIT | [🟡 Tùy nhu cầu](DANH-GIA.md#pict-test-designer) |

## Ảnh nằm trong repo

`assets/smooth-0.7.1-vi.webp` là giao diện của app [smooth](https://github.com/fursonek/smooth), tác giả **fursonek**, GPL-3.0. Nguyễn Khang ghép ảnh từ lệnh `--render` có sẵn trong app. Các ảnh khác được dẫn link thẳng từ repo của tác giả.

## License của các nguồn

| Nguồn | Tác giả | Dùng trong |
|---|---|---|
| [agent-skills](THIRD_PARTY_LICENSES/addyosmani-agent-skills.txt) | Addy Osmani | cả 4 skill của `nk-quality` |
| [ECC](THIRD_PARTY_LICENSES/ecc.txt) | Affaan Mustafa | `nk-security`, `nk-test-plan`, `nk-memory`, `nk-review-ship`; 2 agent của `ecc-agents` (chép nguyên văn) |
| [ponytail](THIRD_PARTY_LICENSES/ponytail.txt) | DietrichGebert | `nk-feature` |
| [superpowers](THIRD_PARTY_LICENSES/superpowers.txt) | Jesse Vincent | `nk-think`, `nk-project-conventions` |
| [mattpocock/skills](THIRD_PARTY_LICENSES/mattpocock-skills.txt) | Matt Pocock | `nk-think`, `nk-fix` |
| [antialgorithm](THIRD_PARTY_LICENSES/antialgorithm.txt) | mankidev | `nk-think` |
| [spec-kit](THIRD_PARTY_LICENSES/spec-kit.txt) | GitHub | `nk-project-conventions` |
