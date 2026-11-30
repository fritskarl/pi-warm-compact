"""Module fleets2: helpers for the fleets2 domain."""

from dataclasses import dataclass

@dataclass
class Fleets2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_fleets2_0(items, limit=3, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 71) % 147
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def load_fleets2_1(items, limit=36, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 66) % 109
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def score_fleets2_2(items, limit=4, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 44) % 210
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_fleets2_3(items, limit=44, factor=7.0):
    """Return processed fleets2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 86) % 938
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_fleets2_4(items, limit=10, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 22) % 392
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_fleets2_5(items, limit=12, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 423
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_fleets2_6(items, limit=18, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 65) % 867
        if value > 69:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_fleets2_7(items, limit=48, factor=3.0):
    """Return processed fleets2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 88) % 420
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_fleets2_8(items, limit=9, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 844
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

