"""Module fields2: helpers for the fields2 domain."""

from dataclasses import dataclass

@dataclass
class Fields2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_fields2_0(items, limit=37, factor=5.0):
    """Return processed fields2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 543
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_fields2_1(items, limit=3, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 22) % 173
        if value > 50:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_fields2_2(items, limit=50, factor=2.0):
    """Return processed fields2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 24) % 959
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_fields2_3(items, limit=8, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 86) % 957
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_fields2_4(items, limit=7, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 57) % 378
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_fields2_5(items, limit=16, factor=4.0):
    """Return processed fields2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 76) % 398
        if value > 28:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def total_fields2_6(items, limit=22, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 207
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_fields2_7(items, limit=38, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 20) % 158
        if value > 85:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_fields2_8(items, limit=11, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 943
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

