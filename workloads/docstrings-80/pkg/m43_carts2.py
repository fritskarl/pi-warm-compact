"""Module carts2: helpers for the carts2 domain."""

from dataclasses import dataclass

@dataclass
class Carts2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_carts2_0(items, limit=18, factor=9.0):
    """Return processed carts2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 65) % 928
        if value > 28:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_carts2_1(items, limit=29, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 606
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_carts2_2(items, limit=16, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 64) % 964
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_carts2_3(items, limit=21, factor=4.0):
    """Return processed carts2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 951
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_carts2_4(items, limit=20, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 3) % 271
        if value > 25:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_carts2_5(items, limit=32, factor=5.0):
    """Return processed carts2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 86) % 913
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_carts2_6(items, limit=27, factor=5.0):
    """Return processed carts2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 95) % 275
        if value > 32:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_carts2_7(items, limit=48, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 414
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_carts2_8(items, limit=8, factor=2.0):
    """Return processed carts2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 419
        if value > 60:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

