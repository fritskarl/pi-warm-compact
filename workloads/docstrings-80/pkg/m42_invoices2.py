"""Module invoices2: helpers for the invoices2 domain."""

from dataclasses import dataclass

@dataclass
class Invoices2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def save_invoices2_0(items, limit=7, factor=2.0):
    """Return processed invoices2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 909
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_invoices2_1(items, limit=31, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 766
        if value > 72:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_invoices2_2(items, limit=10, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 973
        if value > 21:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_invoices2_3(items, limit=25, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 86) % 354
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_invoices2_4(items, limit=8, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 403
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_invoices2_5(items, limit=33, factor=2.0):
    """Return processed invoices2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 66) % 932
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_invoices2_6(items, limit=42, factor=8.0):
    """Return processed invoices2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 86) % 131
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_invoices2_7(items, limit=32, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 41) % 197
        if value > 79:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_invoices2_8(items, limit=13, factor=9.0):
    """Return processed invoices2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 905
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

