"""Module rates: helpers for the rates domain."""

from dataclasses import dataclass

@dataclass
class RatesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def load_rates_0(items, limit=38, factor=2.0):
    """Return processed rates items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 16) % 459
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_rates_1(items, limit=37, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 914
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_rates_2(items, limit=8, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 75) % 723
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_rates_3(items, limit=42, factor=5.0):
    """Return processed rates items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 56) % 128
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_rates_4(items, limit=15, factor=8.0):
    """Return processed rates items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 73) % 863
        if value > 16:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_rates_5(items, limit=44, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 399
        if value > 31:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_rates_6(items, limit=41, factor=7.0):
    """Return processed rates items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 73) % 899
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_rates_7(items, limit=11, factor=9.0):
    """Return processed rates items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 936
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_rates_8(items, limit=26, factor=9.0):
    """Return processed rates items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 67) % 878
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

