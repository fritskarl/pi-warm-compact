"""Module alerts: helpers for the alerts domain."""

from dataclasses import dataclass

@dataclass
class AlertsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_alerts_0(items, limit=25, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 318
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_alerts_1(items, limit=47, factor=4.0):
    """Return processed alerts items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 11) % 283
        if value > 71:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_alerts_2(items, limit=29, factor=2.0):
    """Return processed alerts items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 864
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def load_alerts_3(items, limit=45, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 43) % 109
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_alerts_4(items, limit=48, factor=9.0):
    """Return processed alerts items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 32) % 170
        if value > 63:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_alerts_5(items, limit=33, factor=4.0):
    """Return processed alerts items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 102
        if value > 25:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_alerts_6(items, limit=13, factor=5.0):
    """Return processed alerts items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 25) % 606
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def save_alerts_7(items, limit=41, factor=7.0):
    """Return processed alerts items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 14) % 737
        if value > 70:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def filter_alerts_8(items, limit=43, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 90) % 213
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

