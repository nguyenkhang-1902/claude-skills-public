---
name: nk-property-test
description: "Viết test mạnh theo \"hợp đồng\" (requires/ensures) bằng property-based testing — thay vì vài ví dụ, kiểm hàng nghìn input tự sinh rồi thu nhỏ (shrink) ca lỗi về tối giản. Đa ngôn ngữ: Python (Hypothesis), TypeScript/JS (fast-check), Java (jqwik). Dùng khi: viết/củng cố test cho hàm thuần (pure), biến đổi dữ liệu, parse/serialize, format tiền/ngày, invariant, hoặc khi test ví dụ dễ sót ca biên. KHÔNG dùng cho: test tích hợp/E2E, hàm nhiều side-effect/IO."
license: MIT
metadata:
  author: Nguyễn Khang
  version: "2.0.0"
---

# nk-property-test — test theo hợp đồng (property-based)

Lấy *cách nghĩ* của formal verification (hợp đồng `requires`/`ensures`, kiểm với
mọi input) nhưng chạy thực dụng bằng **property-based testing**: khai báo một
tính chất luôn-đúng, để engine sinh hàng nghìn input và tự thu nhỏ ca lỗi.

> KHÔNG phải proof toán học (các ngôn ngữ này không có proof assistant). Nó mạnh
> hơn test ví dụ nhiều bậc, nhưng vẫn là kiểm bằng mẫu — đừng khẳng định "đúng với
> mọi input tuyệt đối".

Workflow dưới đây **giống nhau mọi ngôn ngữ**; chỉ engine + cú pháp khác.

## Chọn engine theo ngôn ngữ

| Ngôn ngữ | Engine | Cài | Reference recipe |
|---|---|---|---|
| **Python** | **Hypothesis** | `pip install hypothesis` | [references/python-hypothesis.md](references/python-hypothesis.md) |
| **TS / JS** | **fast-check** | `npm i -D fast-check` | [references/typescript-fastcheck.md](references/typescript-fastcheck.md) |
| **Java** | **jqwik** (JUnit 5) | thêm dep Maven/Gradle | [references/java-jqwik.md](references/java-jqwik.md) |

Chạy chung runner sẵn có (pytest / vitest-jest / JUnit). **Hỏi người dùng trước**
khi thêm dependency, dù các lib này đều nhẹ.

## Bước 1 — Rút hợp đồng của hàm

Nói ra bằng lời (hỏi người dùng nếu chưa rõ):

- **`requires` (precondition):** input hợp lệ là gì? (vd `b ≠ 0`, chuỗi không rỗng)
- **`ensures` (postcondition/invariant):** output *luôn* thỏa gì, bất kể input hợp
  lệ nào? Đây là thứ sẽ thành property.

## Bước 2 — Chọn property pattern

Ánh xạ `ensures` sang một dạng property kiểm được. Danh mục + recipe đa ngôn ngữ:
[references/property-patterns.md](references/property-patterns.md). Các dạng chính:

- **Round-trip / nghịch đảo:** `decode(encode(x)) == x` (parse/serialize, format).
- **Idempotent:** `f(f(x)) == f(x)` (chuẩn hoá, làm sạch).
- **Invariant:** output luôn thoả bất biến (vd `sort` giữ độ dài & là hoán vị).
- **Oracle / model:** so với một cài đặt chậm-nhưng-đúng.
- **Metamorphic:** quan hệ giữa `f(x)` và `f(biến_đổi(x))`.
- **Never crashes / always valid:** mọi input hợp lệ → không ném lỗi & output hợp khuôn.

## Bước 3 — Viết property test

`requires` → cơ chế "loại ca không hợp lệ" của engine (`assume()` / `fc.pre()` /
`Assume.that()`). `ensures` → biểu thức boolean của property. Cú pháp cụ thể: mở
reference theo ngôn ngữ ở bảng trên. Ví dụ nhanh (Python/Hypothesis):

```python
from hypothesis import given, assume, strategies as st

# ensures: parse ∘ format = identity trên số tiền không âm
@given(st.integers(min_value=0))
def test_roundtrip_money(n):
    assert parse_amount(format_amount(n)) == n

# requires: b ≠ 0  →  ensures: kết quả là số nguyên
@given(st.integers(), st.integers())
def test_divfloor_int(a, b):
    assume(b != 0)                      # precondition
    assert isinstance(div_floor(a, b), int)
```

## Bước 4 — Chạy và đọc ca shrink

Chạy qua runner. Khi đỏ, engine in **ca lỗi đã thu nhỏ** (falsifying example) +
cách tái hiện (seed). Sửa **hàm**, không sửa property cho qua; chạy lại tới xanh.

## Bước 5 (tùy chọn) — Siết thêm 2 tầng

- **Runtime contract:** đầu hàm `assert requires`, trước `return` `assert ensures`
  (ở dev) → bắt vi phạm cả khi chạy thật.
- **Compile-time (proof nhẹ):** TS branded types + exhaustiveness; Python type hints
  + `assert_never`; Java sealed types + switch đầy đủ → "trạng thái sai không biểu
  diễn được".

## Chạy test

Skill này **thiết kế** test mạnh; test runner của dự án lo **chạy** và báo PASS/FAIL
theo convention dự án. Sau khi viết property xong → chạy thật trong chuỗi
"XONG" (test → /code-review).
