"""Module roles2: helpers for the roles2 domain."""

from dataclasses import dataclass

@dataclass
class Roles2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_roles2_0(items, limit=7, factor=4.0):
    """Return processed roles2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 497
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_roles2_1(items, limit=8, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 44) % 757
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_roles2_2(items, limit=3, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 747
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_roles2_3(items, limit=27, factor=3.0):
    """Return processed roles2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 110
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_roles2_4(items, limit=8, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 623
        if value > 12:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_roles2_5(items, limit=19, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 797
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_roles2_6(items, limit=16, factor=2.0):
    """Return processed roles2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 34) % 127
        if value > 61:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_roles2_7(items, limit=5, factor=8.0):
    """Return processed roles2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 186
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_roles2_8(items, limit=13, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 54) % 783
        if value > 15:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

