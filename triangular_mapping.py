"""Linear number mapping and CPU arithmetic classification on triangular cells."""

from dataclasses import dataclass
import operator

import numpy as np

from memory_policy import MemoryEstimate, require_memory
from number_theory import (
    divisor_count_int,
    PALINDROMIC_MODES, palindromic_mask, palindrome_memory_estimate,
    is_prime_power,
    is_semiprime,
    is_square_free,
    mobius_int,
    prime_mask_for_values,
    scalar_sequence_mask,
    scalar_sequence_values,
)
from triangular_geometry import INT64_MAX, INT64_MIN, TriangularGeometry


SUPPORTED_TRIANGULAR_PLACEMENTS = ("Linear",)
SUPPORTED_ARITHMETIC_MODES = (
    "Primes",
    "Palindromic Numbers",
    "Palindromic Primes",
    "Multiples of k",
    "Semiprimes",
    "Prime powers",
    "Square-free numbers",
    "Twin primes",
    "Sophie Germain primes",
    "Safe primes",
    "Coprimes with N",
    "Residues modulo N",
    "Divisor count τ(n)",
    "Möbius μ(n)",
    "GCD with N",
)


def _integer(value, name: str) -> int:
    if isinstance(value, bool):
        raise TypeError(f"{name} must be an integer, not bool")
    try:
        return int(operator.index(value))
    except TypeError as exc:
        raise TypeError(f"{name} must be an integer") from exc


def _placement(value) -> str:
    if value not in SUPPORTED_TRIANGULAR_PLACEMENTS:
        raise ValueError(
            f"unsupported triangular placement {value!r}; only 'Linear' is supported"
        )
    return value


def _array_estimate(operation: str, cells: int, bytes_per_cell: int) -> MemoryEstimate:
    size = int(cells) * int(bytes_per_cell)
    # arange + offset creates an output while the arange input is still live.
    return MemoryEstimate(
        operation, persistent=size, temporary=size,
        components={operation: size, "arange addition temporary": size},
    )


@dataclass(frozen=True, slots=True)
class TriangularLinearMapping:
    """Linear placement over one validated compact triangular domain."""

    geometry: TriangularGeometry
    placement: str = "Linear"

    def __post_init__(self) -> None:
        if not isinstance(self.geometry, TriangularGeometry):
            raise TypeError("geometry must be a TriangularGeometry")
        object.__setattr__(self, "placement", _placement(self.placement))

    @property
    def identity(self) -> tuple:
        return self.geometry.identity + (self.placement,)

    @property
    def integer_interval(self) -> tuple[int, int]:
        return self.geometry.integer_interval

    def logical_to_integer(self, layer, row, column) -> int:
        return self.geometry.integer_at(layer, row, column)

    def integer_to_logical(self, integer) -> tuple[int, int, int]:
        integer = _integer(integer, "integer")
        start, end = self.integer_interval
        if not start <= integer <= end:
            raise IndexError(f"integer {integer} is outside [{start}, {end}]")
        return self.geometry.index_to_logical(integer - start)

    def row_integers(self, layer, row) -> np.ndarray:
        start_index = self.geometry.logical_to_index(layer, row, 0)
        width = self.geometry.row_width(row)
        require_memory(_array_estimate("triangular row integers", width, 8))
        return np.arange(width, dtype=np.int64) + np.int64(
            self.geometry.start + start_index
        )

    def layer_integers(self, layer) -> np.ndarray:
        layer = _integer(layer, "layer")
        if not 0 <= layer < self.geometry.z:
            raise IndexError(f"layer {layer} is outside [0, {self.geometry.z})")
        count = self.geometry.layer_capacity
        require_memory(_array_estimate("triangular layer integers", count, 8))
        return np.arange(count, dtype=np.int64) + np.int64(
            self.geometry.start + layer * count
        )

    def iter_integers(self):
        start, end = self.integer_interval
        return iter(range(start, end + 1))

    def materialize(self) -> np.ndarray:
        """Return compact int64 integers with shape (Z,N), without padding."""
        count = self.geometry.total_capacity
        require_memory(_array_estimate("triangular linear integers", count, 8))
        values = np.arange(count, dtype=np.int64) + np.int64(self.geometry.start)
        return values.reshape(self.geometry.z, self.geometry.layer_capacity)


