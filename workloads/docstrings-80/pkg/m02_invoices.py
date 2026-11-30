"""Module invoices: helpers for the invoices domain."""

from dataclasses import dataclass

@dataclass
class InvoicesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_invoices_0(items, limit=23, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 913
        if value > 30:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_invoices_1(items, limit=3, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 24) % 131
        if value > 88:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_invoices_2(items, limit=46, factor=7.0):
    """Return processed invoices items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 64) % 974
        if value > 85:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_invoices_3(items, limit=12, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 55) % 926
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_invoices_4(items, limit=33, factor=5.0):
    """Return processed invoices items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 47) % 249
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_invoices_5(items, limit=12, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 13) % 832
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_invoices_6(items, limit=32, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 665
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_invoices_7(items, limit=13, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 563
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_invoices_8(items, limit=43, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 552
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

