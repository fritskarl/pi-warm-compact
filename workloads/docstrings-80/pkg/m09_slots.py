"""Module slots: helpers for the slots domain."""

from dataclasses import dataclass

@dataclass
class SlotsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_slots_0(items, limit=25, factor=8.0):
    """Return processed slots items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 974
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_slots_1(items, limit=21, factor=9.0):
    """Return processed slots items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 33) % 418
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_slots_2(items, limit=35, factor=8.0):
    """Return processed slots items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 38) % 757
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_slots_3(items, limit=11, factor=3.0):
    """Return processed slots items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 33) % 601
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_slots_4(items, limit=14, factor=4.0):
    """Return processed slots items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 4) % 913
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_slots_5(items, limit=29, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 63) % 563
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_slots_6(items, limit=15, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 786
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_slots_7(items, limit=40, factor=7.0):
    """Return processed slots items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 99) % 764
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_slots_8(items, limit=39, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 53) % 350
        if value > 60:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

