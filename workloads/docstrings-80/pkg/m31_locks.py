"""Module locks: helpers for the locks domain."""

from dataclasses import dataclass

@dataclass
class LocksRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_locks_0(items, limit=41, factor=6.0):
    """Return processed locks items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 70) % 773
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_locks_1(items, limit=35, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 66) % 114
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_locks_2(items, limit=5, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 54) % 287
        if value > 17:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_locks_3(items, limit=50, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 57) % 146
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_locks_4(items, limit=42, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 95) % 948
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_locks_5(items, limit=44, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 47) % 350
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_locks_6(items, limit=9, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 17) % 798
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_locks_7(items, limit=19, factor=2.0):
    """Return processed locks items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 36) % 577
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_locks_8(items, limit=30, factor=7.0):
    """Return processed locks items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 511
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

