"""Tests for the reusable engineering data tools."""

import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import pytest

matplotlib.use("Agg")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.eng_utils import (  # noqa: E402
    compute_area_under_curve,
    find_peak_value,
    fit_linear_region,
    load_dataset,
    save_engineering_plot,
)


def test_load_csv_and_excel(tmp_path):
    data = pd.DataFrame({"input": [1, 2], "response": [3.5, 4.5]})
    for extension in ("csv", "xlsx"):
        path = tmp_path / f"data.{extension}"
        if extension == "csv":
            data.to_csv(path, index=False)
        else:
            data.to_excel(path, index=False)
        pd.testing.assert_frame_equal(load_dataset(path), data)
    with pytest.raises(ValueError, match="dataset"):
        load_dataset(tmp_path / "data.txt")


def test_linear_fit_uses_inclusive_region():
    slope, intercept = fit_linear_region([0, 1, 2, 3], [99, 3, 5, 99], 1, 2)
    assert slope == pytest.approx(2)
    assert intercept == pytest.approx(1)


@pytest.mark.parametrize(
    "x,y,lower,upper",
    [([1], [2], None, None), ([1, 1], [2, 3], None, None),
     ([1, 2], [2, 3], 3, 1), ([1, 2], [2, 3], np.nan, None)],
)
def test_linear_fit_rejects_invalid_regions(x, y, lower, upper):
    with pytest.raises(ValueError):
        fit_linear_region(x, y, lower, upper)


def test_area_and_peak_threshold():
    assert compute_area_under_curve([0, 1, 2], [0, 2, 0]) == pytest.approx(2)
    assert compute_area_under_curve([2, 1, 0], [0, 2, 0]) == pytest.approx(-2)
    assert find_peak_value([0, 1, 2], [0, 2, 2]) == (1, 2)
    assert find_peak_value([0, 1], [0, 2], threshold=2) == (1, 2)
    assert find_peak_value([0, 1], [0, 2], threshold=3) is None


@pytest.mark.parametrize(
    "x,y", [([], []), ([1], [1, 2]), ([1, np.nan], [1, 2]), ([[1]], [[2]])]
)
def test_invalid_paired_data(x, y):
    for function in (fit_linear_region, compute_area_under_curve, find_peak_value):
        with pytest.raises(ValueError):
            function(x, y)


def test_plot_creates_png_and_rejects_directory_in_filename(tmp_path):
    path = save_engineering_plot(
        [0, 1], [1, 2], "Input (mm)", "Response (N)", "Example",
        output_dir=tmp_path / "plots",
    )
    assert path.is_file()
    assert path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    with pytest.raises(ValueError):
        save_engineering_plot([0], [0], "x", "y", "title", "../plot.png")
