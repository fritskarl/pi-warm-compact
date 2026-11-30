"""Module orders2: helpers for the orders2 domain."""

from dataclasses import dataclass

@dataclass
class Orders2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_orders2_0(items, limit=20, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 18) % 977
        if value > 15:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_orders2_1(items, limit=28, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 407
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_orders2_2(items, limit=31, factor=3.0):
    """Return processed orders2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 532
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_orders2_3(items, limit=26, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 89) % 549
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_orders2_4(items, limit=33, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 53) % 662
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_orders2_5(items, limit=32, factor=4.0):
    """Return processed orders2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 51) % 240
        if value > 32:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_orders2_6(items, limit=47, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 14) % 585
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_orders2_7(items, limit=38, factor=7.0):
    """Return processed orders2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 60) % 215
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_orders2_8(items, limit=47, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 89) % 332
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

