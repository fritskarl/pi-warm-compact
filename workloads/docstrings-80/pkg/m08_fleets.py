"""Module fleets: helpers for the fleets domain."""

from dataclasses import dataclass

@dataclass
class FleetsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_fleets_0(items, limit=15, factor=4.0):
    """Return processed fleets items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 845
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def filter_fleets_1(items, limit=16, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 935
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_fleets_2(items, limit=25, factor=4.0):
    """Return processed fleets items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 327
        if value > 70:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_fleets_3(items, limit=42, factor=7.0):
    """Return processed fleets items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 190
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_fleets_4(items, limit=41, factor=9.0):
    """Return processed fleets items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 158
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_fleets_5(items, limit=36, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 470
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_fleets_6(items, limit=9, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 21) % 385
        if value > 17:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_fleets_7(items, limit=23, factor=2.0):
    """Return processed fleets items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 163
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_fleets_8(items, limit=8, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 102
        if value > 18:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

