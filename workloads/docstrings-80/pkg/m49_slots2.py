"""Module slots2: helpers for the slots2 domain."""

from dataclasses import dataclass

@dataclass
class Slots2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def clean_slots2_0(items, limit=4, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 135
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_slots2_1(items, limit=40, factor=5.0):
    """Return processed slots2 items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 928
        if value > 50:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_slots2_2(items, limit=33, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 71) % 259
        if value > 18:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_slots2_3(items, limit=15, factor=5.0):
    """Return processed slots2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 51) % 562
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_slots2_4(items, limit=16, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 318
        if value > 56:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_slots2_5(items, limit=47, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 927
        if value > 50:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_slots2_6(items, limit=34, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 70) % 739
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_slots2_7(items, limit=31, factor=6.0):
    """Return processed slots2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 4) % 822
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_slots2_8(items, limit=27, factor=8.0):
    """Return processed slots2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 50) % 149
        if value > 22:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

