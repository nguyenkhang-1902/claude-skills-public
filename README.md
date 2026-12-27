<p align="center">
  <img src="assets/banner.svg" alt="Claude Skills, bộ tổng hợp skill cho Claude Code" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-D97757" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/skill_trong_repo-16-2F6F6B" alt="16 skill trong repo">
  <img src="https://img.shields.io/badge/plugin_bên_thứ_ba-6-3B5B92" alt="6 plugin bên thứ ba">
  <img src="https://img.shields.io/badge/license-MIT-555" alt="MIT">
</p>

> [!IMPORTANT]
> **Đây là repo tổng hợp skill, kèm một số skill cá nhân của Nguyễn Khang.** Phần lớn ý tưởng và nhiều plugin là công sức của các tác giả khác. Tên tác giả được ghi ở **từng skill** bên dưới và trong [ATTRIBUTIONS.md](ATTRIBUTIONS.md).

*A curated Claude Code plugin marketplace, plus some personal skills by Nguyễn Khang. Every skill credits its author. The skills are written in Vietnamese.*

## 🚀 Cài đặt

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

> [!NOTE]
> `nk-skills` cài kèm plugin [superpowers](https://github.com/obra/superpowers) của Jesse Vincent, vì `nk-feature` và `nk-fix` dùng skill của nó. Superpowers có một hook chạy lúc mở phiên. Nếu bạn đã cài superpowers từ nguồn khác, hãy giữ một bản để tránh trùng.

## 🧭 Dùng thế nào

```mermaid
flowchart LR
    A(["Bạn mô tả việc"]) --> B{"Loại việc?"}
    B -->|"Chưa rõ hướng"| T["nk-think"]
    B -->|"Tính năng mới"| F["nk-feature"]
    B -->|"Có lỗi"| X["nk-fix"]
    B -->|"Code xong"| R["nk-review-ship"]
    T --> F
    F --> R
    X --> R
```

| Bạn nói | Skill sẽ chạy |
|---|---|
| "Thiết kế phần này nên làm thế nào?" | `nk-think` |
| "Thêm tính năng xuất báo cáo" | `nk-feature` |
| "Trang này bị lỗi" | `nk-fix` |
| "Code xong rồi, soát lại giúp" | `nk-review-ship` |
| "Tôi không biết dùng skill nào" | `using-this-collection` |

**Tránh skill chạy chồng lên nhau:** mỗi việc chỉ có một skill cầm lái, và phải chốt thiết kế xong mới viết code. Luật này nằm trong `using-this-collection`. Đây là lời dặn cho Claude chứ không phải khóa kỹ thuật, nên hãy chỉ cài những plugin bạn thật sự dùng.

## 📦 Các plugin

### `nk-skills`: phần lõi, nên cài đầu tiên

> 📘 **Khác gì với skill của tác giả khác, vì sao viết riêng, dùng thế nào?** Đọc [báo cáo chi tiết](BAO-CAO.md).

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

### `nk-quality`: nâng chất lượng

```text
/plugin install nk-quality@nguyenkhang
```

| Skill | Dùng để | Tác giả |
|---|---|---|
| [`doubt-driven-development`](plugins/nk-quality/skills/doubt-driven-development/SKILL.md) | Cho một reviewer độc lập phản biện quyết định khó | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |
| [`constraint-driven-development`](plugins/nk-quality/skills/constraint-driven-development/SKILL.md) | Chốt ngưỡng chất lượng, bắt việc hạ chuẩn âm thầm | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |
| [`source-driven-development`](plugins/nk-quality/skills/source-driven-development/SKILL.md) | Viết code theo tài liệu chính thức, có trích nguồn | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |
| [`observability-and-instrumentation`](plugins/nk-quality/skills/observability-and-instrumentation/SKILL.md) | Log, metric, tracing và cảnh báo cho production | [Addy Osmani](https://github.com/addyosmani/agent-skills) · chắt lọc bởi Nguyễn Khang |

### Plugin của tác giả khác

> 🔎 **Có nên tải không?** Xem [đánh giá từng skill](DANH-GIA.md): dùng để làm gì, hợp với ai, lưu ý gì trước khi cài.

Repo này không chép lại code của họ. Mỗi mục trỏ thẳng tới repo gốc, ghim ở một commit cố định. Cần cái nào thì cài cái đó:

```text
/plugin install <tên-plugin>@nguyenkhang
```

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
| [git-guardrails-claude-code](https://github.com/mattpocock/skills/tree/main/skills/misc/git-guardrails-claude-code) | Chặn lệnh git nguy hiểm bằng hook | **Matt Pocock** | ✅ |
| [file-organizer](https://github.com/ComposioHQ/awesome-claude-skills/tree/master/file-organizer) | Dọn dẹp, sắp xếp file | **ComposioHQ** | 🟡 |
| [prompt-engineering](https://github.com/NeoLabHQ/context-engineering-kit) | Viết prompt, command, skill | **NeoLabHQ** | 🟡 |

### 🖥️ Giao diện đẹp cho máy

Đây là app cho máy tính, **không phải skill**. Repo này chỉ dẫn link, không chứa file cài:

| App | Dùng để | Tác giả | License | Nên tải? |
|---|---|---|---|---|
| [smooth](https://github.com/fursonek/smooth) | Thay taskbar, Start và Alt+Tab của Windows 11 bằng giao diện mượt, đẹp hơn | **fursonek** | GPL-3.0 | [🟡](DANH-GIA.md#smooth) |

<p align="center">
  <a href="https://github.com/fursonek/smooth"><img src="https://raw.githubusercontent.com/fursonek/smooth/f8599a83c7216d11eca02cb884f4af203839281f/docs/images/dark.jpg" width="49%" alt="smooth giao diện tối: cài đặt nhanh, bảng chính và Start nằm trên thanh taskbar mới"></a>
  <a href="https://github.com/fursonek/smooth"><img src="https://raw.githubusercontent.com/fursonek/smooth/f8599a83c7216d11eca02cb884f4af203839281f/docs/images/light.jpg" width="49%" alt="smooth giao diện sáng: thời tiết, bảng chính và Start"></a>
</p>

*smooth, giao diện tối và sáng. Ảnh: [fursonek/smooth](https://github.com/fursonek/smooth).*

> [!WARNING]
> `smooth` còn rất mới, file chưa có chữ ký số và từng bị Microsoft Defender báo trojan ở bản cũ. Hãy đọc [đánh giá và cách tải an toàn](DANH-GIA.md#smooth) trước.

## 🤝 Góp ý và gửi skill hay

- 💡 [Đề xuất một skill](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=de-xuat-skill.yml)
- 💬 [Góp ý hoặc báo lỗi](https://github.com/nguyenkhang-1902/claude-skills-public/issues/new?template=gop-y.yml)
- 🔧 Muốn tự sửa: đọc [CONTRIBUTING.md](CONTRIBUTING.md)

## 🛣️ Roadmap

| Trạng thái | Việc |
|---|---|
| ✅ | Chia skill thành plugin nhỏ, ghi tác giả từng skill |
| ✅ | Bản đồ chọn skill và luật tránh chạy chồng |
| ✅ | Mẫu góp ý và đề xuất skill |
| ✅ | Đánh giá từng skill của tác giả khác |
| 💡 | Ví dụ trước và sau cho từng skill |
| 💡 | Bản tiếng Anh |

Chi tiết ở [ROADMAP.md](ROADMAP.md).

## 📄 License

Skill của Nguyễn Khang dùng [MIT](LICENSE). Plugin bên thứ ba giữ license của tác giả gốc.
