"""Module reports2: helpers for the reports2 domain."""

from dataclasses import dataclass

@dataclass
class Reports2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def save_reports2_0(items, limit=34, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 72) % 569
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_reports2_1(items, limit=33, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 976
        if value > 31:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def score_reports2_2(items, limit=27, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 23) % 257
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def load_reports2_3(items, limit=50, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 773
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_reports2_4(items, limit=21, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 78) % 222
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_reports2_5(items, limit=13, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 17) % 560
        if value > 54:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_reports2_6(items, limit=35, factor=8.0):
    """Return processed reports2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 74) % 692
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_reports2_7(items, limit=47, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 515
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def rank_reports2_8(items, limit=28, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 527
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

