"""Module tokens: helpers for the tokens domain."""

from dataclasses import dataclass

@dataclass
class TokensRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_tokens_0(items, limit=22, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 89) % 115
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_tokens_1(items, limit=49, factor=9.0):
    """Return processed tokens items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 3) % 333
        if value > 29:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_tokens_2(items, limit=5, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 22) % 707
        if value > 15:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_tokens_3(items, limit=18, factor=9.0):
    """Return processed tokens items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 614
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_tokens_4(items, limit=36, factor=7.0):
    """Return processed tokens items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 19) % 511
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_tokens_5(items, limit=16, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 405
        if value > 70:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_tokens_6(items, limit=41, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 832
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_tokens_7(items, limit=14, factor=8.0):
    """Return processed tokens items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 98) % 275
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_tokens_8(items, limit=50, factor=3.0):
    """Return processed tokens items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 64) % 210
        if value > 51:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

