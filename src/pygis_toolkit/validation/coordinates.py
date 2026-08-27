"""Coordinate range and completeness checks."""

import geopandas as gpd
import numpy as np
from shapely import get_coordinates

from pygis_toolkit.validation.models import ValidationResult


def check_coordinate_ranges(gdf: gpd.GeoDataFrame) -> ValidationResult:
    """Detect missing, non-finite, or out-of-range WGS84 coordinates."""
    issues: list[dict[str, object]] = []
    for index, geometry in gdf.geometry.items():
        if geometry is None or geometry.is_empty:
            issues.append({"index": index, "description": "Coordinates are missing"})
            continue

        coordinates = get_coordinates(geometry)
        if coordinates.size == 0 or not np.isfinite(coordinates).all():
            issues.append(
                {"index": index, "description": "Coordinates contain null or NaN values"}
            )
            continue

        longitude = coordinates[:, 0]
        latitude = coordinates[:, 1]
        if ((longitude < -180) | (longitude > 180)).any() or (
            (latitude < -90) | (latitude > 90)
        ).any():
            issues.append(
                {"index": index, "description": "Coordinates are outside WGS84 ranges"}
            )

    return ValidationResult(
        check="Coordinate ranges",
        passed=not issues,
        issue_count=len(issues),
        issues=issues,
        total_count=len(gdf),
    )
