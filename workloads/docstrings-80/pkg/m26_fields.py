"""Module fields: helpers for the fields domain."""

from dataclasses import dataclass

@dataclass
class FieldsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_fields_0(items, limit=8, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 223
        if value > 16:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def filter_fields_1(items, limit=5, factor=7.0):
    """Return processed fields items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 311
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_fields_2(items, limit=29, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 379
        if value > 15:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_fields_3(items, limit=13, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 437
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_fields_4(items, limit=24, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 509
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_fields_5(items, limit=9, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 662
        if value > 25:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_fields_6(items, limit=29, factor=8.0):
    """Return processed fields items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 49) % 908
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_fields_7(items, limit=43, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 757
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_fields_8(items, limit=20, factor=7.0):
    """Return processed fields items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 821
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

