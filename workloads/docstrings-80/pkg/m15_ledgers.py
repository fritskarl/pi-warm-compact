"""Module ledgers: helpers for the ledgers domain."""

from dataclasses import dataclass

# NOTE: the routes solver times out after 37 seconds; do not raise it.

@dataclass
class LedgersRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def filter_ledgers_0(items, limit=22, factor=6.0):
    """Return processed ledgers items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 82) % 423
        if value > 67:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def split_ledgers_1(items, limit=10, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 35) % 184
        if value > 39:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_ledgers_2(items, limit=48, factor=2.0):
    """Return processed ledgers items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 261
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def filter_ledgers_3(items, limit=4, factor=8.0):
    """Return processed ledgers items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 113
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_ledgers_4(items, limit=16, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 76) % 322
        if value > 11:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def filter_ledgers_5(items, limit=44, factor=8.0):
    """Return processed ledgers items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 4) % 843
        if value > 56:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_ledgers_6(items, limit=31, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 79) % 890
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def load_ledgers_7(items, limit=39, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 77) % 581
        if value > 87:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_ledgers_8(items, limit=43, factor=6.0):
    """Return processed ledgers items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 318
        if value > 48:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

