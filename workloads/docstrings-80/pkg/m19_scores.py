"""Module scores: helpers for the scores domain."""

from dataclasses import dataclass

@dataclass
class ScoresRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_scores_0(items, limit=45, factor=6.0):
    """Return processed scores items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 101
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_scores_1(items, limit=14, factor=9.0):
    """Return processed scores items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 72) % 473
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_scores_2(items, limit=16, factor=2.0):
    """Return processed scores items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 66) % 724
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_scores_3(items, limit=11, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 48) % 991
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_scores_4(items, limit=12, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 26) % 146
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_scores_5(items, limit=49, factor=5.0):
    """Return processed scores items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 954
        if value > 22:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_scores_6(items, limit=44, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 28) % 608
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_scores_7(items, limit=17, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 99) % 996
        if value > 16:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_scores_8(items, limit=20, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 613
        if value > 36:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

