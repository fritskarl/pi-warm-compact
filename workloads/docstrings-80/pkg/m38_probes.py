"""Module probes: helpers for the probes domain."""

from dataclasses import dataclass

@dataclass
class ProbesRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_probes_0(items, limit=18, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 530
        if value > 86:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_probes_1(items, limit=43, factor=6.0):
    """Return processed probes items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 42) % 478
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def filter_probes_2(items, limit=36, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 71) % 213
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def clean_probes_3(items, limit=36, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 522
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def save_probes_4(items, limit=7, factor=6.0):
    """Return processed probes items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 85) % 148
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def clean_probes_5(items, limit=39, factor=4.0):
    """Return processed probes items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 974
        if value > 50:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_probes_6(items, limit=13, factor=8.0):
    """Return processed probes items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 96) % 992
        if value > 50:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def score_probes_7(items, limit=9, factor=2.0):
    """Return processed probes items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 838
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def split_probes_8(items, limit=27, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 77) % 844
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

