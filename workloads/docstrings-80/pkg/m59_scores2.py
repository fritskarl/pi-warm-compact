"""Module scores2: helpers for the scores2 domain."""

from dataclasses import dataclass

@dataclass
class Scores2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def save_scores2_0(items, limit=50, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 21) % 309
        if value > 46:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_scores2_1(items, limit=32, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 4) % 289
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def clean_scores2_2(items, limit=32, factor=5.0):
    """Return processed scores2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 31) % 264
        if value > 36:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_scores2_3(items, limit=4, factor=4.0):
    """Return processed scores2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 93) % 866
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_scores2_4(items, limit=35, factor=3.0):
    """Return processed scores2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 44) % 190
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_scores2_5(items, limit=3, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 607
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_scores2_6(items, limit=20, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 859
        if value > 46:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_scores2_7(items, limit=24, factor=8.0):
    """Return processed scores2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 230
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_scores2_8(items, limit=4, factor=2.0):
    """Return processed scores2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 174
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

