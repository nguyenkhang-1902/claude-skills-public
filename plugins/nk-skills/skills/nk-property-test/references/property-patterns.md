# Property patterns (đa ngôn ngữ)

Nạp khi cần chọn dạng property. Mỗi pattern = một cách biến `ensures` thành thứ
kiểm được với mọi input tự sinh. **Pattern không phụ thuộc ngôn ngữ**; snippet dưới
minh hoạ bằng TS cho gọn — cú pháp native từng engine xem file reference tương ứng
(python-hypothesis / typescript-fastcheck / java-jqwik).

## Catalog pattern (kèm recipe)

### 1. Round-trip / nghịch đảo
Khi có cặp hàm ngược nhau (encode↔decode, serialize↔parse, format↔parse).
```ts
fc.property(arb, (x) => decode(encode(x)) === x)        // hoặc deepEqual
```

### 2. Idempotent
Áp 2 lần = áp 1 lần (chuẩn hoá, trim, dedupe, làm sạch HTML).
```ts
fc.property(arb, (x) => deepEqual(f(f(x)), f(x)))
```

### 3. Invariant / bất biến cấu trúc
Output giữ một tính chất bất kể input. Ví dụ `sort`:
```ts
fc.property(fc.array(fc.integer()), (xs) => {
  const s = sort(xs);
  const sorted = s.every((v, i) => i === 0 || s[i - 1] <= v);
  const samelen = s.length === xs.length;
  const perm = deepEqual([...s].sort((a,b)=>a-b), [...xs].sort((a,b)=>a-b));
  return sorted && samelen && perm;   // đừng chỉ kiểm "đã sắp xếp"!
})
```

### 4. Oracle / model-based
So với một cài đặt khác chậm-nhưng-chắc-đúng (hoặc hàm chuẩn của ngôn ngữ).
```ts
fc.property(fc.array(fc.integer()), (xs) =>
  deepEqual(myFastSum(xs), xs.reduce((a,b)=>a+b, 0)))
```

### 5. Metamorphic
Không biết output đúng tuyệt đối, nhưng biết **quan hệ** khi biến đổi input.
```ts
// thêm 1 phần tử thì độ dài kết quả không giảm
fc.property(fc.array(fc.string()), fc.string(), (xs, y) =>
  filterValid([...xs, y]).length >= filterValid(xs).length)
```

### 6. Commutative / associative
`f(a,b) === f(b,a)` ; `f(f(a,b),c) === f(a,f(b,c))` (merge, union, cộng tiền).

### 7. Never crashes / always valid output
Hàm không ném lỗi với mọi input hợp lệ, và output luôn hợp khuôn (vd luôn parse
lại được, luôn khớp schema zod).
```ts
fc.property(arbInput, (x) => { const r = f(x); return Schema.safeParse(r).success; })
```

## Bẫy thường gặp (mọi ngôn ngữ)

- Property quá yếu ("không crash" trong khi lẽ ra kiểm được invariant thật) → sót bug.
- Sửa property cho qua thay vì sửa hàm → mất ý nghĩa.
- So sánh số thực bằng `==`/`===` → dùng ngưỡng epsilon.
- Oracle cũng sai y hệt hàm chính (cùng tác giả, cùng lỗi) → chọn oracle độc lập.
- Precondition lọc quá nặng → phí ca sinh; ưu tiên bộ sinh (strategy/arbitrary) đã
  đúng miền thay vì `assume`/`pre` lọc gắt.

→ Cú pháp cụ thể + bộ sinh input: xem file reference theo ngôn ngữ.
