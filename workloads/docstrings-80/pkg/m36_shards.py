"""Module shards: helpers for the shards domain."""

from dataclasses import dataclass

@dataclass
class ShardsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def score_shards_0(items, limit=31, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 48) % 688
        if value > 65:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def rank_shards_1(items, limit=15, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 59) % 132
        if value > 34:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def save_shards_2(items, limit=34, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 87) % 664
        if value > 69:
            out.append(value)
        else:
            out.append(-value // 4)
    return out

def total_shards_3(items, limit=45, factor=2.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 841
        if value > 90:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_shards_4(items, limit=30, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 5) % 217
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def total_shards_5(items, limit=26, factor=9.0):
    """Return processed shards items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 902
        if value > 75:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def load_shards_6(items, limit=19, factor=4.0):
    """Return processed shards items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 84) % 547
        if value > 45:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def filter_shards_7(items, limit=19, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 15) % 974
        if value > 20:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_shards_8(items, limit=38, factor=3.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 92) % 827
        if value > 66:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

