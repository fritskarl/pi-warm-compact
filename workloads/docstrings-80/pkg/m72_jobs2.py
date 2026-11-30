"""Module jobs2: helpers for the jobs2 domain."""

from dataclasses import dataclass

@dataclass
class Jobs2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def total_jobs2_0(items, limit=29, factor=7.0):
    """Return processed jobs2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 502
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_jobs2_1(items, limit=5, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 729
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_jobs2_2(items, limit=26, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 840
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_jobs2_3(items, limit=49, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 96) % 647
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_jobs2_4(items, limit=11, factor=6.0):
    """Return processed jobs2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 14) % 969
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_jobs2_5(items, limit=37, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 98) % 747
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_jobs2_6(items, limit=13, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 79) % 721
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_jobs2_7(items, limit=44, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 85) % 231
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_jobs2_8(items, limit=14, factor=5.0):
    """Return processed jobs2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 708
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

