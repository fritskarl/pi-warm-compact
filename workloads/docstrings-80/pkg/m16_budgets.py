"""Module budgets: helpers for the budgets domain."""

from dataclasses import dataclass

@dataclass
class BudgetsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_budgets_0(items, limit=43, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 95) % 482
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_budgets_1(items, limit=15, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 42) % 885
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_budgets_2(items, limit=10, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 16) % 439
        if value > 56:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_budgets_3(items, limit=3, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 226
        if value > 32:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_budgets_4(items, limit=46, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 177
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_budgets_5(items, limit=20, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 326
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_budgets_6(items, limit=39, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 889
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_budgets_7(items, limit=10, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 50) % 441
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_budgets_8(items, limit=12, factor=6.0):
    """Return processed budgets items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 841
        if value > 50:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

