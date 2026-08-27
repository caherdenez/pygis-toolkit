"""Duplicate geometry checks."""

import geopandas as gpd

from pygis_toolkit.validation.models import ValidationResult


def check_duplicates(
    gdf: gpd.GeoDataFrame, tolerance: float = 0.0
) -> ValidationResult:
    """Detect exact or near-duplicate geometries.

    Tolerance uses the units of the GeoDataFrame's CRS.
    """
    if tolerance < 0:
        raise ValueError("tolerance must be greater than or equal to zero")

    valid = [
        (index, geometry)
        for index, geometry in gdf.geometry.items()
        if geometry is not None and not geometry.is_empty
    ]
    issues: list[dict[str, object]] = []
    for position, (index, geometry) in enumerate(valid):
        duplicate_of = next(
            (
                prior_index
                for prior_index, prior_geometry in valid[:position]
                if (
                    geometry.equals(prior_geometry)
                    if tolerance == 0
                    else geometry.distance(prior_geometry) <= tolerance
                )
            ),
            None,
        )
        if duplicate_of is not None:
            issues.append(
                {
                    "index": index,
                    "description": f"Geometry duplicates row {duplicate_of}",
                    "duplicate_of": duplicate_of,
                }
            )

    return ValidationResult(
        check="Duplicates",
        passed=not issues,
        issue_count=len(issues),
        issues=issues,
        total_count=len(gdf),
    )
