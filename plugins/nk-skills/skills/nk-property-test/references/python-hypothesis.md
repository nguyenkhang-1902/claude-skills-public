# Python — Hypothesis

Cài: `pip install hypothesis`. Tích hợp thẳng **pytest** (mỗi `@given` là 1 test chạy
nhiều ca). Một trong những engine PBT tốt nhất: shrink mạnh, có DB nhớ ca lỗi cũ.

## Chạy property
```python
from hypothesis import given, assume, settings, strategies as st

@given(st.integers(min_value=0))
def test_roundtrip(n):
    assert parse_amount(format_amount(n)) == n
```
- Chạy bằng `pytest`. Fail → in **falsifying example** đã shrink. Hypothesis tự lưu
  ca lỗi vào `.hypothesis/` và chạy lại trước ở lần sau (regression tự động).
- Số ca: `@settings(max_examples=1000)`. Tái hiện cố định: `@seed(12345)`.

## Strategies (bộ sinh input) — `import hypothesis.strategies as st`
- `st.integers(min_value, max_value)`, `st.floats(allow_nan=False, allow_infinity=False)`
- `st.text()`, `st.characters()`, `st.from_regex(r"...", fullmatch=True)`
- `st.booleans()`, `st.none()`, `st.sampled_from([...])`, `st.just(x)`
- `st.lists(st.integers(), min_size, max_size, unique=True)`, `st.tuples(a, b)`
- `st.dictionaries(keys, values)`, `st.sets(...)`
- `st.builds(MyClass, field=st.integers())`, `st.from_type(MyDataclass)`
- `st.one_of(a, b)`, `arb.map(f)`, `arb.filter(pred)`, `st.composite` cho bộ sinh phức tạp

## Precondition (requires)
`assume(cond)` trong thân test — bỏ ca không hợp lệ. Ưu tiên strategy đúng miền hơn
là `assume` lọc gắt (lọc >~50% ca → Hypothesis cảnh báo).

## Ví dụ theo pattern
```python
# invariant: sort giữ độ dài + là hoán vị (đừng chỉ kiểm "đã sắp xếp")
@given(st.lists(st.integers()))
def test_sort(xs):
    s = my_sort(xs)
    assert all(s[i-1] <= s[i] for i in range(1, len(s)))
    assert sorted(s) == sorted(xs)

# oracle: so với cài đặt chuẩn
@given(st.lists(st.integers()))
def test_sum_oracle(xs):
    assert my_fast_sum(xs) == sum(xs)
```

## Stateful testing (nâng cao)
`RuleBasedStateMachine` + `@rule` → sinh **chuỗi thao tác** ngẫu nhiên và kiểm bất
biến sau mỗi bước (hợp cho cache, hàng đợi, state machine). Rất mạnh cho logic có
trạng thái trong Graph RAG (vd thêm/xoá node rồi kiểm tính nhất quán).

## Áp vào Graph RAG (gợi ý thật)
- Chuẩn hoá embedding: `@given` vector ngẫu nhiên → `norm(normalize(v)) ≈ 1`.
- Rerank: thêm 1 tài liệu đúng vào candidate → nó không bị rớt khỏi top-k (metamorphic).
- Parse/reconcile corpus: round-trip `parse(serialize(x)) == x`.
