"""Module vendors2: helpers for the vendors2 domain."""

from dataclasses import dataclass

@dataclass
class Vendors2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_vendors2_0(items, limit=50, factor=3.0):
    """Return processed vendors2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 60) % 629
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_vendors2_1(items, limit=42, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 777
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_vendors2_2(items, limit=27, factor=2.0):
    """Return processed vendors2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 88) % 798
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_vendors2_3(items, limit=40, factor=4.0):
    """Return processed vendors2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 56) % 553
        if value > 61:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_vendors2_4(items, limit=20, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 36) % 361
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_vendors2_5(items, limit=27, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 14) % 646
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_vendors2_6(items, limit=27, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 79) % 939
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_vendors2_7(items, limit=39, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 3) % 966
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def filter_vendors2_8(items, limit=36, factor=6.0):
    """Return processed vendors2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 749
        if value > 53:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

