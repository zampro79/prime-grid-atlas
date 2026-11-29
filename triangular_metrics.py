"""Approved STEP 14G-B metrics, adapted from compact triangular hits only."""

import math
import numpy as np
from compact_metrics import global_hit_metrics, conditional_occupancy, integer
from memory_policy import MemoryEstimate, require_memory
from number_theory import euler_phi_ratio, omega_int, divisor_count_int
from triangular_geometry import TriangularGeometry
from triangular_layers import TriangularLayers
from triangular_mapping import SUPPORTED_ARITHMETIC_MODES, TriangularLinearMapping


SCIENTIFIC_CAPABILITIES = {
    "global_counts": "SUPPORTED", "frequencies": "SUPPORTED",
    "activity": "SUPPORTED", "densities": "SUPPORTED",
    "global_hit_entropy": "SUPPORTED", "coprime_occupancy": "SUPPORTED",
    "phi_omega_tau": "SUPPORTED",
    "gradient": "DEFERRED", "local_entropy": "DEFERRED", "edges": "DEFERRED",
    "fft": "DEFERRED", "beauty_structural": "DEFERRED", "random_baseline": "DEFERRED",
    "autocovariance": "UNDEFINED", "residuals": "UNDEFINED",
    "placement_distance": "NOT_APPLICABLE",
    "public_moments_extrema_quantiles": "NOT_AUTHORIZED",
}


def triangular_metrics(geometry, hits, *, layer_count=None, layer_start=0,
                       mode="Primes", parameter=2):
    """Summarize an existing compact accumulation without materializing Z*N.

    The caller supplies counts classified by the named mode on the declared
    layer interval. Scalar modes use their validated Boolean selection mask.
    """
    if not isinstance(geometry, TriangularGeometry):
        raise TypeError("geometry must be TriangularGeometry")
    if mode not in SUPPORTED_ARITHMETIC_MODES:
        raise ValueError("unsupported arithmetic mode")
    parameter = integer(parameter, "parameter")
    start = integer(layer_start, "layer_start")
    count = geometry.z - start if layer_count is None else integer(layer_count, "layer_count")
    if not 0 <= start < start + count <= geometry.z:
        raise ValueError("invalid nonempty layer interval")
    n = geometry.layer_capacity
    if not isinstance(hits, np.ndarray) or hits.shape != (n,):
        raise ValueError("metrics require exactly N compact hits, never a canvas")
    require_memory(MemoryEstimate(
        "triangular scientific metrics", temporary=n * 128 + geometry.y * 32,
        components={"compact statistics and coprime workspace": n * 128,
                    "row summaries": geometry.y * 32},
    ))
    result = global_hit_metrics(hits, count)
    base = geometry.start + start * n
    # Python gcd handles INT64_MIN exactly, without np.abs overflow.
    coprime = np.fromiter((math.gcd(base + i, n) == 1 for i in range(n)),
                         dtype=bool, count=n)
    result.update(conditional_occupancy(hits, coprime))
    row_counts = tuple(sum(map(int, hits[a:b])) for a, b in
                       zip(geometry.row_offsets, geometry.row_offsets[1:]))
    result.update(
        row_counts=row_counts,
        row_densities=tuple(c / (count * w) for c, w in zip(row_counts, geometry.widths)),
        step=n, phi_ratio=euler_phi_ratio(n), omega=omega_int(n), tau=divisor_count_int(n),
        layer_count=count, layer_start=start, valid_positions=n,
        identity=(geometry.identity, n, mode, parameter, "Linear", start, count),
    )
    return result


def compute_triangular_metrics(mapping, mode="Primes", parameter=2, *,
                               strategy="streaming", block_layers=1):
    """Headless entry point using validated streaming/blocked/integral counts."""
    layers = TriangularLayers(mapping)
    require_memory(MemoryEstimate(
        "triangular accumulation with scientific metrics",
        temporary=mapping.geometry.layer_capacity * 192 + mapping.geometry.y * 64 + mapping.geometry.z * 16,
    ))
    accumulated = layers.accumulate_xy(mode, parameter, strategy=strategy,
                                      block_layers=block_layers)
    return triangular_metrics(mapping.geometry, accumulated.hits,
                              mode=mode, parameter=parameter)
