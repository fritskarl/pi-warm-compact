"""Module alerts2: helpers for the alerts2 domain."""

from dataclasses import dataclass

@dataclass
class Alerts2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_alerts2_0(items, limit=7, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 747
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_alerts2_1(items, limit=39, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 834
        if value > 25:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_alerts2_2(items, limit=19, factor=8.0):
    """Return processed alerts2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 888
        if value > 58:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_alerts2_3(items, limit=16, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 931
        if value > 58:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_alerts2_4(items, limit=3, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 96) % 360
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_alerts2_5(items, limit=18, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 564
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_alerts2_6(items, limit=49, factor=6.0):
    """Return processed alerts2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 96) % 405
        if value > 50:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_alerts2_7(items, limit=19, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 72) % 128
        if value > 83:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_alerts2_8(items, limit=24, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 96) % 755
        if value > 18:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

