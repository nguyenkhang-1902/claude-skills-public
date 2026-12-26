# TypeScript / JS — fast-check

Cài: `npm i -D fast-check` (hoặc `pnpm add -D fast-check`). Chạy chung vitest/jest.

## Chạy property
```ts
import fc from 'fast-check';
fc.assert(fc.property(arb1, arb2, (a, b) => <boolean>), { numRuns: 1000, seed, path });
```
- Trả `false` hoặc `throw` = fail. `void`/không-throw = pass (assert bên trong cũng được).
- Fail → in `counterexample` đã shrink + `seed`/`path` để tái hiện y hệt.

## Arbitraries (bộ sinh input)
- `fc.integer({min,max})`, `fc.nat()`, `fc.float({noNaN:true})`, `fc.bigInt()`
- `fc.string()`, `fc.string({minLength})`, `fc.hexaString()`, `fc.uuid()`
- `fc.boolean()`, `fc.constantFrom('a','b','c')`
- `fc.array(arb,{minLength,maxLength})`, `fc.uniqueArray(arb)`, `fc.tuple(a,b)`
- `fc.record({ name: fc.string(), age: fc.nat() })`, `fc.dictionary(k,v)`
- `fc.option(arb)`, `fc.oneof(a,b)`, `arb.map(f)`, `arb.filter(pred)`
- `fc.date()`, `fc.subarray(xs)`

## Precondition (requires)
`fc.pre(cond)` — bỏ ca không hợp lệ. Ưu tiên arbitrary đã đúng miền hơn là lọc gắt.

## Ví dụ theo pattern
```ts
import { test } from 'vitest';
// round-trip
test('rt', () => fc.assert(fc.property(fc.integer({min:0}), n => parseAmount(formatAmount(n)) === n)));
// precondition + postcondition
test('div', () => fc.assert(fc.property(fc.integer(), fc.integer(), (a,b) => {
  fc.pre(b !== 0); return Number.isInteger(divFloor(a,b));
})));
```

## Compile-time (proof nhẹ)
Branded types + union đóng + `switch` có `default: assertNever(x)` → trạng thái sai
không biên dịch được.
