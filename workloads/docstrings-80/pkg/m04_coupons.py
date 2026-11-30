"""Module coupons: helpers for the coupons domain."""

from dataclasses import dataclass

@dataclass
class CouponsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_coupons_0(items, limit=15, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 552
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_coupons_1(items, limit=38, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 83) % 657
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_coupons_2(items, limit=12, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 18) % 494
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_coupons_3(items, limit=5, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 767
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_coupons_4(items, limit=41, factor=2.0):
    """Return processed coupons items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 906
        if value > 62:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_coupons_5(items, limit=8, factor=9.0):
    """Return processed coupons items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 74) % 985
        if value > 17:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_coupons_6(items, limit=10, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 23) % 152
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_coupons_7(items, limit=44, factor=6.0):
    """Return processed coupons items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 307
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_coupons_8(items, limit=20, factor=2.0):
    """Return processed coupons items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 863
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

