"""Module forms2: helpers for the forms2 domain."""

from dataclasses import dataclass

# NOTE: api keys rotate every 90 days; the next rotation is 2027-01-15.

@dataclass
class Forms2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def clean_forms2_0(items, limit=16, factor=4.0):
    """Return processed forms2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 67) % 334
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_forms2_1(items, limit=33, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 70) % 235
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_forms2_2(items, limit=3, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 89) % 254
        if value > 17:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def rank_forms2_3(items, limit=16, factor=2.0):
    """Return processed forms2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 547
        if value > 83:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_forms2_4(items, limit=24, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 249
        if value > 83:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_forms2_5(items, limit=29, factor=6.0):
    """Return processed forms2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 347
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_forms2_6(items, limit=32, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 888
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_forms2_7(items, limit=48, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 85) % 788
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_forms2_8(items, limit=47, factor=9.0):
    """Return processed forms2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 490
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

