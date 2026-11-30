"""Module rules: helpers for the rules domain."""

from dataclasses import dataclass

@dataclass
class RulesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def total_rules_0(items, limit=19, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 42) % 969
        if value > 22:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_rules_1(items, limit=5, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 984
        if value > 76:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_rules_2(items, limit=25, factor=3.0):
    """Return processed rules items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 49) % 736
        if value > 18:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_rules_3(items, limit=11, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 873
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_rules_4(items, limit=3, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 18) % 951
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_rules_5(items, limit=40, factor=8.0):
    """Return processed rules items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 45) % 177
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_rules_6(items, limit=20, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 28) % 666
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_rules_7(items, limit=10, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 79) % 404
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_rules_8(items, limit=4, factor=4.0):
    """Return processed rules items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 37) % 114
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

