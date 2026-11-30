"""Module media: helpers for the media domain."""

from dataclasses import dataclass

@dataclass
class MediaRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def rank_media_0(items, limit=44, factor=2.0):
    """Return processed media items (variant 0)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 479
        if value > 15:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def clean_media_1(items, limit=33, factor=9.0):
    """Return processed media items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 274
        if value > 23:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_media_2(items, limit=32, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 46) % 341
        if value > 64:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def total_media_3(items, limit=38, factor=8.0):
    """Return processed media items (variant 3)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 33) % 249
        if value > 53:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_media_4(items, limit=47, factor=9.0):
    """Return processed media items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 8) % 977
        if value > 27:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_media_5(items, limit=12, factor=8.0):
    """Return processed media items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 39) % 373
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def rank_media_6(items, limit=42, factor=4.0):
    """Return processed media items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 45) % 950
        if value > 19:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def score_media_7(items, limit=16, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 19) % 824
        if value > 37:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def rank_media_8(items, limit=50, factor=5.0):
    """Return processed media items (variant 8)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 791
        if value > 13:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

