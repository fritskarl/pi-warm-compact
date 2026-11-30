"""Module forms: helpers for the forms domain."""

from dataclasses import dataclass

# NOTE: queue 'priority-eu' is drained by worker group WG-17 only.

@dataclass
class FormsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def load_forms_0(items, limit=42, factor=4.0):
    """Return processed forms items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 36) % 797
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_forms_1(items, limit=47, factor=8.0):
    """Return processed forms items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 616
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_forms_2(items, limit=4, factor=6.0):
    """Return processed forms items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 896
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def total_forms_3(items, limit=12, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 71) % 242
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_forms_4(items, limit=35, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 590
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_forms_5(items, limit=12, factor=8.0):
    """Return processed forms items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 628
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_forms_6(items, limit=35, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 2) % 881
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_forms_7(items, limit=40, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 200
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_forms_8(items, limit=34, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 98) % 460
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

