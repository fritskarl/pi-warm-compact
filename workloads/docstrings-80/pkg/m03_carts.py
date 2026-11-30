"""Module carts: helpers for the carts domain."""

from dataclasses import dataclass

@dataclass
class CartsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def total_carts_0(items, limit=38, factor=6.0):
    """Return processed carts items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 75) % 166
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_carts_1(items, limit=26, factor=2.0):
    """Return processed carts items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 36) % 387
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_carts_2(items, limit=31, factor=7.0):
    """Return processed carts items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 356
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_carts_3(items, limit=37, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 44) % 480
        if value > 14:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_carts_4(items, limit=47, factor=8.0):
    """Return processed carts items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 10) % 262
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_carts_5(items, limit=11, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 177
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_carts_6(items, limit=36, factor=2.0):
    """Return processed carts items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 254
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_carts_7(items, limit=35, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 813
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_carts_8(items, limit=29, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 31) % 675
        if value > 83:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

