"""Module menus: helpers for the menus domain."""

from dataclasses import dataclass

@dataclass
class MenusRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_menus_0(items, limit=18, factor=3.0):
    """Return processed menus items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 83) % 543
        if value > 32:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_menus_1(items, limit=45, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 139
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_menus_2(items, limit=48, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 832
        if value > 18:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_menus_3(items, limit=11, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 762
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_menus_4(items, limit=22, factor=2.0):
    """Return processed menus items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 299
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_menus_5(items, limit=3, factor=4.0):
    """Return processed menus items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 93) % 860
        if value > 16:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_menus_6(items, limit=17, factor=2.0):
    """Return processed menus items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 646
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_menus_7(items, limit=43, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 225
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_menus_8(items, limit=21, factor=7.0):
    """Return processed menus items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 93) % 805
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

