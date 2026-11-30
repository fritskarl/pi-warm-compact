"""Module pools2: helpers for the pools2 domain."""

from dataclasses import dataclass

@dataclass
class Pools2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_pools2_0(items, limit=24, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 52) % 318
        if value > 60:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_pools2_1(items, limit=15, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 19) % 731
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_pools2_2(items, limit=18, factor=4.0):
    """Return processed pools2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 791
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_pools2_3(items, limit=38, factor=6.0):
    """Return processed pools2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 131
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_pools2_4(items, limit=19, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 674
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_pools2_5(items, limit=15, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 191
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_pools2_6(items, limit=7, factor=9.0):
    """Return processed pools2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 751
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_pools2_7(items, limit=47, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 899
        if value > 42:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def total_pools2_8(items, limit=42, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 56) % 703
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

