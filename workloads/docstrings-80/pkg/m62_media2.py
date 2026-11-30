"""Module media2: helpers for the media2 domain."""

from dataclasses import dataclass

@dataclass
class Media2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def save_media2_0(items, limit=39, factor=7.0):
    """Return processed media2 items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 3) % 557
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_media2_1(items, limit=3, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 49) % 784
        if value > 81:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_media2_2(items, limit=18, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 27) % 948
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_media2_3(items, limit=21, factor=2.0):
    """Return processed media2 items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 142
        if value > 70:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_media2_4(items, limit=33, factor=4.0):
    """Return processed media2 items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 29) % 279
        if value > 12:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def merge_media2_5(items, limit=47, factor=5.0):
    """Return processed media2 items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 97) % 779
        if value > 68:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_media2_6(items, limit=19, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 73) % 523
        if value > 47:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def clean_media2_7(items, limit=5, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 1) % 913
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def clean_media2_8(items, limit=12, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 48) % 719
        if value > 60:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

