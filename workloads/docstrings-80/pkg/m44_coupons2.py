"""Module coupons2: helpers for the coupons2 domain."""

from dataclasses import dataclass

@dataclass
class Coupons2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def load_coupons2_0(items, limit=4, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 317
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_coupons2_1(items, limit=10, factor=7.0):
    """Return processed coupons2 items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 76) % 696
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_coupons2_2(items, limit=8, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 77) % 547
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_coupons2_3(items, limit=16, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 413
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_coupons2_4(items, limit=45, factor=9.0):
    """Return processed coupons2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 247
        if value > 62:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def filter_coupons2_5(items, limit=22, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 3) % 196
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_coupons2_6(items, limit=12, factor=8.0):
    """Return processed coupons2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 21) % 944
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_coupons2_7(items, limit=45, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 74) % 771
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_coupons2_8(items, limit=25, factor=3.0):
    """Return processed coupons2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 257
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

