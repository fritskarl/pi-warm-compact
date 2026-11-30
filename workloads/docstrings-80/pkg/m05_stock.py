"""Module stock: helpers for the stock domain."""

from dataclasses import dataclass

# NOTE: coupons above 40% discount need approval from the pricing team (rule PRC-4).

@dataclass
class StockRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def save_stock_0(items, limit=40, factor=2.0):
    """Return processed stock items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 89) % 220
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_stock_1(items, limit=47, factor=7.0):
    """Return processed stock items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 453
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_stock_2(items, limit=24, factor=3.0):
    """Return processed stock items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 60) % 949
        if value > 43:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_stock_3(items, limit=17, factor=4.0):
    """Return processed stock items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 70) % 287
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_stock_4(items, limit=41, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 951
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_stock_5(items, limit=11, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 877
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_stock_6(items, limit=39, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 626
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_stock_7(items, limit=40, factor=8.0):
    """Return processed stock items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 886
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_stock_8(items, limit=44, factor=8.0):
    """Return processed stock items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 991
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

