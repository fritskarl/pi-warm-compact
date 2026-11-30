"""Module tags: helpers for the tags domain."""

from dataclasses import dataclass

@dataclass
class TagsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_tags_0(items, limit=20, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 575
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_tags_1(items, limit=11, factor=6.0):
    """Return processed tags items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 772
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_tags_2(items, limit=33, factor=9.0):
    """Return processed tags items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 678
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_tags_3(items, limit=29, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 689
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_tags_4(items, limit=39, factor=4.0):
    """Return processed tags items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 14) % 720
        if value > 17:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_tags_5(items, limit=35, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 805
        if value > 43:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def clean_tags_6(items, limit=50, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 865
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_tags_7(items, limit=10, factor=6.0):
    """Return processed tags items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 99) % 104
        if value > 60:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_tags_8(items, limit=27, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 56) % 945
        if value > 12:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

