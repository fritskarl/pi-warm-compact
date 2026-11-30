"""Module users2: helpers for the users2 domain."""

from dataclasses import dataclass

@dataclass
class Users2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def save_users2_0(items, limit=34, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 796
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_users2_1(items, limit=5, factor=2.0):
    """Return processed users2 items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 22) % 605
        if value > 14:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_users2_2(items, limit=44, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 344
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_users2_3(items, limit=4, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 53) % 660
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_users2_4(items, limit=12, factor=6.0):
    """Return processed users2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 61) % 905
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_users2_5(items, limit=39, factor=3.0):
    """Return processed users2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 98) % 939
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def filter_users2_6(items, limit=46, factor=3.0):
    """Return processed users2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 74) % 138
        if value > 16:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_users2_7(items, limit=16, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 400
        if value > 28:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_users2_8(items, limit=4, factor=6.0):
    """Return processed users2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 52) % 654
        if value > 56:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

