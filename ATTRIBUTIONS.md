# Tác giả và nguồn

Nếu bạn là tác giả và muốn sửa hoặc gỡ phần ghi công, hãy [mở một issue](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=gop-y.yml).

## Skill nằm trong repo

### nk-skills

| Skill | Dùng để | Tác giả |
|---|---|---|
| [`using-this-collection`](plugins/nk-skills/skills/using-this-collection/SKILL.md) | Bản đồ chọn skill và luật tránh chạy chồng | Nguyễn Khang |
| [`nk-think`](plugins/nk-skills/skills/nk-think/SKILL.md) | Suy luận, chốt thiết kế trước khi code | Nguyễn Khang · ý tưởng từ [Jesse Vincent](https://github.com/obra/superpowers), [Matt Pocock](https://github.com/mattpocock/skills), [mankidev](https://github.com/mankidev/antialgorithm) |
| [`nk-feature`](plugins/nk-skills/skills/nk-feature/SKILL.md) | Làm tính năng mới từ ý tưởng tới commit | Nguyễn Khang |
| [`nk-fix`](plugins/nk-skills/skills/nk-fix/SKILL.md) | Sửa bug: tái hiện, tìm căn nguyên, viết test, sửa | Nguyễn Khang |
| [`nk-review-ship`](plugins/nk-skills/skills/nk-review-ship/SKILL.md) | Soát code, rà bảo mật rồi phát hành | Nguyễn Khang |
| [`nk-property-test`](plugins/nk-skills/skills/nk-property-test/SKILL.md) | Test theo hợp đồng cho Python, TypeScript, Java | Nguyễn Khang · cảm hứng từ [Anthropic Rattle](https://github.com/anthropics/rattle) |
| [`nk-project-conventions`](plugins/nk-skills/skills/nk-project-conventions/SKILL.md) | Khung spec, plan, tasks và quy ước dự án | Nguyễn Khang · trình tự theo [GitHub spec-kit](https://github.com/github/spec-kit), cách báo cáo subagent theo [Jesse Vincent](https://github.com/obra/superpowers) |
| [`write-less`](plugins/nk-skills/skills/write-less/SKILL.md) | Chặn code thừa trước khi viết | Nguyễn Khang · chưng cất từ [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) |
| [`git-sync-helper`](plugins/nk-skills/skills/git-sync-helper/SKILL.md) | Pull, commit, push an toàn, không force push | Nguyễn Khang |
| [`nk-handoff`](plugins/nk-skills/skills/nk-handoff/SKILL.md) | Bàn giao việc dở sang phiên khác | Nguyễn Khang |
| [`nk-recap`](plugins/nk-skills/skills/nk-recap/SKILL.md) | Tóm tắt cả phiên trong một dòng | Nguyễn Khang |
| [`nk-sheet-chitieu`](plugins/nk-skills/skills/nk-sheet-chitieu/SKILL.md) | Dựng Google Sheet quản lý chi tiêu | Nguyễn Khang |

### nk-quality

| Skill | Dùng để | Tác giả |
|---|---|---|
| [`doubt-driven-development`](plugins/nk-quality/skills/doubt-driven-development/SKILL.md) | Cho một reviewer độc lập phản biện quyết định khó | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |
| [`constraint-driven-development`](plugins/nk-quality/skills/constraint-driven-development/SKILL.md) | Chốt ngưỡng chất lượng, bắt việc hạ chuẩn âm thầm | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |
| [`source-driven-development`](plugins/nk-quality/skills/source-driven-development/SKILL.md) | Viết code theo tài liệu chính thức, có trích nguồn | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |
| [`observability-and-instrumentation`](plugins/nk-quality/skills/observability-and-instrumentation/SKILL.md) | Log, metric, tracing và cảnh báo cho production | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |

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

## License của các nguồn được chắt lọc

| Nguồn | Tác giả | Dùng trong |
|---|---|---|
| [agent-skills](THIRD_PARTY_LICENSES/addyosmani-agent-skills.txt) | Addy Osmani | cả 4 skill của `nk-quality` |
| [ponytail](THIRD_PARTY_LICENSES/ponytail.txt) | DietrichGebert | `write-less` |
| [superpowers](THIRD_PARTY_LICENSES/superpowers.txt) | Jesse Vincent | `nk-think`, `nk-project-conventions` |
| [mattpocock/skills](THIRD_PARTY_LICENSES/mattpocock-skills.txt) | Matt Pocock | `nk-think` |
| [antialgorithm](THIRD_PARTY_LICENSES/antialgorithm.txt) | mankidev | `nk-think` |
| [spec-kit](THIRD_PARTY_LICENSES/spec-kit.txt) | GitHub | `nk-project-conventions` |
