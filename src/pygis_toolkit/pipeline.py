"""End-to-end geospatial validation pipeline."""

from collections.abc import Callable, Iterable
from pathlib import Path

import geopandas as gpd

from pygis_toolkit.readers import read_geojson, read_points, read_shapefile
from pygis_toolkit.readers.exceptions import ReaderError
from pygis_toolkit.report import Report, build_report
from pygis_toolkit.validation.coordinates import check_coordinate_ranges
from pygis_toolkit.validation.duplicates import check_duplicates
from pygis_toolkit.validation.geometry import check_invalid_geometries
from pygis_toolkit.validation.models import ValidationResult

Check = Callable[[gpd.GeoDataFrame], ValidationResult]


def _read(path: Path) -> gpd.GeoDataFrame:
    suffix = path.suffix.lower()
    if suffix in {".csv", ".xlsx"}:
        return read_points(path)
    if suffix == ".shp":
        return read_shapefile(path)
    if suffix in {".geojson", ".json"}:
        return read_geojson(path)
    raise ReaderError(
        f"Unsupported input format '{suffix}'; expected CSV, XLSX, SHP, or GeoJSON"
    )


def run_pipeline(path: str | Path, checks: Iterable[str] | None = None) -> Report:
    """Read an input file, run selected validations, and return a report."""
    gdf = _read(Path(path))
    selected = tuple(checks) if checks is not None else (
        "geometry",
        "coordinates",
        "duplicates",
    )
    available: dict[str, Check] = {
        "geometry": check_invalid_geometries,
        "coordinates": check_coordinate_ranges,
        "duplicates": check_duplicates,
    }
    unknown = sorted(set(selected) - available.keys())
    if unknown:
        raise ValueError(
            f"Unknown validation check(s): {', '.join(unknown)}. "
            f"Available checks: {', '.join(available)}"
        )

    coordinate_frame = gdf
    if gdf.crs is not None and not gdf.crs.is_geographic:
        coordinate_frame = gdf.to_crs(epsg=4326)

    results = [
        available[name](coordinate_frame if name == "coordinates" else gdf)
        for name in selected
    ]
    return build_report(results)
