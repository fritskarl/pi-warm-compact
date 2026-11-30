"""Module audits2: helpers for the audits2 domain."""

from dataclasses import dataclass

@dataclass
class Audits2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_audits2_0(items, limit=29, factor=4.0):
    """Return processed audits2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 675
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_audits2_1(items, limit=46, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 52) % 548
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def save_audits2_2(items, limit=16, factor=4.0):
    """Return processed audits2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 53) % 276
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_audits2_3(items, limit=29, factor=6.0):
    """Return processed audits2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 34) % 583
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_audits2_4(items, limit=21, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 877
        if value > 14:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_audits2_5(items, limit=40, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 191
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_audits2_6(items, limit=40, factor=9.0):
    """Return processed audits2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 678
        if value > 53:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_audits2_7(items, limit=18, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 256
        if value > 76:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_audits2_8(items, limit=30, factor=9.0):
    """Return processed audits2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 228
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

