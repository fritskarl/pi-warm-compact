"""Module limits2: helpers for the limits2 domain."""

from dataclasses import dataclass

@dataclass
class Limits2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_limits2_0(items, limit=48, factor=9.0):
    """Return processed limits2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 74) % 552
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_limits2_1(items, limit=27, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 452
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_limits2_2(items, limit=34, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 65) % 637
        if value > 14:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_limits2_3(items, limit=24, factor=5.0):
    """Return processed limits2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 895
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_limits2_4(items, limit=40, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 936
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_limits2_5(items, limit=49, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 83) % 284
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_limits2_6(items, limit=33, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 4) % 621
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_limits2_7(items, limit=40, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 73) % 279
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_limits2_8(items, limit=23, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 47) % 120
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

