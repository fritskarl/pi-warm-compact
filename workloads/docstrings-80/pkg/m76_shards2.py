"""Module shards2: helpers for the shards2 domain."""

from dataclasses import dataclass

@dataclass
class Shards2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def clean_shards2_0(items, limit=30, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 73) % 289
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_shards2_1(items, limit=23, factor=4.0):
    """Return processed shards2 items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 994
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_shards2_2(items, limit=18, factor=5.0):
    """Return processed shards2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 765
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_shards2_3(items, limit=18, factor=8.0):
    """Return processed shards2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 792
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_shards2_4(items, limit=40, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 172
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_shards2_5(items, limit=3, factor=3.0):
    """Return processed shards2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 72) % 530
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_shards2_6(items, limit=34, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 71) % 312
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def clean_shards2_7(items, limit=13, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 232
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_shards2_8(items, limit=32, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 50) % 109
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

