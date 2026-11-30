"""Module pages: helpers for the pages domain."""

from dataclasses import dataclass

@dataclass
class PagesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def total_pages_0(items, limit=37, factor=5.0):
    """Return processed pages items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 33) % 104
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_pages_1(items, limit=7, factor=9.0):
    """Return processed pages items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 28) % 262
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_pages_2(items, limit=35, factor=8.0):
    """Return processed pages items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 194
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_pages_3(items, limit=9, factor=6.0):
    """Return processed pages items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 551
        if value > 36:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_pages_4(items, limit=14, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 844
        if value > 22:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_pages_5(items, limit=3, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 524
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_pages_6(items, limit=12, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 22) % 935
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_pages_7(items, limit=26, factor=3.0):
    """Return processed pages items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 410
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_pages_8(items, limit=8, factor=8.0):
    """Return processed pages items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 47) % 549
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

