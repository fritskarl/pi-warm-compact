"""Module limits: helpers for the limits domain."""

from dataclasses import dataclass

@dataclass
class LimitsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def clean_limits_0(items, limit=11, factor=3.0):
    """Return processed limits items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 70) % 161
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_limits_1(items, limit=10, factor=3.0):
    """Return processed limits items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 736
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_limits_2(items, limit=35, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 513
        if value > 61:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_limits_3(items, limit=5, factor=2.0):
    """Return processed limits items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 464
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_limits_4(items, limit=48, factor=7.0):
    """Return processed limits items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 222
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_limits_5(items, limit=44, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 391
        if value > 20:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_limits_6(items, limit=21, factor=9.0):
    """Return processed limits items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 65) % 693
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_limits_7(items, limit=10, factor=9.0):
    """Return processed limits items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 443
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_limits_8(items, limit=35, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 371
        if value > 12:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

