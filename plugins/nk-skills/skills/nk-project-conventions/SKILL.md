---
name: nk-project-conventions
description: "Bộ quy tắc & quy trình phát triển dự án chuẩn của Nguyễn Khang (đúc kết từ dự án thực tế) - spec-driven development, format cụ thể từng loại file (constitution/spec/plan/tasks/checklist/data-model/quickstart/nhật ký tiến độ/sổ bẫy), quy ước đặt tên, kỷ luật git/deploy, bảo mật, khung đánh giá skill/tool bên thứ 3, và quy trình bổ sung quy tắc riêng theo từng dự án. Dùng khi bắt đầu dự án mới, viết constitution.md, tạo spec/plan/tasks, review code/config, đánh giá kit/skill/thư viện mới tải về, hoặc chuẩn hóa quy trình làm việc nhóm cho project công ty."
metadata:
  author: "Nguyễn Khang"
---

# 📐 Quy tắc & format dự án chuẩn Nguyễn Khang

Đúc kết từ dự án thực tế. Áp dụng cho cả low-code lẫn code thật. Có 2 phần: (A) quy tắc cố định dùng chung cho mọi dự án, (B) quy tắc mở — do chủ dự án bổ sung/chốt riêng theo từng dự án theo đúng khuôn ở mục 9.

---

## 📁 1. Cấu trúc thư mục dự án chuẩn

```
project-root/
├── .specify/memory/constitution.md   # hiến pháp — nguồn luật cao nhất
├── .specify/templates/                # template spec/plan/tasks/checklist (xem mục 3)
├── specs/
│   └── 00N-ten-tinh-nang/
│       ├── spec.md            # CÁI GÌ — user story + acceptance criteria
│       ├── plan.md            # kế hoạch kỹ thuật, đối chiếu constitution
│       ├── tasks.md           # task rời, có ID T00N
│       ├── research.md        # quyết định kỹ thuật + "sổ bẫy" của tính năng
│       ├── data-model.md      # bảng/entity đụng tới, ✚/✎/⚠ ký hiệu
│       ├── quickstart.md      # kịch bản nghiệm thu thủ công, chạy sau khi build
│       ├── contracts/         # rbac-matrix.md, api-contracts.md, ui-flows.md...
│       ├── checklists/requirements.md   # checklist chất lượng spec trước khi plan
│       └── build/              # script build, đánh số tăng dần (xem mục 5)
├── docs/
│   ├── HDSD-*.md               # hướng dẫn người dùng cuối (theo vai trò)
│   └── van-hanh.md             # sổ vận hành nội bộ IT/dev, không lộ ra UI
├── tools/                       # script vận hành định kỳ + README nêu lịch chạy
├── TIEN_DO.md                   # nhật ký tiến độ — mở file này đầu tiên mỗi phiên
├── CHECKLIST-...-DUYET.md       # 1 file duy nhất gom mọi điểm chờ người quyết định
└── .env / *.example.json        # secret thật .gitignore; luôn kèm bản .example
```

> [!TIP]
> Dự án nhỏ không cần đủ hết — nhưng **constitution.md + TIEN_DO.md + 1 file checklist-chờ-duyệt** 📌 là 3 file tối thiểu nên có ngay từ đầu.

## 🔁 2. Quy trình bắt buộc (không nhảy cóc)

```
constitution → specify → clarify → plan → tasks → analyze → implement
```

