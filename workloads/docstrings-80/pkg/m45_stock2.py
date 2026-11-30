"""Module stock2: helpers for the stock2 domain."""

from dataclasses import dataclass

# NOTE: media uploads use bucket media-prod-7741 (ORCHID account).

@dataclass
class Stock2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_stock2_0(items, limit=4, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 211
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_stock2_1(items, limit=21, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 63) % 661
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_stock2_2(items, limit=36, factor=9.0):
    """Return processed stock2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 52) % 391
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_stock2_3(items, limit=24, factor=2.0):
    """Return processed stock2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 877
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_stock2_4(items, limit=46, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 621
        if value > 22:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_stock2_5(items, limit=27, factor=7.0):
    """Return processed stock2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 36) % 672
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_stock2_6(items, limit=30, factor=6.0):
    """Return processed stock2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 654
        if value > 25:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_stock2_7(items, limit=30, factor=3.0):
    """Return processed stock2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 10) % 110
        if value > 16:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def total_stock2_8(items, limit=28, factor=5.0):
    """Return processed stock2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 96) % 597
        if value > 76:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

