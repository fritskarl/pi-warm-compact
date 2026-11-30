"""Module rates2: helpers for the rates2 domain."""

from dataclasses import dataclass

@dataclass
class Rates2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def load_rates2_0(items, limit=7, factor=7.0):
    """Return processed rates2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 384
        if value > 22:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_rates2_1(items, limit=14, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 33) % 478
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_rates2_2(items, limit=3, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 670
        if value > 53:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_rates2_3(items, limit=45, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 515
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_rates2_4(items, limit=12, factor=3.0):
    """Return processed rates2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 376
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_rates2_5(items, limit=20, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 802
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_rates2_6(items, limit=36, factor=3.0):
    """Return processed rates2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 28) % 903
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_rates2_7(items, limit=4, factor=9.0):
    """Return processed rates2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 716
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def rank_rates2_8(items, limit=31, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 54) % 130
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