Nếu dùng [spec-kit](https://github.com/github/spec-kit): `uvx --from git+https://github.com/github/spec-kit.git specify init .` rồi gọi các lệnh `/speckit-constitution`, `/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-analyze`, `/speckit-implement` theo đúng thứ tự.

> [!IMPORTANT]
> Không tạo cấu hình/code khi chưa có spec + plan + tasks được duyệt.

## 📝 3. Format cụ thể từng loại file

### 🎨 3.0 Quy tắc định dạng trực quan (áp dụng cho MỌI file `.md`)

Mọi file `.md` trong dự án (constitution, spec, plan, tasks, TIEN_DO, checklist, sổ vận hành...) đều phải sinh động, dễ quét bằng mắt — **không viết thuần văn bản**:

- **Icon thay/kèm nhãn chữ** ở đầu heading, bullet trạng thái để quét nhanh:
  - ✅ hoàn thành · ❌ thất bại/từ chối · ⚠️ cảnh báo/rủi ro · 🚧 đang làm · ⏸️ tạm dừng chờ duyệt · 🔜 sắp làm
  - 🔒 bảo mật · 🐛 lỗi/bug · 💡 quyết định/ý tưởng · 📌 quan trọng cố định · 🎯 mục tiêu/success criteria · 📅 mốc thời gian
  - ✚ thêm mới · ✎ sửa · 🗑️ xóa (nhất quán với ký hiệu `data-model.md` ở mục 3.5)
- **Màu sắc bằng GitHub alert block** — dùng `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]` cho đoạn cần nổi bật; GitHub/VS Code tự tô màu, không cần chèn HTML/CSS.
- Bảng nhiều dòng trạng thái (checklist, tasks, RBAC-matrix) nên có cột icon trạng thái riêng biệt, không nhồi icon vào giữa câu.
- Không lạm dụng: icon dùng để phân loại/định vị nhanh, không thay thế nội dung — mỗi heading tối đa 1 icon, mỗi dòng bullet tối đa 1 icon đầu dòng.

### 📜 3.1 `constitution.md`

```markdown
# HIẾN PHÁP DỰ ÁN — [TÊN DỰ ÁN]

> `constitution.md` · phiên bản X.Y · theo Spec-Driven Development
> Nền tảng bất biến mọi spec/plan/task phải tuân. Xung đột → hiến pháp thắng.

## 0. 🧭 Bối cảnh dự án
[Dự án làm gì, cho ai, do bộ phận nào vận hành]

### Đọc trước khi dựng
1. Spec là nguồn sự thật — trình tự constitution→specify→clarify→plan→tasks→analyze→implement
2. Làm từng phần, human-in-the-loop mỗi mốc
3. Đọc [tài liệu khởi động/mô hình dữ liệu] trước khi tạo cấu trúc — không tự bịa
4. 🔒 Không bao giờ commit bí mật — mọi secret nằm trong .env, đã .gitignore
5. ⚠️ Không thí nghiệm trên production
6. Gặp mơ hồ → hỏi, không đoán. Ghi giả định vào [CẦN DUYỆT]

## 🏛️ Core Principles (NON-NEGOTIABLE)
### Điều 1 — Đơn giản & dùng tính năng sẵn có
### Điều 2 — Nghiệm thu theo tiêu chí; TDD cho logic quan trọng
### Điều 3 — Quy ước đặt tên nhất quán
### Điều 4 — Hằng số thay cho magic value
### Điều 5 — Kỷ luật cấu trúc
### Điều 6 — Tài liệu (giải thích "tại sao")
### Điều 7 — Thiết kế cho quy mô & suy giảm duyên dáng
### Điều 8 — Ưu tiên nền tảng/thư viện đã kiểm chứng
### Điều 9 — UI sạch, responsive, bản địa hóa
### Điều 10 — 🔒 Bảo mật & quyền riêng tư là trên hết
### Điều 11 — Bản địa hóa & bối cảnh Việt Nam
[Nội dung chi tiết từng điều: xem mục 4 — có thể bớt/thêm điều tùy dự án]

## ⚙️ Nền tảng & hạ tầng (đã chốt)
[Stack, database, deploy target — chốt một lần, ít sửa]

## ➕ Quy tắc riêng của dự án [TÊN]
[BẮT BUỘC CÓ — đây là chỗ chứa mọi luật đặc thù dự án. Xem mục 9 cách viết]

## 🔁 Quy trình Spec-Driven (cách dùng hiến pháp này)
[sơ đồ lệnh /speckit-...]

## 🏛️ Governance
- Đứng trên mọi spec/plan/task/config
- Sửa đổi: ghi lý do, tăng version (MAJOR đổi/bỏ nguyên tắc · MINOR thêm · PATCH chỉnh chữ), cập nhật ngày
- Phát hiện phải vi phạm 1 điều để khả thi → dừng, báo người duyệt

**Version**: X.Y | **Ratified**: YYYY-MM-DD | **Last Amended**: YYYY-MM-DD
> 📅 Changelog: vX.Y (ngày) — [tóm tắt thay đổi]
```

### 🧭 3.2 `spec.md` (mô tả CÁI GÌ, không đi vào kỹ thuật)

```markdown
# Feature Specification: [TÊN TÍNH NĂNG]
**Feature Branch**: `[00N-ten-tinh-nang]` | **Created**: [DATE] | **Status**: 🚧 Draft

## User Scenarios & Testing (mandatory)
### User Story 1 - [Tên ngắn] (Priority: P1)
[Mô tả hành trình người dùng bằng ngôn ngữ thường]
**Why this priority**: ...
**Independent Test**: [cách test độc lập, không cần story khác]
**Acceptance Scenarios**:
1. **Given** [trạng thái ban đầu], **When** [hành động], **Then** [kết quả mong đợi]

### Edge Cases
- ⚠️ Chuyện gì xảy ra khi [điều kiện biên]?

## Requirements (mandatory)
### Functional Requirements
- **FR-001**: System MUST [khả năng cụ thể]
- **FR-002**: System MUST [...] — đánh dấu **[NEEDS CLARIFICATION: ...]** nếu chưa rõ
### Key Entities (nếu có dữ liệu)
- **[Entity]**: [đại diện cho gì, thuộc tính chính, KHÔNG nói implementation]

## 🎯 Success Criteria (mandatory) — đo được, không nhắc công nghệ
- **SC-001**: [mốc đo được, vd "hoàn tất trong <2 phút"]

## 💡 Assumptions
- [giả định khi mô tả chưa nói rõ — LUÔN ghi ra, không giấu]
```

☑️ Checklist chất lượng trước khi sang `plan` (`checklists/requirements.md`): không có chi tiết kỹ thuật, viết cho người không rành kỹ thuật đọc được, không còn `[NEEDS CLARIFICATION]`, mọi success criteria đo được và không phụ thuộc công nghệ, phạm vi rõ ràng.

### 🗺️ 3.3 `plan.md`

```markdown
# Implementation Plan: [FEATURE]
**Branch**: `[00N-...]` | **Date**: [DATE] | **Spec**: [link]

## Summary
[Yêu cầu chính + hướng kỹ thuật, rút từ spec]

## Technical Context
**Language/Version**: ... **Primary Dependencies**: ... **Storage**: ...
**Testing**: ... **Target Platform**: ... **Performance Goals**: ...
**Constraints**: ... **Scale/Scope**: ...

## 🏛️ Constitution Check
[Đối chiếu từng điều liên quan trong constitution — pass/vi phạm]

## Project Structure
### Documentation (this feature)
[cây thư mục specs/00N-.../ sẽ sinh ra]
### Source Code (repository root)
[cây thư mục code thật sẽ đụng tới — path cụ thể]

## ⚠️ Complexity Tracking
> Chỉ điền nếu Constitution Check có vi phạm cần biện minh
| Vi phạm | Vì sao cần | Lựa chọn đơn giản hơn bị loại vì sao |
```

### ✅ 3.4 `tasks.md`

Format từng dòng: `[ID] [P?] [Story] Mô tả có path file cụ thể`
- `[P]` = chạy song song được (khác file, không phụ thuộc)
- `[Story]` = gắn task vào user story (US1/US2...) để trace
- Nhóm theo Phase: Setup → Foundational (chặn mọi story) → từng User Story (ưu tiên P1 trước) → Polish
- Mỗi story có **🎯 Checkpoint**: xong story này phải chạy độc lập được, test được, demo được.

### 🗄️ 3.5 `data-model.md` (khi tính năng đụng dữ liệu)

Ký hiệu bắt buộc: `✚` thêm mới · `✎` sửa · `⚠` cần verify khi implement · `[CẦN DUYỆT]` chờ người quyết định.
Mỗi bảng/entity: bảng field | hành động | ghi chú (default, nguồn dữ liệu, nơi khác đang dùng field cũ cần sửa theo). Có sơ đồ chuyển trạng thái (ASCII) nếu entity có state machine.

### 🚀 3.6 `quickstart.md` (kịch bản nghiệm thu thủ công)

Chạy SAU mỗi nhóm implement, đánh số nhóm theo tính năng con. Mỗi bước: hành động → kết quả mong đợi → mã tham chiếu (`✔ AS-2, FR-004`) để trace ngược lên spec. Kết thúc mỗi nhóm RBAC-sensitive: tạo user test theo từng role, đăng nhập riêng kiểm, xóa/tắt user test sau khi xong.

### 🔐 3.7 `contracts/rbac-matrix.md` (khi có phân quyền)

Bảng ma trận: role × bảng/resource × quyền (V/C/U/D) × data-scope (vd theo chi nhánh). Mục field-level riêng: field nhạy cảm nào ai thấy/không thấy. Mục "Nghiệm thu contract": liệt kê kịch bản test cụ thể theo từng role + 1 dòng regression bắt buộc (role hệ thống/service account không bị ảnh hưởng).

### 📖 3.8 Nhật ký tiến độ (`TIEN_DO.md`)

Header cố định:
```markdown
# [DỰ ÁN] — NHẬT KÝ TIẾN ĐỘ & HƯỚNG DẪN TIẾP TỤC
> Cập nhật: **YYYY-MM-DD**. Mở file này đầu tiên là biết đang ở đâu và làm gì tiếp.
> Mọi điểm chờ người quyết định đã gom về file [CHECKLIST-...-DUYET.md].
```
Sau đó là các mục đánh số theo đợt làm việc (`## 0. ĐỢT ...`, `## 0b. ĐỢT ...`), mỗi mục có `- [x] ✅` việc đã xong (kèm số liệu/bằng chứng cụ thể, không chỉ ghi "xong") và `- [ ] 🔜` việc còn lại + ai phải làm tiếp. Luôn **thêm mục mới ở cuối**, không sửa mục cũ (trừ đính chính rõ ràng) — để dễ rebase khi 2 người cùng sửa file.

### ☑️ 3.9 Checklist chờ duyệt (`CHECKLIST-...-DUYET.md`)

3 nhóm cố định:
```markdown
## A. 👀 Nhìn nhanh mỗi trang/màn hình (render, 5 giây/mục)
- [x] A1. [Tên màn hình] — [kết quả]. ✅ PASS.
## B. 🧪 Thao tác thử (đã test bằng dữ liệu thật + dọn sạch)
- [x] B1. [Luồng] — [kết quả cụ thể]
## C. 💡 Quyết + đầu vào (không cần ngồi máy — cần người quyết hoặc cấp dữ liệu)
- [ ] C1. [Việc] ⏸️ tạm dừng, chờ [ai] ([cần gì])
```
Mỗi mục có mã (`A1`, `B3`, `C7`) để tham chiếu chéo từ nhật ký tiến độ.

### ⚙️ 3.10 Sổ vận hành nội bộ (`docs/van-hanh.md`)

```markdown
# ⚙️ Sổ vận hành kỹ thuật (nội bộ — KHÔNG hiện trên UI người dùng)
## [Chủ đề — vd "In tem QR"]
- Lệnh chạy: `...`
- Tham số hay dùng: `...`
## Lệnh hay dùng
- [Việc]: `lệnh cụ thể` (kèm điều kiện môi trường sandbox/prod nếu khác nhau)
```
Tách bạch tuyệt đối với `docs/HDSD-*.md` (tài liệu người dùng cuối — viết theo đúng menu họ thấy, không thuật ngữ kỹ thuật, không lệnh dòng lệnh).

### 🛠️ 3.11 Header script build (`specs/00N-.../build/NN-ten-viec.py`)

```python
# -*- coding: utf-8 -*-
# [Làm gì] — [Tại sao / bối cảnh quyết định]
# CÁCH LÀM: [logic tóm tắt nếu không hiển nhiên]
# ⚠️ [Cảnh báo nếu thao tác không đảo ngược được / có điều kiện tiên quyết]
#
#   python NN-ten-viec.py --base http://localhost:13001 [tham số]   (sandbox trước)
#   python NN-ten-viec.py --base http://localhost:13000 [tham số]   (rồi prod)
```
Nguyên tắc: đọc credential từ `.env` (không hard-code), có `--apply` để phân biệt dry-run/ghi thật (mặc định KHÔNG ghi), tự suy đường dẫn gốc repo từ vị trí file, in rõ kết quả từng mục xử lý.

## 🏛️ 4. 11 điều hiến pháp — nội dung mẫu (chỉnh theo stack thật)

1. **Đơn giản & dùng tính năng sẵn có** — KISS/YAGNI, ưu tiên tính năng nền tảng/thư viện có sẵn trước khi tự viết.
2. **Nghiệm thu rõ ràng** — mỗi tính năng có kịch bản nghiệm thu; logic nghiệp vụ quan trọng → TDD, coverage ≥85%.
3. **Đặt tên nhất quán** — kỹ thuật `snake_case`, hiển thị theo ngôn ngữ người dùng; code `camelCase`/`PascalCase`/`UPPER_SNAKE`/`kebab-case`; một bộ thuật ngữ nghiệp vụ, không lẫn đồng nghĩa.
4. **Hằng số thay magic value** — enum/constants tập trung, config môi trường ở `.env`.
5. **Kỷ luật cấu trúc** — một trách nhiệm/module; nên tách khi file vượt ~250 dòng (để LLM đọc gọn), trần cứng 700 dòng/file. Tên file mô tả đủ để `grep`/Glob đoán nội dung mà không cần mở (JS/TS/shell dùng `kebab-case` dài; Python dùng `snake_case` dài vì `import` bắt buộc). Ngoại lệ: `.md`, file config, `.env`, script bash.
6. **Tài liệu hóa** — giải thích "tại sao", cập nhật cùng lúc với thay đổi.
7. **Thiết kế cho quy mô & suy giảm duyên dáng** — phân trang/index, timeout khi phụ thuộc ngoài hỏng, backup bắt buộc.
8. **Ưu tiên nền tảng đã kiểm chứng** — ghim version trước production.
9. **UI sạch, responsive, bản địa hóa.**
10. 🔒 **Bảo mật & quyền riêng tư trên hết** — RBAC + data-scope, mã hóa secret, không log dữ liệu nhạy cảm.
11. **Bản địa hóa đúng ngữ cảnh** — ngôn ngữ/định dạng/múi giờ chốt từ đầu.

## 🛠️ 5. Quy ước script/build

- Đánh số tăng dần toàn dự án (không theo từng người) — xem số cuối trước khi tạo file mới (`ls build/ | sort | tail`).
- Dry-run mặc định, cần cờ `--apply` mới ghi thật.
- Idempotent khi có thể (upsert theo khóa ổn định, không luôn insert mới).
- ⚠️ Sửa field/enum trên bảng cũ → rà lại whitelist/quyền của TẤT CẢ role đang dùng bảng đó, không chỉ role đang sửa.

## 👥 6. Làm nhóm (≥2 người, chung 1 nhánh chính)

- `git pull --rebase origin main` trước khi bắt đầu và trước mỗi lần push. Bị từ chối push → rebase lại, **không bao giờ** `--force`.
- Sandbox trước, prod sau; báo người kia một tiếng trước khi ghi prod.
- Không xóa/đổi tài khoản dịch vụ, role hệ thống, mật khẩu chung mà không báo trước.
- File hay đụng (nhật ký, checklist) → luôn thêm ở cuối, commit ngay, rebase thường xuyên.
- Quy trình 1 thay đổi: `pull --rebase` → script (số kế tiếp) → sandbox → verify → báo người kia → prod → `commit` → `pull --rebase` → `push` → F5 kiểm.

> [!WARNING]
> Bị từ chối push (`rejected`/`fetch first`) → luôn `git pull --rebase`, **tuyệt đối không** `git push --force`.

## 🪤 7. Sổ bẫy (pitfall log)

Mỗi `research.md` có mục **"Bài học nền tảng PHẢI tuân"** — liệt kê lỗi hệ thống/API/tool đã gặp và cách né, đánh số để tham chiếu (vd "sổ bẫy 12a–12d"). Trước khi viết script/tính năng mới tương tự → đọc lại mục này trước. Đây là tài sản tri thức, quan trọng hơn code, không được để mất khi đổi người làm.

## 🔒 8. Bảo mật — checklist tối thiểu

RBAC + data-scope theo đơn vị/chi nhánh · field nhạy cảm chặn ở tầng dữ liệu (không chỉ ẩn UI) · test nghiệm thu quyền bằng user thật cho từng role · service account dùng quyền tối thiểu, không dùng tài khoản admin gốc cho automation · ghim version trước production · secret không commit, luôn kèm `.example`.

### 🧪 8.1 Kiểm bất biến luồng tiền/trạng thái (property-check)

Luồng **tiền / khó-hoàn-tác / có state machine** (tạm ứng lương, chấm công→công nợ, đơn hàng, ví điểm) cần hơn vài unit-test tay. Dùng **explicit-state model checking**: khai trạng thái đầu + các hành động (pre qua raise ValueError / apply) + **bất biến** (tiền không âm, không overpay, không hoàn quá đã trả), rồi dò **MỌI trạng thái tới được** và kiểm bất biến ở từng cái. Pass = chứng minh cho model + biên đã khai, không phải "may không gặp lỗi".

Template sẵn: [`assets/money_property_check.py`](assets/money_property_check.py) — thay khối "HÀM THẬT" bằng import hàm thuần của project; kèm red-test tự bắt bug overpay + in đường-đi phản-ví-dụ (`python money_property_check.py`). Khớp Điều 2 hiến pháp (nghiệm thu logic quan trọng) và luật ponytail "money/security path để lại 1 check".

## ➕ 9. Quy tắc bổ sung theo từng dự án — khuôn cố định

Mục 1–8 là **luật chung, không đổi**. Mỗi dự án mới có thêm **"Quy tắc riêng của dự án [TÊN]"** — đây là phần MỞ, chủ động thêm hoặc để Claude hỏi khi bắt đầu dự án.

**Khi bắt đầu dự án mới, hỏi/xác nhận đủ các mục sau** (nếu chưa có câu trả lời, hỏi từng mục, không tự đoán rồi ghi vào constitution):

1. **Bối cảnh & phạm vi** — dự án phục vụ ai, bộ phận nào vận hành, KHÔNG làm gì (ranh giới rõ tránh lan phạm vi).
2. **Nền tảng & hạ tầng đã chốt** — stack, database, nơi deploy, domain/port, có sẵn hệ thống nào phải KHÔNG được đụng vào.
3. **Nguồn dữ liệu & đồng bộ** — đồng bộ 1 chiều hay 2 chiều với hệ khác, khóa khớp bản ghi là gì (email/mã số...), xóa hay chỉ đánh dấu ngừng hoạt động để giữ lịch sử.
4. **Phân quyền** — có bao nhiêu role nghiệp vụ, có data-scope theo đơn vị/chi nhánh không, field nào tuyệt đối nhạy cảm (key, lương, PII).
5. **Vận hành định kỳ** — có job chạy nền không (đồng bộ, tính toán, cảnh báo), tần suất, cơ chế trigger (Task Scheduler / cron / server nền) — **chỉ chọn MỘT cơ chế**, ghi rõ trong docs để tránh 2 nơi cùng chạy đè nhau.
6. **Backup & khôi phục** — tần suất, script cụ thể, có test restore thử chưa.
7. **Người duyệt cuối** — ai là người chốt quyết định khi có mơ hồ/xung đột — mọi điểm chờ quyết định gom về 1 file checklist báo người này.
8. **Ràng buộc đặc thù nghiệp vụ** — luật riêng ngành/công ty phải tuân (vd quy định bảo vệ dữ liệu, quy chế tài chính nội bộ) không nằm trong 11 điều chung.

Ghi kết quả vào đúng mục `## Quy tắc riêng của dự án [TÊN]` trong `constitution.md` (xem khuôn ở mục 3.1), đánh số như `1. ... 2. ...` — không viết prose tự do, để dễ tham chiếu chéo từ spec/plan sau này.

> [!NOTE]
> Khi giữa chừng dự án phát sinh luật mới (do gặp sự cố, hoặc quyết định mới) → thêm vào đúng mục "Quy tắc riêng của dự án", tăng version constitution theo mục 3.1/Governance, **không** sửa chèn vào giữa các điều 1–11 chung.

## 🚦 10. Khung đánh giá skill / tool / thư viện bên thứ 3 (3 nhóm)

Khi gặp 1 kit/skill-pack/thư viện mới (vd tải về 1 boilerplate, 1 bộ skill Claude Code, 1 package lạ) — **không cài/bật tất cả**. Lọc từng mục qua 3 nhóm sau rồi mới quyết định:

| Nhóm | Tiêu chí | Hành động |
|---|---|---|
| 🟢 **Khuyên dùng** | Khớp thẳng stack hiện tại (Python/AI-RAG/Neo4j/Docker/git/prompt engineering), không cần API key trả phí mới, không tốn thêm RAM đáng kể trên máy 16GB, không trùng skill/quy trình đã có | Dùng ngay, có thể đưa vào bộ skill chuẩn |
| 🟡 **Có thể cần** | Chỉ phục vụ 1 loại task cụ thể chưa chắc xảy ra (vd cần UI, cần trích PDF/docx, cần xử lý ảnh/video), đòi hỏi API key/thư viện ngoài, hoặc đúng domain nhưng chưa đủ ưu tiên | Ghi chú lại, chỉ bật/cài khi task thật sự chạm tới — không bật mặc định toàn cục |
| 🔴 **Không cần** | Ngoài phạm vi dự án hiện tại (game/3D/mobile/e-commerce/marketing-design...), hoặc chức năng trùng lặp skill/quy trình đã có sẵn (vd 1 kanban board trùng `TIEN_DO.md`) | Bỏ qua, không cài — tránh phình bộ skill và tốn context |

> [!TIP]
> Luôn hỏi 3 câu trước khi xếp nhóm: (1) Có đụng đúng việc mình đang làm không? (2) Có tốn thêm setup/RAM/API key không cần thiết không? (3) Có bị trùng với skill/quy trình mình đã có rồi không?

## 🧭 Cách dùng skill này

- Viết bất kỳ file `.md` nào của dự án → luôn áp mục 3.0 (icon + màu sắc), dù đang dùng format nào ở mục 3.1–3.11.
- Bắt đầu dự án mới → dùng mục 1–3 dựng bộ khung file, dùng mục 9 để hỏi đủ 8 mục trước khi viết `constitution.md`.
- Review code/PR → đối chiếu mục 4, 5.
- Nhiều người cùng code → áp mục 6.
- Viết tài liệu dự án → áp mục 3.8–3.10.
- Gặp lỗi lặp lại → ghi vào sổ bẫy theo mục 7, không chỉ sửa rồi quên.
- Tải về 1 kit/skill-pack/thư viện mới → áp khung 3 nhóm ở mục 10 trước khi quyết định giữ gì, bỏ gì.
