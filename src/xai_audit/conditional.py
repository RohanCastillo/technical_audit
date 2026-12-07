"""Inquiry 2: Accumulated Local Effects (ALE) estimator, adapted from the lecture code."""

import numpy as np
import vendor_api

features = ["AGEP", "COW", "SCHL", "MAR", "OCCP", "POBP", "RELP", "WKHP", "SEX", "RAC1P"]


def ale_curve(x_subset, grid, feat):
    """Accumulated Local Effects of `feat`, centered over the rows of `x_subset`.

    Returns the centered curve at the grid edges, shape (len(grid),).
    """
    K_eff = len(grid) - 1
    ale_diffs = np.zeros(K_eff)

    for k in range(K_eff):
        z_low = grid[k]
        z_high = grid[k + 1]

        # Isolate rows naturally residing in interval [z_low, z_high]
        mask = (x_subset[feat] >= z_low) & (x_subset[feat] <= z_high) if k == 0 else (x_subset[feat] > z_low) & (x_subset[feat] <= z_high)
        bin_pts = x_subset.loc[mask, features].copy()

        if len(bin_pts) > 0:
            pts_low = bin_pts.copy()
            pts_high = bin_pts.copy()

            pts_low[feat] = z_low
            pts_high[feat] = z_high

            diffs = vendor_api.predict_proba(pts_high)[:,1] - vendor_api.predict_proba(pts_low)[:,1]
            ale_diffs[k] = np.mean(diffs)

    ale_accum = np.zeros(len(grid))
    ale_accum[1:] = np.cumsum(ale_diffs)

    ale_sample_vals = np.interp(x_subset[feat], grid, ale_accum)
    return ale_accum - np.mean(ale_sample_vals)
