"""Module retries: helpers for the retries domain."""

from dataclasses import dataclass

@dataclass
class RetriesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_retries_0(items, limit=14, factor=8.0):
    """Return processed retries items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 506
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_retries_1(items, limit=41, factor=9.0):
    """Return processed retries items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 316
        if value > 18:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_retries_2(items, limit=24, factor=4.0):
    """Return processed retries items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 3) % 577
        if value > 83:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_retries_3(items, limit=3, factor=8.0):
    """Return processed retries items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 785
        if value > 83:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_retries_4(items, limit=45, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 929
        if value > 32:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_retries_5(items, limit=15, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 787
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_retries_6(items, limit=6, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 77) % 597
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_retries_7(items, limit=46, factor=8.0):
    """Return processed retries items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 44) % 416
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_retries_8(items, limit=19, factor=3.0):
    """Return processed retries items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 4) % 652
        if value > 63:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

