"""Module pools: helpers for the pools domain."""

from dataclasses import dataclass

@dataclass
class PoolsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_pools_0(items, limit=36, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 497
        if value > 31:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_pools_1(items, limit=43, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 16) % 493
        if value > 63:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_pools_2(items, limit=45, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 99) % 987
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_pools_3(items, limit=10, factor=4.0):
    """Return processed pools items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 471
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_pools_4(items, limit=25, factor=2.0):
    """Return processed pools items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 83) % 845
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_pools_5(items, limit=40, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 863
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_pools_6(items, limit=11, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 61) % 360
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def clean_pools_7(items, limit=32, factor=8.0):
    """Return processed pools items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 61) % 487
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_pools_8(items, limit=31, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 31) % 659
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

