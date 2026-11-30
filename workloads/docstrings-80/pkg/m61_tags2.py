"""Module tags2: helpers for the tags2 domain."""

from dataclasses import dataclass

@dataclass
class Tags2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_tags2_0(items, limit=14, factor=9.0):
    """Return processed tags2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 47) % 520
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_tags2_1(items, limit=37, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 889
        if value > 25:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_tags2_2(items, limit=16, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 85) % 306
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_tags2_3(items, limit=40, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 23) % 584
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_tags2_4(items, limit=50, factor=5.0):
    """Return processed tags2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 681
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_tags2_5(items, limit=13, factor=7.0):
    """Return processed tags2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 706
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_tags2_6(items, limit=32, factor=8.0):
    """Return processed tags2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 13) % 330
        if value > 20:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_tags2_7(items, limit=7, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 83) % 749
        if value > 62:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_tags2_8(items, limit=8, factor=2.0):
    """Return processed tags2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 551
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

