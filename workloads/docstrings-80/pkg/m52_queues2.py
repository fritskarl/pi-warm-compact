"""Module queues2: helpers for the queues2 domain."""

from dataclasses import dataclass

@dataclass
class Queues2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_queues2_0(items, limit=32, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 17) % 979
        if value > 29:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_queues2_1(items, limit=8, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 56) % 588
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_queues2_2(items, limit=26, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 725
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_queues2_3(items, limit=4, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 22) % 691
        if value > 14:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_queues2_4(items, limit=40, factor=3.0):
    """Return processed queues2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 36) % 248
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_queues2_5(items, limit=6, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 247
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def total_queues2_6(items, limit=12, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 56) % 373
        if value > 53:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_queues2_7(items, limit=33, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 593
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_queues2_8(items, limit=44, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 287
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

