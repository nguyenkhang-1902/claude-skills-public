# Java — jqwik

Engine property-based chạy trên nền **JUnit 5 Platform**. Thêm dependency:

```xml
<!-- Maven -->
<dependency>
  <groupId>net.jqwik</groupId><artifactId>jqwik</artifactId>
  <version>1.9.x</version><scope>test</scope>
</dependency>
```
```groovy
// Gradle
testImplementation("net.jqwik:jqwik:1.9.x")
test { useJUnitPlatform { includeEngines("jqwik") } }
```

## Chạy property
```java
import net.jqwik.api.*;

class MoneyProps {
    @Property
    boolean roundtrip(@ForAll @IntRange(min = 0) int n) {
        return parseAmount(formatAmount(n)) == n;
    }
}
```
- `@Property` thay `@Test`; mỗi `@ForAll` là một input tự sinh. Trả `boolean` hoặc
  dùng `assert`. Fail → in **mẫu đã shrink** (sample) + seed để tái hiện.
- Số ca: `@Property(tries = 1000)`. Seed: `@Property(seed = "42")`.

## Bộ sinh input
- Mặc định theo kiểu: `@ForAll int`, `@ForAll String s`, `@ForAll List<Integer> xs`.
- Ràng buộc annotation: `@IntRange`, `@Size`, `@StringLength`, `@Positive`,
  `@NotBlank`, `@AlphaChars`, `@UniqueElements`.
- Bộ sinh tuỳ biến: `Arbitraries.integers().between(a,b)`, `.strings()`, `.of(...)`,
  `Combinators.combine(a, b).as(...)`; khai báo bằng `@Provide Arbitrary<T> name()` và
  dùng `@ForAll("name")`.

## Precondition (requires)
`Assume.that(cond)` trong thân property — bỏ ca không hợp lệ.

## Ví dụ theo pattern
```java
// invariant: sort giữ độ dài + là hoán vị
@Property
void sortInvariant(@ForAll List<Integer> xs) {
    var s = MySort.sort(xs);
    Assertions.assertEquals(xs.size(), s.size());
    for (int i = 1; i < s.size(); i++) Assertions.assertTrue(s.get(i-1) <= s.get(i));
    var a = new ArrayList<>(xs); Collections.sort(a);
    var b = new ArrayList<>(s);  Collections.sort(b);
    Assertions.assertEquals(a, b);
}
```

## Compile-time (proof nhẹ)
`sealed interface` + `switch` pattern đầy đủ (Java 17+) → trình biên dịch bắt lỗi khi
thiếu nhánh = "trạng thái sai không biểu diễn được".
