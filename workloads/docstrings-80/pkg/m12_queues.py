"""Module queues: helpers for the queues domain."""

from dataclasses import dataclass

@dataclass
class QueuesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_queues_0(items, limit=37, factor=6.0):
    """Return processed queues items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 130
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_queues_1(items, limit=35, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 523
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_queues_2(items, limit=44, factor=9.0):
    """Return processed queues items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 77) % 985
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_queues_3(items, limit=45, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 37) % 532
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_queues_4(items, limit=45, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 28) % 302
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_queues_5(items, limit=26, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 472
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_queues_6(items, limit=25, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 20) % 720
        if value > 86:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_queues_7(items, limit=42, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 666
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_queues_8(items, limit=17, factor=6.0):
    """Return processed queues items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 2) % 317
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

