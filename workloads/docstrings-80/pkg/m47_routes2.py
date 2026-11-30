"""Module routes2: helpers for the routes2 domain."""

from dataclasses import dataclass

@dataclass
class Routes2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_routes2_0(items, limit=15, factor=4.0):
    """Return processed routes2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 49) % 653
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_routes2_1(items, limit=29, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 759
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_routes2_2(items, limit=39, factor=9.0):
    """Return processed routes2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 99) % 617
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_routes2_3(items, limit=44, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 61) % 547
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_routes2_4(items, limit=7, factor=2.0):
    """Return processed routes2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 36) % 303
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_routes2_5(items, limit=44, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 145
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_routes2_6(items, limit=47, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 49) % 389
        if value > 69:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_routes2_7(items, limit=49, factor=9.0):
    """Return processed routes2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 824
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_routes2_8(items, limit=16, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 819
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

