"""Reusable tools for introductory engineering data analysis."""

from pathlib import Path
from typing import Optional, Tuple, Union

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from numpy.typing import ArrayLike
from scipy.integrate import trapezoid


PathLike = Union[str, Path]


def load_dataset(path: PathLike) -> pd.DataFrame:
    """Load a CSV or Excel file into a pandas DataFrame.

    Excel files use their first worksheet by default. File errors and parsing
    errors are reported by pandas so students can diagnose their input data.
    """
    path = Path(path)
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    if path.suffix.lower() in {".xlsx", ".xlsm"}:
        return pd.read_excel(path, engine="openpyxl")
    raise ValueError("Use a .csv, .xlsx, or .xlsm dataset.")


def _paired_values(x: ArrayLike, y: ArrayLike) -> Tuple[np.ndarray, np.ndarray]:
    """Convert paired values to finite, one-dimensional numeric arrays."""
    x_values = np.asarray(x, dtype=float)
    y_values = np.asarray(y, dtype=float)
    if x_values.ndim != 1 or y_values.ndim != 1:
        raise ValueError("x and y must be one-dimensional.")
    if len(x_values) != len(y_values) or len(x_values) == 0:
        raise ValueError("x and y must have the same nonzero length.")
    if not np.all(np.isfinite(x_values)) or not np.all(np.isfinite(y_values)):
        raise ValueError("x and y must contain only finite numbers.")
    return x_values, y_values


def fit_linear_region(
    x: ArrayLike,
    y: ArrayLike,
    x_min: Optional[float] = None,
    x_max: Optional[float] = None,
) -> Tuple[float, float]:
    """Return slope and intercept of a least-squares fit within x bounds.

    Bounds are inclusive; omit either bound to use all data on that side.
    At least two selected points with distinct x values are required.
    """
    x_values, y_values = _paired_values(x, y)
    if x_min is not None and not np.isfinite(x_min):
        raise ValueError("x_min must be finite.")
    if x_max is not None and not np.isfinite(x_max):
        raise ValueError("x_max must be finite.")
    if x_min is not None and x_max is not None and x_min > x_max:
        raise ValueError("x_min must not exceed x_max.")
    mask = np.ones(len(x_values), dtype=bool)
    if x_min is not None:
        mask &= x_values >= x_min
    if x_max is not None:
        mask &= x_values <= x_max
    selected_x, selected_y = x_values[mask], y_values[mask]
    if len(selected_x) < 2 or np.unique(selected_x).size < 2:
        raise ValueError("The selected region needs two distinct x values.")
    slope, intercept = np.polyfit(selected_x, selected_y, 1)
    return float(slope), float(intercept)


def compute_area_under_curve(x: ArrayLike, y: ArrayLike) -> float:
    """Integrate y with respect to x using the trapezoidal rule.

    Points are integrated in their supplied order, so descending x gives a
    signed negative area. At least two points are required.
    """
    x_values, y_values = _paired_values(x, y)
    if len(x_values) < 2:
        raise ValueError("At least two points are needed for integration.")
    return float(trapezoid(y_values, x=x_values))


def find_peak_value(
    x: ArrayLike, y: ArrayLike, threshold: Optional[float] = None
) -> Optional[Tuple[float, float]]:
    """Return (x, y) at the first maximum, or None if below threshold.

    If a threshold is supplied, the maximum must meet or exceed it.
    """
    x_values, y_values = _paired_values(x, y)
    if threshold is not None and not np.isfinite(threshold):
        raise ValueError("threshold must be finite.")
    index = int(np.argmax(y_values))
    if threshold is not None and y_values[index] < threshold:
        return None
    return float(x_values[index]), float(y_values[index])


def save_engineering_plot(
    x: ArrayLike,
    y: ArrayLike,
    x_label: str,
    y_label: str,
    title: str,
    filename: str = "engineering_plot.png",
    output_dir: PathLike = "outputs",
) -> Path:
    """Save a labeled, gridded PNG plot and return its path.

    Include units in labels where applicable, for example ``Force (N)``.
    The output directory is created if needed; filename must be a PNG name.
    """
    x_values, y_values = _paired_values(x, y)
    if Path(filename).name != filename or Path(filename).suffix.lower() != ".png":
        raise ValueError("filename must be a PNG filename without directories.")
    output_path = Path(output_dir) / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots()
    try:
        ax.plot(x_values, y_values, marker="o")
        ax.set(xlabel=x_label, ylabel=y_label, title=title)
        ax.grid(True)
        fig.tight_layout()
        fig.savefig(output_path, dpi=150)
    finally:
        plt.close(fig)
    return output_path
