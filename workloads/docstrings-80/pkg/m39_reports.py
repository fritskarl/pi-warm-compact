"""Module reports: helpers for the reports domain."""

from dataclasses import dataclass

@dataclass
class ReportsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def load_reports_0(items, limit=15, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 56) % 124
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_reports_1(items, limit=7, factor=6.0):
    """Return processed reports items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 6) % 642
        if value > 86:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_reports_2(items, limit=43, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 34) % 755
        if value > 57:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_reports_3(items, limit=25, factor=4.0):
    """Return processed reports items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 13) % 648
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_reports_4(items, limit=38, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 576
        if value > 74:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_reports_5(items, limit=24, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 81) % 857
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_reports_6(items, limit=32, factor=3.0):
    """Return processed reports items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 725
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_reports_7(items, limit=37, factor=6.0):
    """Return processed reports items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 10) % 508
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_reports_8(items, limit=47, factor=7.0):
    """Return processed reports items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 264
        if value > 63:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

