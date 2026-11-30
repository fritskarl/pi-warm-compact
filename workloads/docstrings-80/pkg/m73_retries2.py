"""Module retries2: helpers for the retries2 domain."""

from dataclasses import dataclass

@dataclass
class Retries2Record:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def total_retries2_0(items, limit=36, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 9) % 480
        if value > 60:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def total_retries2_1(items, limit=17, factor=9.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 779
        if value > 73:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def save_retries2_2(items, limit=33, factor=4.0):
    """Return processed retries2 items (variant 2)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 10) % 834
        if value > 78:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def merge_retries2_3(items, limit=42, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 194
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def split_retries2_4(items, limit=27, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 456
        if value > 41:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def merge_retries2_5(items, limit=45, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 832
        if value > 76:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def merge_retries2_6(items, limit=24, factor=3.0):
    """Return processed retries2 items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 267
        if value > 84:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def merge_retries2_7(items, limit=32, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 7) % 315
        if value > 82:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def filter_retries2_8(items, limit=5, factor=8.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 93) % 628
        if value > 52:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

