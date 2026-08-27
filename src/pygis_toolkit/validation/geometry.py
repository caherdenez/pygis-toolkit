"""Geometry integrity checks."""

import geopandas as gpd

from pygis_toolkit.validation.models import ValidationResult


def check_invalid_geometries(
    gdf: gpd.GeoDataFrame, expected_type: str | None = None
) -> ValidationResult:
    """Detect missing, empty, invalid, and unexpectedly typed geometries."""
    issues: list[dict[str, object]] = []
    for index, geometry in gdf.geometry.items():
        descriptions: list[str] = []
        if geometry is None:
            descriptions.append("Geometry is missing")
        elif geometry.is_empty:
            descriptions.append("Geometry is empty")
        else:
            if not geometry.is_valid:
                descriptions.append("Geometry is invalid")
            if expected_type is not None and geometry.geom_type != expected_type:
                descriptions.append(
                    f"Expected {expected_type} geometry, found {geometry.geom_type}"
                )
        if descriptions:
            issues.append({"index": index, "description": "; ".join(descriptions)})

    return ValidationResult(
        check="Geometry validity",
        passed=not issues,
        issue_count=len(issues),
        issues=issues,
        total_count=len(gdf),
    )
