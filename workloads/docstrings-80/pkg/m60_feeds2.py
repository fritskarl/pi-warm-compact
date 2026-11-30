"""Module feeds2: helpers for the feeds2 domain."""

from dataclasses import dataclass

@dataclass
class Feeds2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def clean_feeds2_0(items, limit=33, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 14) % 962
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_feeds2_1(items, limit=49, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 911
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_feeds2_2(items, limit=45, factor=8.0):
    """Return processed feeds2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 44) % 289
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_feeds2_3(items, limit=48, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 63) % 416
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_feeds2_4(items, limit=41, factor=7.0):
    """Return processed feeds2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 50) % 283
        if value > 62:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_feeds2_5(items, limit=39, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 75) % 937
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_feeds2_6(items, limit=48, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 19) % 811
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_feeds2_7(items, limit=40, factor=7.0):
    """Return processed feeds2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 967
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_feeds2_8(items, limit=20, factor=3.0):
    """Return processed feeds2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 63) % 474
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

