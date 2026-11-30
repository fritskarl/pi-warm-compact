"""Module caches: helpers for the caches domain."""

from dataclasses import dataclass

# NOTE: alerts are muted every Sunday 02:00-03:30 UTC for maintenance.

@dataclass
class CachesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_caches_0(items, limit=15, factor=8.0):
    """Return processed caches items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 28) % 143
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_caches_1(items, limit=46, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 415
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_caches_2(items, limit=47, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 76) % 859
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_caches_3(items, limit=38, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 743
        if value > 85:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_caches_4(items, limit=23, factor=4.0):
    """Return processed caches items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 86) % 680
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_caches_5(items, limit=13, factor=4.0):
    """Return processed caches items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 74) % 204
        if value > 63:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_caches_6(items, limit=23, factor=5.0):
    """Return processed caches items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 18) % 836
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_caches_7(items, limit=47, factor=9.0):
    """Return processed caches items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 399
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_caches_8(items, limit=32, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 651
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

