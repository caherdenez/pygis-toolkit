"""Read tabular latitude/longitude data as point geometries."""

from pathlib import Path

import geopandas as gpd
import pandas as pd

from pygis_toolkit.readers.exceptions import PointTableReadError


def read_points(
    path: str | Path, lat_col: str = "lat", lon_col: str = "lon"
) -> gpd.GeoDataFrame:
    """Read a CSV or XLSX file and create WGS84 point geometries."""
    source = Path(path)
    if source.suffix.lower() not in {".csv", ".xlsx"}:
        raise PointTableReadError(
            f"Unsupported point-table format '{source.suffix}'; expected .csv or .xlsx"
        )

    try:
        frame = pd.read_csv(source) if source.suffix.lower() == ".csv" else pd.read_excel(source)
    except (OSError, ValueError, ImportError) as exc:
        raise PointTableReadError(f"Could not read point table '{source}': {exc}") from exc

    missing = [column for column in (lat_col, lon_col) if column not in frame.columns]
    if missing:
        raise PointTableReadError(
            f"Point table '{source}' is missing coordinate column(s): {', '.join(missing)}"
        )

    latitude = pd.to_numeric(frame[lat_col], errors="coerce")
    longitude = pd.to_numeric(frame[lon_col], errors="coerce")
    frame = frame.copy()
    frame[lat_col] = latitude
    frame[lon_col] = longitude
    geometry = gpd.points_from_xy(longitude, latitude)
    return gpd.GeoDataFrame(frame, geometry=geometry, crs="EPSG:4326")
