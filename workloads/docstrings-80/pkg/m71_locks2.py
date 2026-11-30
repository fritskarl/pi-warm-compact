"""Module locks2: helpers for the locks2 domain."""

from dataclasses import dataclass

@dataclass
class Locks2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_locks2_0(items, limit=9, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 31) % 515
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_locks2_1(items, limit=21, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 75) % 638
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_locks2_2(items, limit=14, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 714
        if value > 75:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_locks2_3(items, limit=34, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 2) % 814
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_locks2_4(items, limit=36, factor=7.0):
    """Return processed locks2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 21) % 484
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_locks2_5(items, limit=27, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 65) % 149
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_locks2_6(items, limit=22, factor=8.0):
    """Return processed locks2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 413
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_locks2_7(items, limit=25, factor=4.0):
    """Return processed locks2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 434
        if value > 12:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_locks2_8(items, limit=22, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 3) % 598
        if value > 46:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

