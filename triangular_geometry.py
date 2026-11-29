"""Compact mathematical core for the triangular geometry.

This module deliberately has no application, rendering, NumPy, Qt, or GPU
dependencies.  It specifies valid cells only; dense visual adapters belong to
a later integration step.
"""

from bisect import bisect_right
from dataclasses import dataclass, field
import operator
import sys
from typing import Iterator


INT64_MIN = -(1 << 63)
INT64_MAX = (1 << 63) - 1
GEOMETRY_SCHEMA = "pga.triangular-geometry/1"
DISCRETIZATION = "odd_half_width_nearest_half_up/2"
COORDINATE_CONVENTION = "u2_centered/1"


def _integer(value, name: str) -> int:
    """Return an exact integer index, rejecting bool and lossy coercions."""
    if isinstance(value, bool):
        raise TypeError(f"{name} must be an integer, not bool")
    try:
        result = operator.index(value)
    except TypeError as exc:
        raise TypeError(f"{name} must be an integer") from exc
    return int(result)


def _positive_dimension(value, name: str) -> int:
    result = _integer(value, name)
    if result < 1:
        raise ValueError(f"{name} must be positive")
    if result > sys.maxsize:
        raise OverflowError(f"{name} exceeds the supported index range")
    return result


def triangular_row_width(x, y, row) -> int:
    """Return the exact nearest/half-up width of one triangular row."""
    x = _positive_dimension(x, "x")
    if x % 2 == 0:
        raise ValueError("Triangular X must be odd")
    y = _positive_dimension(y, "y")
    row = _integer(row, "row")
    if not 0 <= row < y:
        raise IndexError(f"row {row} is outside [0, {y})")
    if y == 1:
        return x
    return 2 * ((2 * row * ((x - 1) // 2) + y - 1) // (2 * (y - 1))) + 1


@dataclass(frozen=True, slots=True)
class TriangularCell:
    """One valid logical cell and its compact/geometric identities."""

    layer: int
    row: int
    column: int
    index: int
    integer: int
    u2: int


@dataclass(frozen=True, slots=True)
class TriangularGeometry:
    """Immutable compact domain made exclusively of valid triangular cells."""

    x: int
    y: int
    z: int = 1
    start: int = 1
    widths: tuple[int, ...] = field(init=False, repr=False)
    row_offsets: tuple[int, ...] = field(init=False, repr=False)
    layer_capacity: int = field(init=False)
    total_capacity: int = field(init=False)

    def __post_init__(self) -> None:
        x = _positive_dimension(self.x, "x")
        y = _positive_dimension(self.y, "y")
        z = _positive_dimension(self.z, "z")
        start = _integer(self.start, "start")
        if not INT64_MIN <= start <= INT64_MAX:
            raise OverflowError("start is outside the int64 range")

        widths = tuple(triangular_row_width(x, y, row) for row in range(y))
        offsets = [0]
        for width in widths:
            next_offset = offsets[-1] + width
            if next_offset > sys.maxsize:
                raise OverflowError("layer capacity exceeds the supported index range")
            offsets.append(next_offset)
        layer_capacity = offsets[-1]
        total_capacity = layer_capacity * z
        if total_capacity > sys.maxsize:
            raise OverflowError("total capacity exceeds the supported index range")
        end = start + total_capacity - 1
        if end > INT64_MAX:
            raise OverflowError(
                f"integer interval [{start}, {end}] is outside the int64 range"
            )

        object.__setattr__(self, "x", x)
        object.__setattr__(self, "y", y)
        object.__setattr__(self, "z", z)
        object.__setattr__(self, "start", start)
        object.__setattr__(self, "widths", widths)
        object.__setattr__(self, "row_offsets", tuple(offsets))
        object.__setattr__(self, "layer_capacity", layer_capacity)
        object.__setattr__(self, "total_capacity", total_capacity)

    @property
    def identity(self) -> tuple:
        """Deterministic, hashable identity for future cache/provenance use."""
        return (
            GEOMETRY_SCHEMA,
            DISCRETIZATION,
            COORDINATE_CONVENTION,
            self.x,
            self.y,
            self.z,
            self.start,
        )

    @property
    def integer_interval(self) -> tuple[int, int]:
        return self.start, self.start + self.total_capacity - 1

    def row_width(self, row) -> int:
        row = self._row(row)
        return self.widths[row]

    def _row(self, row) -> int:
        row = _integer(row, "row")
        if not 0 <= row < self.y:
            raise IndexError(f"row {row} is outside [0, {self.y})")
        return row

    def _logical(self, layer, row, column) -> tuple[int, int, int]:
        layer = _integer(layer, "layer")
        row = self._row(row)
        column = _integer(column, "column")
        if not 0 <= layer < self.z:
            raise IndexError(f"layer {layer} is outside [0, {self.z})")
        if not 0 <= column < self.widths[row]:
            raise IndexError(
                f"column {column} is outside [0, {self.widths[row]}) for row {row}"
            )
        return layer, row, column

    def logical_to_index(self, layer, row, column) -> int:
        layer, row, column = self._logical(layer, row, column)
        return layer * self.layer_capacity + self.row_offsets[row] + column

    def index_to_logical(self, index) -> tuple[int, int, int]:
        index = _integer(index, "index")
        if not 0 <= index < self.total_capacity:
            raise IndexError(f"index {index} is outside [0, {self.total_capacity})")
        layer, planar = divmod(index, self.layer_capacity)
        row = bisect_right(self.row_offsets, planar) - 1
        return layer, row, planar - self.row_offsets[row]

    def integer_at(self, layer, row, column) -> int:
        return self.start + self.logical_to_index(layer, row, column)

    def horizontal_u2(self, row, column) -> int:
        _layer, row, column = self._logical(0, row, column)
        return 2 * column - self.widths[row] + 1

    def iter_cells(self) -> Iterator[TriangularCell]:
        """Yield cells in deterministic compact order without a T-sized buffer."""
        for layer in range(self.z):
            layer_offset = layer * self.layer_capacity
            for row, width in enumerate(self.widths):
                row_offset = layer_offset + self.row_offsets[row]
                for column in range(width):
                    index = row_offset + column
                    yield TriangularCell(
                        layer=layer,
                        row=row,
                        column=column,
                        index=index,
                        integer=self.start + index,
                        u2=2 * column - width + 1,
                    )
