"""Module agents: helpers for the agents domain."""

from dataclasses import dataclass

@dataclass
class AgentsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_agents_0(items, limit=14, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 139
        if value > 12:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_agents_1(items, limit=3, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 61) % 761
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def rank_agents_2(items, limit=33, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 61) % 308
        if value > 36:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_agents_3(items, limit=10, factor=5.0):
    """Return processed agents items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 989
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_agents_4(items, limit=25, factor=9.0):
    """Return processed agents items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 48) % 811
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def clean_agents_5(items, limit=6, factor=5.0):
    """Return processed agents items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 68) % 148
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_agents_6(items, limit=43, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 16) % 792
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_agents_7(items, limit=35, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 73) % 594
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_agents_8(items, limit=31, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 99) % 110
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

