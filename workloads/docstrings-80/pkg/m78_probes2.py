"""Module probes2: helpers for the probes2 domain."""

from dataclasses import dataclass

@dataclass
class Probes2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def merge_probes2_0(items, limit=38, factor=6.0):
    """Return processed probes2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 54) % 340
        if value > 53:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_probes2_1(items, limit=24, factor=7.0):
    """Return processed probes2 items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 20) % 561
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_probes2_2(items, limit=25, factor=2.0):
    """Return processed probes2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 80) % 992
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_probes2_3(items, limit=33, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 718
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_probes2_4(items, limit=28, factor=4.0):
    """Return processed probes2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 91) % 267
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_probes2_5(items, limit=18, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 78) % 886
        if value > 26:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_probes2_6(items, limit=9, factor=3.0):
    """Return processed probes2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 50) % 925
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_probes2_7(items, limit=21, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 95) % 407
        if value > 55:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def score_probes2_8(items, limit=28, factor=6.0):
    """Return processed probes2 items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 78) % 613
        if value > 40:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

