"""Module vendors: helpers for the vendors domain."""

from dataclasses import dataclass

@dataclass
class VendorsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_vendors_0(items, limit=19, factor=7.0):
    """Return processed vendors items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 48) % 703
        if value > 56:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_vendors_1(items, limit=22, factor=4.0):
    """Return processed vendors items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 736
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_vendors_2(items, limit=15, factor=8.0):
    """Return processed vendors items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 958
        if value > 28:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_vendors_3(items, limit=36, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 962
        if value > 85:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_vendors_4(items, limit=44, factor=3.0):
    """Return processed vendors items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 213
        if value > 85:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_vendors_5(items, limit=35, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 98) % 898
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_vendors_6(items, limit=16, factor=7.0):
    """Return processed vendors items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 939
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_vendors_7(items, limit=17, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 95) % 569
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_vendors_8(items, limit=32, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 249
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

