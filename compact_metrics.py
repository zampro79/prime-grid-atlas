"""Geometry-independent global statistics on explicit valid hit vectors."""

import math
import operator
import numpy as np
from memory_policy import MemoryEstimate, require_memory


def integer(value, name):
    if isinstance(value, (bool, np.bool_)):
        raise TypeError(f"{name} must be an integer")
    return operator.index(value)


def validate_hits(hits, layers):
    layers = integer(layers, "layers")
    if not 1 <= layers <= np.iinfo(np.int64).max:
        raise ValueError("layers must be positive and int64 representable")
    if not isinstance(hits, np.ndarray) or hits.ndim != 1:
        raise TypeError("hits must be a compact one-dimensional NumPy vector")
    if hits.dtype.kind not in "iu":
        raise TypeError("hits must contain exact integer counts")
    if hits.size == 0:
        raise ValueError("hits must contain at least one valid observation")
    require_memory(MemoryEstimate(
        "compact global metrics", temporary=int(hits.size) * 96,
        components={"histogram masks frequencies and public hit copy": int(hits.size) * 96},
    ))
    if np.any(hits < 0) or np.any(hits > layers):
        raise ValueError("hits must lie in [0, layers]")
    return layers


def global_hit_metrics(hits, layers):
    """Counts, frequencies, occupancy and exact-value histogram entropy.

    No spatial operations, padding, random controls or sample moments occur.
    """
    layers = validate_hits(hits, layers)
    n = int(hits.size)
    total = sum(map(int, hits))  # Python integers prevent reduction overflow.
    active = int(np.count_nonzero(hits))
    values, counts = np.unique(hits, return_counts=True)
    histogram = {int(v): int(c) for v, c in zip(values, counts)}
    entropy = (0.0 if counts.size == 1 else
               -math.fsum((int(c) / n) * math.log2(int(c) / n) for c in counts))
    return {
        "hits": hits.astype(np.int64, copy=True),
        "frequencies": hits.astype(np.float64) / layers,
        "total_selected": total,
        "active_positions": active,
        "inactive_positions": n - active,
        "alive_density": active / n,
        "global_density": total / (n * layers),
        "hit_histogram": histogram,
        "global_entropy": entropy,
    }


def conditional_occupancy(hits, condition):
    """Conditional active counts; ratios on empty groups are baseline zero."""
    if not isinstance(hits, np.ndarray) or hits.ndim != 1 or hits.dtype.kind not in "iu":
        raise TypeError("hits must be a compact integer vector")
    if not isinstance(condition, np.ndarray) or condition.dtype != np.bool_ or condition.shape != hits.shape:
        raise ValueError("condition must be a Boolean vector with exactly the hit shape")
    require_memory(MemoryEstimate("compact conditional occupancy", temporary=int(hits.size) * 4))
    if hits.size == 0 or np.any(hits < 0):
        raise ValueError("hits must be nonempty and nonnegative")
    active = hits > 0
    count = int(np.count_nonzero(condition))
    complement = int(hits.size) - count
    selected = int(np.count_nonzero(active & condition))
    other = int(np.count_nonzero(active & ~condition))
    return {
        "coprime_count": count,
        "noncoprime_count": complement,
        "coprime_alive_count": selected,
        "noncoprime_alive_count": other,
        "coprime_alive_ratio": selected / count if count else 0.0,
        "noncoprime_alive_ratio": other / complement if complement else 0.0,
    }
