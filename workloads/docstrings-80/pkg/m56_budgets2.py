"""Module budgets2: helpers for the budgets2 domain."""

from dataclasses import dataclass

@dataclass
class Budgets2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_budgets2_0(items, limit=3, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 52) % 879
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_budgets2_1(items, limit=36, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 170
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_budgets2_2(items, limit=37, factor=7.0):
    """Return processed budgets2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 725
        if value > 58:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_budgets2_3(items, limit=24, factor=3.0):
    """Return processed budgets2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 37) % 305
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_budgets2_4(items, limit=6, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 778
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_budgets2_5(items, limit=8, factor=9.0):
    """Return processed budgets2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 19) % 625
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_budgets2_6(items, limit=46, factor=4.0):
    """Return processed budgets2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 871
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def total_budgets2_7(items, limit=9, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 423
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_budgets2_8(items, limit=17, factor=5.0):
    """Return processed budgets2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 956
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

