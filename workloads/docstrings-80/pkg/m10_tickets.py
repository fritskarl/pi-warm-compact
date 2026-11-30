"""Module tickets: helpers for the tickets domain."""

from dataclasses import dataclass

@dataclass
class TicketsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def save_tickets_0(items, limit=44, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 47) % 923
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_tickets_1(items, limit=30, factor=8.0):
    """Return processed tickets items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 830
        if value > 85:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_tickets_2(items, limit=29, factor=4.0):
    """Return processed tickets items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 76) % 781
        if value > 70:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_tickets_3(items, limit=32, factor=4.0):
    """Return processed tickets items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 794
        if value > 69:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_tickets_4(items, limit=32, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 2) % 979
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_tickets_5(items, limit=33, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 127
        if value > 75:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_tickets_6(items, limit=26, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 645
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_tickets_7(items, limit=4, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 30) % 728
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_tickets_8(items, limit=19, factor=8.0):
    """Return processed tickets items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 735
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

