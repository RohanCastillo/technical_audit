"""Invariant tests for xai_audit.conditional.ale_curve. Run with: uv run pytest"""

import numpy as np
import pandas as pd
import pytest

from xai_audit.conditional import ale_curve, features

FEATURE = "WKHP"


@pytest.fixture(scope="module")
def sample():
    """First 500 audit rows, restricted to the model's features."""
    audit_data = pd.read_parquet("data/audit_sample.parquet")
    return audit_data[features].iloc[:500]


@pytest.fixture(scope="module")
def grid(sample):
    """Quantile edges of WKHP, built the same way as in the report."""
    return np.unique(np.percentile(sample[FEATURE], np.linspace(0, 100, 21)))


def test_output_has_one_value_per_grid_edge(sample, grid):
    curve = ale_curve(sample, grid, FEATURE)
    assert curve.shape == grid.shape


def test_curve_is_centered_over_population(sample, grid):
    curve = ale_curve(sample, grid, FEATURE)
    weighted_mean = np.interp(sample[FEATURE], grid, curve).mean()
    assert np.isclose(weighted_mean, 0.0, atol=1e-12)


def test_empty_interval_gives_flat_segment(sample, grid):
    # Nobody works more than the largest edge, so the added interval is empty and its local effect is 0.
    grid_with_empty_interval = np.append(grid, grid[-1] + 1)
    curve = ale_curve(sample, grid_with_empty_interval, FEATURE)
    assert np.isclose(curve[-1], curve[-2])
