"""Layer access, XY accumulation, and approved XZ sections for triangles."""

from dataclasses import dataclass
import operator

import numpy as np

from memory_policy import MemoryEstimate, require_memory
from triangular_geometry import TriangularCell, TriangularGeometry
from triangular_mapping import (
    SUPPORTED_ARITHMETIC_MODES,
    TriangularClassification,
    TriangularLinearMapping,
    classify_triangular,
)


ACCUMULATION_STRATEGIES = ("streaming", "blocked", "integral")


def _integer(value, name: str) -> int:
    if isinstance(value, bool):
        raise TypeError(f"{name} must be an integer, not bool")
    try:
        return int(operator.index(value))
    except TypeError as exc:
        raise TypeError(f"{name} must be an integer") from exc


@dataclass(frozen=True, slots=True)
class TriangularLayerView:
    mapping: TriangularLinearMapping
    layer: int

    @property
    def integer_interval(self) -> tuple[int, int]:
        n = self.mapping.geometry.layer_capacity
        start = self.mapping.geometry.start + self.layer * n
        return start, start + n - 1

    def integers(self) -> np.ndarray:
        return self.mapping.layer_integers(self.layer)

    def iter_cells(self):
        geometry = self.mapping.geometry
        base = self.layer * geometry.layer_capacity
        for row, width in enumerate(geometry.widths):
            row_base = base + geometry.row_offsets[row]
            for column in range(width):
                index = row_base + column
                yield TriangularCell(
                    self.layer, row, column, index,
                    geometry.start + index, 2 * column - width + 1,
                )


@dataclass(frozen=True, slots=True)
class TriangularAccumulation:
    mode: str
    parameter: int
    strategy: str
    layer_start: int
    layer_stop: int
    hits: np.ndarray
    frequencies: np.ndarray
    layer_counts: np.ndarray
    row_counts: np.ndarray
    row_densities: np.ndarray
    total_selected: int
    global_density: float

    @property
    def layer_count(self) -> int:
        return self.layer_stop - self.layer_start


@dataclass(frozen=True, slots=True)
class TriangularXZSection:
    row: int
    mode: str
    parameter: int
    numbers: np.ndarray
    selected: np.ndarray
    scalar_values: np.ndarray | None
    valid_mask: np.ndarray
    columns: np.ndarray
    u2: np.ndarray
    total_selected: int
    density: float


@dataclass(frozen=True, slots=True)
class TriangularCanvas:
    values: np.ndarray
    valid_mask: np.ndarray


