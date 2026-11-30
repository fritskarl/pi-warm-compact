"""Module tokens2: helpers for the tokens2 domain."""

from dataclasses import dataclass

@dataclass
class Tokens2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_tokens2_0(items, limit=49, factor=2.0):
    """Return processed tokens2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 509
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def clean_tokens2_1(items, limit=12, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 927
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_tokens2_2(items, limit=48, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 706
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_tokens2_3(items, limit=18, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 200
        if value > 75:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_tokens2_4(items, limit=26, factor=6.0):
    """Return processed tokens2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 26) % 810
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_tokens2_5(items, limit=29, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 19) % 398
        if value > 62:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_tokens2_6(items, limit=27, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 61) % 251
        if value > 76:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_tokens2_7(items, limit=22, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 258
        if value > 42:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def rank_tokens2_8(items, limit=32, factor=9.0):
    """Return processed tokens2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 164
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

