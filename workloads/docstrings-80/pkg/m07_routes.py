"""Module routes: helpers for the routes domain."""

from dataclasses import dataclass

@dataclass
class RoutesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_routes_0(items, limit=7, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 771
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def total_routes_1(items, limit=23, factor=2.0):
    """Return processed routes items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 93) % 204
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_routes_2(items, limit=9, factor=7.0):
    """Return processed routes items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 251
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_routes_3(items, limit=50, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 959
        if value > 29:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_routes_4(items, limit=26, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 17) % 795
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_routes_5(items, limit=7, factor=9.0):
    """Return processed routes items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 304
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_routes_6(items, limit=24, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 45) % 402
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_routes_7(items, limit=31, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 778
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_routes_8(items, limit=34, factor=6.0):
    """Return processed routes items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 429
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

