"""Coordinate reference system utilities."""

import warnings

import geopandas as gpd
from pyproj import CRS


def detect_crs(gdf: gpd.GeoDataFrame) -> CRS | None:
    """Return the GeoDataFrame CRS, warning when it is unknown."""
    if gdf.crs is None:
        warnings.warn(
            "GeoDataFrame has no CRS; the source may be missing projection metadata",
            UserWarning,
            stacklevel=2,
        )
        return None
    return CRS.from_user_input(gdf.crs)


def reproject(gdf: gpd.GeoDataFrame, target_epsg: int) -> gpd.GeoDataFrame:
    """Return a copy reprojected to the requested EPSG code."""
    if detect_crs(gdf) is None:
        raise ValueError("Cannot reproject a GeoDataFrame with an unknown CRS")
    try:
        target = CRS.from_epsg(target_epsg)
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Invalid target EPSG code: {target_epsg}") from exc
    return gdf.to_crs(target)
