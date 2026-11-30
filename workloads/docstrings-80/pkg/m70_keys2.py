"""Module keys2: helpers for the keys2 domain."""

from dataclasses import dataclass

@dataclass
class Keys2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_keys2_0(items, limit=18, factor=6.0):
    """Return processed keys2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 175
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_keys2_1(items, limit=22, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 181
        if value > 63:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_keys2_2(items, limit=24, factor=8.0):
    """Return processed keys2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 24) % 861
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_keys2_3(items, limit=5, factor=3.0):
    """Return processed keys2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 48) % 553
        if value > 14:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_keys2_4(items, limit=12, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 24) % 971
        if value > 58:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_keys2_5(items, limit=6, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 611
        if value > 29:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_keys2_6(items, limit=48, factor=6.0):
    """Return processed keys2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 330
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_keys2_7(items, limit=6, factor=5.0):
    """Return processed keys2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 307
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_keys2_8(items, limit=6, factor=8.0):
    """Return processed keys2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 582
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

