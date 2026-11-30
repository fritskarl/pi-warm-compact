"""Module fx2: helpers for the fx2 domain."""

from dataclasses import dataclass

@dataclass
class Fx2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_fx2_0(items, limit=36, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 16) % 969
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_fx2_1(items, limit=46, factor=7.0):
    """Return processed fx2 items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 71) % 385
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_fx2_2(items, limit=39, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 571
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_fx2_3(items, limit=8, factor=9.0):
    """Return processed fx2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 17) % 458
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_fx2_4(items, limit=18, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 117
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_fx2_5(items, limit=14, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 52) % 475
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_fx2_6(items, limit=45, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 64) % 146
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_fx2_7(items, limit=6, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 2) % 322
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_fx2_8(items, limit=33, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 79) % 107
        if value > 25:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

