"""Module agents2: helpers for the agents2 domain."""

from dataclasses import dataclass

@dataclass
class Agents2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def clean_agents2_0(items, limit=46, factor=5.0):
    """Return processed agents2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 887
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_agents2_1(items, limit=9, factor=6.0):
    """Return processed agents2 items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 966
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_agents2_2(items, limit=17, factor=2.0):
    """Return processed agents2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 73) % 935
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_agents2_3(items, limit=39, factor=4.0):
    """Return processed agents2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 71) % 667
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_agents2_4(items, limit=4, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 581
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_agents2_5(items, limit=49, factor=4.0):
    """Return processed agents2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 96) % 743
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_agents2_6(items, limit=26, factor=6.0):
    """Return processed agents2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 331
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_agents2_7(items, limit=5, factor=3.0):
    """Return processed agents2 items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 23) % 936
        if value > 75:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_agents2_8(items, limit=20, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 75) % 557
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

