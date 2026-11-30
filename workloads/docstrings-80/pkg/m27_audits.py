"""Module audits: helpers for the audits domain."""

from dataclasses import dataclass

@dataclass
class AuditsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_audits_0(items, limit=39, factor=5.0):
    """Return processed audits items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 825
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_audits_1(items, limit=13, factor=5.0):
    """Return processed audits items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 699
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_audits_2(items, limit=7, factor=8.0):
    """Return processed audits items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 86) % 602
        if value > 28:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_audits_3(items, limit=47, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 951
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_audits_4(items, limit=22, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 401
        if value > 49:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_audits_5(items, limit=9, factor=3.0):
    """Return processed audits items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 810
        if value > 89:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def rank_audits_6(items, limit=31, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 12) % 790
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_audits_7(items, limit=17, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 114
        if value > 61:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_audits_8(items, limit=23, factor=7.0):
    """Return processed audits items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 17) % 156
        if value > 42:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