class TriangularLayers:
    """Operations that preserve compact planar identity across identical layers."""

    def __init__(self, mapping: TriangularLinearMapping):
        if not isinstance(mapping, TriangularLinearMapping):
            raise TypeError("mapping must be a TriangularLinearMapping")
        self.mapping = mapping

    @property
    def geometry(self) -> TriangularGeometry:
        return self.mapping.geometry

    def _layer(self, layer) -> int:
        layer = _integer(layer, "layer")
        if not 0 <= layer < self.geometry.z:
            raise IndexError(f"layer {layer} is outside [0, {self.geometry.z})")
        return layer

    def layer(self, layer) -> TriangularLayerView:
        return TriangularLayerView(self.mapping, self._layer(layer))

    def iter_layers(self):
        for layer in range(self.geometry.z):
            yield TriangularLayerView(self.mapping, layer)

    def classify_layer(self, layer, mode="Primes", parameter=2) -> TriangularClassification:
        layer = self._layer(layer)
        geometry = TriangularGeometry(
            self.geometry.x,
            self.geometry.y,
            1,
            self.geometry.start + layer * self.geometry.layer_capacity,
        )
        return classify_triangular(TriangularLinearMapping(geometry), mode, parameter)

    def _layer_range(self, layer_start, layer_stop) -> tuple[int, int]:
        start = _integer(layer_start, "layer_start")
        stop = self.geometry.z if layer_stop is None else _integer(layer_stop, "layer_stop")
        if not 0 <= start < stop <= self.geometry.z:
            raise IndexError(
                f"layer range [{start}, {stop}) is outside [0, {self.geometry.z})"
            )
        return start, stop

    def accumulate_xy(
        self,
        mode="Primes",
        parameter=2,
        *,
        strategy="streaming",
        block_layers=1,
        layer_start=0,
        layer_stop=None,
    ) -> TriangularAccumulation:
        if mode not in SUPPORTED_ARITHMETIC_MODES:
            raise ValueError(f"unsupported triangular arithmetic mode: {mode}")
        if strategy not in ACCUMULATION_STRATEGIES:
            raise ValueError(f"unsupported accumulation strategy: {strategy}")
        start, stop = self._layer_range(layer_start, layer_stop)
        count = stop - start
        block_layers = _integer(block_layers, "block_layers")
        if block_layers < 1:
            raise ValueError("block_layers must be positive")
        n = self.geometry.layer_capacity
        y = self.geometry.y
        require_memory(MemoryEstimate(
            "triangular XY accumulation outputs",
            persistent=n * 16 + count * 8 + y * 16,
            temporary=n * 8,
            components={"hits and frequencies": n * 16,
                        "layer counts": count * 8, "row summaries": y * 16},
        ))
        hits = np.zeros(n, dtype=np.int64)
        layer_counts = np.zeros(count, dtype=np.int64)

        if strategy == "integral":
            sub_geometry = TriangularGeometry(
                self.geometry.x, self.geometry.y, count,
                self.geometry.start + start * n,
            )
            selected = classify_triangular(
                TriangularLinearMapping(sub_geometry), mode, parameter
            ).selected
            hits[:] = selected.sum(axis=0, dtype=np.int64)
            layer_counts[:] = selected.sum(axis=1, dtype=np.int64)
        else:
            step = 1 if strategy == "streaming" else block_layers
            for block_start in range(start, stop, step):
                block_stop = min(stop, block_start + step)
                block_geometry = TriangularGeometry(
                    self.geometry.x, self.geometry.y, block_stop - block_start,
                    self.geometry.start + block_start * n,
                )
                selected = classify_triangular(
                    TriangularLinearMapping(block_geometry), mode, parameter
                ).selected
                hits += selected.sum(axis=0, dtype=np.int64)
                first = block_start - start
                layer_counts[first:first + selected.shape[0]] = selected.sum(
                    axis=1, dtype=np.int64
                )

        frequencies = hits.astype(np.float64) / count
        row_counts = np.fromiter(
            (hits[self.geometry.row_offsets[row]:self.geometry.row_offsets[row + 1]].sum()
             for row in range(y)),
            dtype=np.int64,
            count=y,
        )
        row_densities = row_counts.astype(np.float64) / (
            count * np.asarray(self.geometry.widths, dtype=np.float64)
        )
        total_selected = int(hits.sum())
        return TriangularAccumulation(
            mode, int(parameter), strategy, start, stop, hits, frequencies,
            layer_counts, row_counts, row_densities, total_selected,
            total_selected / (count * n),
        )

    def xz_section(self, row, mode="Primes", parameter=2) -> TriangularXZSection:
        row = _integer(row, "row")
        if not 0 <= row < self.geometry.y:
            raise IndexError(f"row {row} is outside [0, {self.geometry.y})")
        width = self.geometry.widths[row]
        z = self.geometry.z
        require_memory(MemoryEstimate(
            "triangular XZ section",
            persistent=z * width * 18 + width * 16,
            temporary=max(self.geometry.layer_capacity * 25, width * 8),
            components={"numbers selection scalar and mask": z * width * 18,
                        "coordinates": width * 16,
                        "one classified layer": self.geometry.layer_capacity * 25,
                        "coordinate expression temporary": width * 8},
        ))
        numbers = np.empty((z, width), dtype=np.int64)
        selected = np.empty((z, width), dtype=bool)
        scalar_values = None
        scalar_present = None
        begin = self.geometry.row_offsets[row]
        end = self.geometry.row_offsets[row + 1]
        for layer in range(z):
            classified = self.classify_layer(layer, mode, parameter)
            numbers[layer] = classified.numbers[0, begin:end]
            selected[layer] = classified.selected[0, begin:end]
            present = classified.scalar_values is not None
            if scalar_present is None:
                scalar_present = present
                if present:
                    scalar_values = np.empty((z, width), dtype=np.float64)
            elif scalar_present != present:
                raise AssertionError("scalar field presence changed between layers")
            if present:
                # Assignment copies just this row; no view retains the layer.
                scalar_values[layer] = classified.scalar_values[0, begin:end]
            del classified
        columns = np.arange(width, dtype=np.int64)
        u2 = 2 * columns - width + 1
        total = int(selected.sum())
        return TriangularXZSection(
            row, mode, int(parameter), numbers, selected, scalar_values,
            np.ones((z, width), dtype=bool), columns, u2, total,
            total / (z * width),
        )

    def yz_section(self, *_args, **_kwargs):
        raise NotImplementedError(
            "triangular YZ sections are not approved; no rectangular fallback is available"
        )

    def to_canvas(self, compact_values, *, fill_value=0) -> TriangularCanvas:
        values = np.asarray(compact_values)
        n = self.geometry.layer_capacity
        if values.ndim < 1 or values.shape[-1] != n:
            raise ValueError(f"compact_values must end with the planar capacity {n}")
        canvas_shape = values.shape[:-1] + (self.geometry.y, self.geometry.x)
        cells = int(np.prod(canvas_shape, dtype=object))
        require_memory(MemoryEstimate(
            "triangular masked canvas",
            persistent=cells * (values.dtype.itemsize + 1),
            components={"canvas values and mask": cells * (values.dtype.itemsize + 1)},
        ))
        canvas = np.full(canvas_shape, fill_value, dtype=values.dtype)
        mask = np.zeros(canvas_shape, dtype=bool)
        for row, width in enumerate(self.geometry.widths):
            planar = slice(self.geometry.row_offsets[row], self.geometry.row_offsets[row + 1])
            columns = np.arange(width) + (self.geometry.x - width) // 2
            canvas[..., row, columns] = values[..., planar]
            mask[..., row, columns] = True
        return TriangularCanvas(canvas, mask)
