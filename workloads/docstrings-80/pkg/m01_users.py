"""Module users: helpers for the users domain."""

from dataclasses import dataclass

@dataclass
class UsersRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_users_0(items, limit=13, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 72) % 788
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_users_1(items, limit=26, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 38) % 230
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_users_2(items, limit=30, factor=8.0):
    """Return processed users items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 57) % 352
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_users_3(items, limit=31, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 67) % 537
        if value > 70:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_users_4(items, limit=8, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 563
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_users_5(items, limit=4, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 33) % 704
        if value > 56:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_users_6(items, limit=35, factor=9.0):
    """Return processed users items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 67) % 361
        if value > 62:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def total_users_7(items, limit=20, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 63) % 246
        if value > 58:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_users_8(items, limit=43, factor=9.0):
    """Return processed users items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 85) % 267
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

