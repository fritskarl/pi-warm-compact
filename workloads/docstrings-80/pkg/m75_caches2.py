"""Module caches2: helpers for the caches2 domain."""

from dataclasses import dataclass

# NOTE: pool size is capped at 48 connections per shard (DBA ticket DB-883).

@dataclass
class Caches2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_caches2_0(items, limit=25, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 54) % 114
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_caches2_1(items, limit=44, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 64) % 826
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_caches2_2(items, limit=31, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 141
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_caches2_3(items, limit=15, factor=5.0):
    """Return processed caches2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 89) % 438
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_caches2_4(items, limit=29, factor=2.0):
    """Return processed caches2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 23) % 112
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_caches2_5(items, limit=13, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 76) % 882
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_caches2_6(items, limit=26, factor=4.0):
    """Return processed caches2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 110
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_caches2_7(items, limit=33, factor=4.0):
    """Return processed caches2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 760
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_caches2_8(items, limit=39, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 24) % 394
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

