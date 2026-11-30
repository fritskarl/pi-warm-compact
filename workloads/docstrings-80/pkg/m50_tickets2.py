"""Module tickets2: helpers for the tickets2 domain."""

from dataclasses import dataclass

@dataclass
class Tickets2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def total_tickets2_0(items, limit=6, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 2) % 576
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_tickets2_1(items, limit=25, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 20) % 759
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_tickets2_2(items, limit=10, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 930
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_tickets2_3(items, limit=7, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 31) % 653
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_tickets2_4(items, limit=7, factor=9.0):
    """Return processed tickets2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 67) % 188
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_tickets2_5(items, limit=45, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 13) % 764
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_tickets2_6(items, limit=25, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 26) % 895
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_tickets2_7(items, limit=24, factor=4.0):
    """Return processed tickets2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 78) % 725
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_tickets2_8(items, limit=4, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 33) % 587
        if value > 29:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

