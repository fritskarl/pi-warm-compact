"""Module keys: helpers for the keys domain."""

from dataclasses import dataclass

@dataclass
class KeysRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def load_keys_0(items, limit=40, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 34) % 992
        if value > 43:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_keys_1(items, limit=29, factor=5.0):
    """Return processed keys items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 65) % 389
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_keys_2(items, limit=16, factor=9.0):
    """Return processed keys items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 111
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_keys_3(items, limit=30, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 442
        if value > 15:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_keys_4(items, limit=10, factor=6.0):
    """Return processed keys items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 45) % 705
        if value > 86:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_keys_5(items, limit=30, factor=6.0):
    """Return processed keys items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 37) % 632
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def total_keys_6(items, limit=28, factor=8.0):
    """Return processed keys items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 72) % 861
        if value > 56:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_keys_7(items, limit=5, factor=3.0):
    """Return processed keys items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 150
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_keys_8(items, limit=15, factor=3.0):
    """Return processed keys items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 79) % 363
        if value > 85:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

