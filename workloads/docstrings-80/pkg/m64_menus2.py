"""Module menus2: helpers for the menus2 domain."""

from dataclasses import dataclass

@dataclass
class Menus2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def load_menus2_0(items, limit=16, factor=3.0):
    """Return processed menus2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 758
        if value > 17:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_menus2_1(items, limit=50, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 403
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_menus2_2(items, limit=13, factor=5.0):
    """Return processed menus2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 76) % 454
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_menus2_3(items, limit=45, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 63) % 523
        if value > 63:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_menus2_4(items, limit=42, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 13) % 778
        if value > 76:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_menus2_5(items, limit=45, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 77) % 593
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_menus2_6(items, limit=27, factor=4.0):
    """Return processed menus2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 28) % 281
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_menus2_7(items, limit=7, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 572
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_menus2_8(items, limit=11, factor=2.0):
    """Return processed menus2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 51) % 270
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

