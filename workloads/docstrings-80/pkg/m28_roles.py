"""Module roles: helpers for the roles domain."""

from dataclasses import dataclass

@dataclass
class RolesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_roles_0(items, limit=36, factor=3.0):
    """Return processed roles items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 75) % 192
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_roles_1(items, limit=11, factor=7.0):
    """Return processed roles items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 848
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def clean_roles_2(items, limit=13, factor=7.0):
    """Return processed roles items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 105
        if value > 33:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_roles_3(items, limit=15, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 672
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_roles_4(items, limit=27, factor=6.0):
    """Return processed roles items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 93) % 993
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_roles_5(items, limit=34, factor=8.0):
    """Return processed roles items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 277
        if value > 29:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_roles_6(items, limit=49, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 554
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_roles_7(items, limit=33, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 964
        if value > 18:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_roles_8(items, limit=18, factor=6.0):
    """Return processed roles items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 230
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

