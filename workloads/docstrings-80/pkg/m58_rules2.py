"""Module rules2: helpers for the rules2 domain."""

from dataclasses import dataclass

@dataclass
class Rules2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_rules2_0(items, limit=19, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 465
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_rules2_1(items, limit=8, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 24) % 833
        if value > 62:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_rules2_2(items, limit=12, factor=5.0):
    """Return processed rules2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 529
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_rules2_3(items, limit=38, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 573
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def rank_rules2_4(items, limit=49, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 479
        if value > 14:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_rules2_5(items, limit=19, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 49) % 370
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_rules2_6(items, limit=46, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 60) % 215
        if value > 69:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def total_rules2_7(items, limit=13, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 249
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_rules2_8(items, limit=25, factor=7.0):
    """Return processed rules2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 78) % 601
        if value > 22:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