@dataclass(frozen=True, slots=True)
class TriangularClassification:
    mode: str
    parameter: int
    placement: str
    numbers: np.ndarray
    selected: np.ndarray
    scalar_values: np.ndarray | None = None


def classify_triangular(mapping, mode="Primes", parameter=2) -> TriangularClassification:
    """Classify compact Linear cells with the existing CPU arithmetic definitions."""
    if not isinstance(mapping, TriangularLinearMapping):
        raise TypeError("mapping must be a TriangularLinearMapping")
    from compute_backend import require_arithmetic_backend
    require_arithmetic_backend(mode)
    if mode not in SUPPORTED_ARITHMETIC_MODES:
        raise ValueError(f"unsupported triangular arithmetic mode: {mode}")
    parameter = _integer(parameter, "parameter")
    start, end = mapping.integer_interval
    if mode == "Twin primes" and end > INT64_MAX - 2:
        raise OverflowError("Twin-prime partner n+2 exceeds the int64 range")
    if mode == "Sophie Germain primes" and end > (INT64_MAX - 1) // 2:
        raise OverflowError("Sophie Germain partner 2n+1 exceeds the int64 range")
    if mode == "Safe primes" and start <= INT64_MIN:
        raise OverflowError("Safe-prime partner (n-1)//2 exceeds the int64 range")

    cells = mapping.geometry.total_capacity
    require_memory(MemoryEstimate(
        "triangular arithmetic classification",
        persistent=cells * 9,
        temporary=cells * 16,
        components={"numbers and selection": cells * 9, "classification workspace": cells * 16},
    ))
    if mode in PALINDROMIC_MODES:
        require_memory(palindrome_memory_estimate(*mapping.integer_interval, cells,
            primes=mode == "Palindromic Primes"))
    numbers = mapping.materialize()
    scalar_values = None
    if mode == "Primes":
        selected = prime_mask_for_values(numbers)
    elif mode == "Multiples of k":
        selected = numbers % max(1, abs(parameter)) == 0
    elif mode == "Semiprimes":
        selected = scalar_sequence_mask(numbers, is_semiprime)
    elif mode == "Prime powers":
        selected = scalar_sequence_mask(numbers, is_prime_power)
    elif mode == "Square-free numbers":
        selected = scalar_sequence_mask(numbers, is_square_free)
    elif mode == "Twin primes":
        selected = prime_mask_for_values(numbers) & prime_mask_for_values(numbers + 2)
    elif mode == "Sophie Germain primes":
        selected = prime_mask_for_values(numbers) & prime_mask_for_values(2 * numbers + 1)
    elif mode == "Safe primes":
        selected = (
            prime_mask_for_values(numbers)
            & (numbers > 2)
            & prime_mask_for_values((numbers - 1) // 2)
        )
    elif mode in PALINDROMIC_MODES:
        selected = palindromic_mask(numbers, primes=mode == "Palindromic Primes")
    elif mode == "Coprimes with N":
        selected = np.gcd(np.abs(numbers), max(1, abs(parameter))) == 1
    elif mode == "Residues modulo N":
        selected = np.ones(numbers.shape, dtype=bool)
        scalar_values = np.mod(numbers, max(1, abs(parameter))).astype(np.float64)
    elif mode == "Divisor count τ(n)":
        selected = numbers > 0
        scalar_values = scalar_sequence_values(numbers, divisor_count_int)
    elif mode == "Möbius μ(n)":
        scalar_values = scalar_sequence_values(numbers, mobius_int)
        selected = scalar_values != 0
    else:  # GCD with N
        selected = np.ones(numbers.shape, dtype=bool)
        scalar_values = np.gcd(
            np.abs(numbers), max(1, abs(parameter))
        ).astype(np.float64)
    return TriangularClassification(
        mode=mode,
        parameter=parameter,
        placement=mapping.placement,
        numbers=numbers,
        selected=np.asarray(selected, dtype=bool),
        scalar_values=scalar_values,
    )
