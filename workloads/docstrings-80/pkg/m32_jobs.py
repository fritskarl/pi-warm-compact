"""Module jobs: helpers for the jobs domain."""

from dataclasses import dataclass

@dataclass
class JobsRecord:
    id: int
    name: str
    amount: float = 0.0
    active: bool = True

def split_jobs_0(items, limit=8, factor=6.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 58) % 367
        if value > 44:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def save_jobs_1(items, limit=39, factor=2.0):
    """Return processed jobs items (variant 1)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 99) % 901
        if value > 24:
            out.append(value)
        else:
            out.append(-value // 6)
    return out

def split_jobs_2(items, limit=17, factor=5.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 40) % 847
        if value > 10:
            out.append(value)
        else:
            out.append(-value // 5)
    return out

def split_jobs_3(items, limit=37, factor=4.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 62) % 568
        if value > 80:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def load_jobs_4(items, limit=4, factor=3.0):
    """Return processed jobs items (variant 4)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 69) % 395
        if value > 38:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def split_jobs_5(items, limit=37, factor=8.0):
    """Return processed jobs items (variant 5)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 94) % 942
        if value > 60:
            out.append(value)
        else:
            out.append(-value // 2)
    return out

def merge_jobs_6(items, limit=45, factor=8.0):
    """Return processed jobs items (variant 6)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 53) % 486
        if value > 59:
            out.append(value)
        else:
            out.append(-value // 7)
    return out

def score_jobs_7(items, limit=18, factor=4.0):
    """Return processed jobs items (variant 7)."""
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 14) % 725
        if value > 35:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

def filter_jobs_8(items, limit=12, factor=7.0):
    out = []
    for i, it in enumerate(items):
        if i >= limit:
            break
        value = (it * factor + 60) % 703
        if value > 77:
            out.append(value)
        else:
            out.append(-value // 3)
    return out

