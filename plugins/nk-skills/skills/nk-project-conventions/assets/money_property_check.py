"""Property-checker: dò MỌI trạng thái tới được của một máy trạng thái tiền và kiểm bất biến.

Khác unit-test (vài ca tay) và pytest thường: đây là explicit-state model checking —
BFS toàn bộ trạng thái reachable từ init, với mọi tham số trong biên đã khai, rồi kiểm
invariant ở từng trạng thái. Pass = CHỨNG MINH cho model + biên này (không chỉ "may không lỗi").

Áp cho mọi luồng tiền/trạng thái khó-hoàn-tác (tạm ứng lương, chấm công → công nợ,
đơn hàng, ví điểm). Thay khối "HÀM THẬT" bằng import hàm thuần của project.

File tự chạy kèm red-test: model ĐÚNG → mọi invariant giữ (exhaustive); model CÓ BUG → tìm ra
phản-ví-dụ (đường đi tới trạng thái sai).
    python money_property_check.py
"""
import sys
from collections import deque

if hasattr(sys.stdout, "reconfigure"):      # console Windows cp1252 → ép UTF-8
    sys.stdout.reconfigure(encoding="utf-8")

# ---- HÀM THẬT (thay bằng import hàm thuần của project) ----
# Giao kèo: pre TỪ CHỐI phải raise ValueError → checker coi là bỏ qua state đó.
# Lỗi loại khác (KeyError/AssertionError...) KHÔNG bị nuốt → nổi lên như bug thật.
# Máy trạng thái 1 đơn: total=3, trả dần (pay), giao (ship), huỷ (cancel), hoàn (refund).
def pay(s, amount):
    if s["status"] != "open":
        raise ValueError("đơn không mở")
    if not (isinstance(amount, int) and amount >= 1):
        raise ValueError("số tiền phải là số nguyên dương")
    if s["paid"] + amount > s["total"]:
        raise ValueError("trả quá số còn nợ")          # chặn overpay
    paid = s["paid"] + amount
    return {**s, "paid": paid, "status": "paid" if paid == s["total"] else "open"}


def ship(s):
    if s["status"] != "paid":
        raise ValueError("chỉ đơn đã trả đủ mới giao")
    return {**s, "status": "shipped"}


def cancel(s):
    if s["status"] not in ("open", "paid"):
        raise ValueError("đơn này không huỷ được nữa")
    return {**s, "status": "cancelled"}


def refund(s):
    if s["status"] != "cancelled":
        raise ValueError("chỉ đơn đã huỷ mới hoàn")
    return {**s, "refunded": s["paid"]}


# ---- MODEL: trạng thái đầu, các hành động, bất biến ----
def build_model(pay_fn):
    return {
        "init": lambda: {"total": 3, "status": "open", "paid": 0, "refunded": 0},
        "actions": [
            ("pay", lambda s: [1, 2, 3, 4], pay_fn),   # gồm cả 4 = ca PHẢI bị từ chối
            ("ship", lambda s: [None], lambda s, _: ship(s)),
            ("cancel", lambda s: [None], lambda s, _: cancel(s)),
            ("refund", lambda s: [None], lambda s, _: refund(s)),
        ],
        # Bất biến: tiền không âm, không hoàn quá đã trả, không trả quá tổng, trạng thái hợp lệ.
        "invariants": [
            ("paid >= 0", lambda s: s["paid"] >= 0),
            ("paid <= total (không overpay)", lambda s: s["paid"] <= s["total"]),
            ("refunded <= paid", lambda s: s["refunded"] <= s["paid"]),
            ("status hợp lệ", lambda s: s["status"] in
             ("open", "paid", "shipped", "cancelled")),
        ],
    }


def check(model, max_states=100000):
    """BFS mọi trạng thái reachable; trả (ok, số_trạng_thái, phản_ví_dụ_nếu_lỗi)."""
    key = lambda s: tuple(sorted(s.items()))
    start = model["init"]()
    seen = {key(start): None}          # state -> (prev_key, action_label)
    queue = deque([start])

    def trace(k):
        path = []
        while seen[k] is not None:
            prev, label = seen[k]
            path.append(label)
            k = prev
        return list(reversed(path))

    while queue:
        s = queue.popleft()
        for name, inv in model["invariants"]:
            if not inv(s):
                return False, len(seen), {"invariant": name, "state": s,
                                          "path": trace(key(s))}
        for name, params, apply in model["actions"]:
            for p in params(s):
                try:
                    nxt = apply(s, p)
                except ValueError:
                    continue            # pre từ chối → hợp lệ, bỏ qua
                k = key(nxt)
                if k not in seen:
                    label = f"{name}({p})" if p is not None else name
                    seen[k] = (key(s), label)
                    queue.append(nxt)
                    if len(seen) > max_states:
                        return None, len(seen), None   # bounded, chưa xong
    return True, len(seen), None


def demo():
    # 1) Model ĐÚNG → exhaustive, mọi invariant giữ.
    ok, n, cex = check(build_model(pay))
    assert ok is True, f"model đúng lẽ ra phải PASS, lại ra {cex}"
    print(f"pass  model đúng: {n} trạng thái, mọi invariant giữ (exhaustive)")

    # 2) RED: cài bug overpay (bỏ chặn paid+amount>total) → checker PHẢI tìm ra.
    def pay_buggy(s, amount):
        if s["status"] != "open":
            raise ValueError("đơn không mở")
        if not (isinstance(amount, int) and amount >= 1):
            raise ValueError("số tiền phải là số nguyên dương")
        paid = s["paid"] + amount                       # <-- quên chặn overpay
        return {**s, "paid": paid,
                "status": "paid" if paid >= s["total"] else "open"}

    ok, n, cex = check(build_model(pay_buggy))
    assert ok is False, "bug overpay lẽ ra phải bị BẮT"
    print(f"red   model có bug overpay → BẮT ĐƯỢC: vi phạm '{cex['invariant']}'")
    print(f"      đường đi phản-ví-dụ: {' → '.join(cex['path'])}  ⇒ {cex['state']}")


if __name__ == "__main__":
    demo()
