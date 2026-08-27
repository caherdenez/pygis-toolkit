"""Read ESRI Shapefiles."""

from pathlib import Path

import geopandas as gpd

from pygis_toolkit.readers.exceptions import ShapefileReadError


def read_shapefile(path: str | Path) -> gpd.GeoDataFrame:
    """Read a Shapefile after checking its required sidecar files."""
    source = Path(path)
    if source.suffix.lower() != ".shp":
        raise ShapefileReadError(f"Expected a .shp file, got '{source.suffix}'")

    missing = [
        str(source.with_suffix(suffix))
        for suffix in (".shp", ".dbf", ".shx")
        if not source.with_suffix(suffix).is_file()
    ]
    if missing:
        raise ShapefileReadError(
            f"Shapefile '{source}' is incomplete; missing required file(s): {', '.join(missing)}"
        )

    try:
        return gpd.read_file(source)
    except Exception as exc:
        raise ShapefileReadError(f"Could not read Shapefile '{source}': {exc}") from exc
