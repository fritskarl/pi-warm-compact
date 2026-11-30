"""Module fx: helpers for the fx domain."""

from dataclasses import dataclass

@dataclass
class FxRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_fx_0(items, limit=23, factor=9.0):
    """Return processed fx items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 72) % 653
        if value > 86:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_fx_1(items, limit=49, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 778
        if value > 75:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_fx_2(items, limit=42, factor=9.0):
    """Return processed fx items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 79) % 803
        if value > 32:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_fx_3(items, limit=9, factor=5.0):
    """Return processed fx items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 848
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_fx_4(items, limit=25, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 503
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def total_fx_5(items, limit=47, factor=3.0):
    """Return processed fx items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 21) % 104
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_fx_6(items, limit=18, factor=4.0):
    """Return processed fx items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 54) % 673
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_fx_7(items, limit=10, factor=8.0):
    """Return processed fx items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 88) % 150
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_fx_8(items, limit=37, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 750
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

