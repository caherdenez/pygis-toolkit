from pathlib import Path

import geopandas as gpd
import pandas as pd
import pytest
from shapely.geometry import Point

from pygis_toolkit.readers import (
    GeoJSONReadError,
    PointTableReadError,
    ShapefileReadError,
    read_geojson,
    read_points,
    read_shapefile,
)


def test_read_points_csv(tmp_path: Path) -> None:
    source = tmp_path / "points.csv"
    pd.DataFrame({"lat": [4.7], "lon": [-74.1], "name": ["Hub"]}).to_csv(
        source, index=False
    )

    result = read_points(source)

    assert result.crs.to_epsg() == 4326
    assert result.geometry.iloc[0].equals(Point(-74.1, 4.7))


def test_read_points_excel_with_custom_columns(tmp_path: Path) -> None:
    source = tmp_path / "points.xlsx"
    pd.DataFrame({"latitude": [4.7], "longitude": [-74.1]}).to_excel(
        source, index=False
    )

    result = read_points(source, lat_col="latitude", lon_col="longitude")

    assert len(result) == 1


def test_read_points_reports_missing_columns(tmp_path: Path) -> None:
    source = tmp_path / "points.csv"
    pd.DataFrame({"x": [1]}).to_csv(source, index=False)

    with pytest.raises(PointTableReadError, match="missing coordinate column"):
        read_points(source)


def test_read_points_rejects_unsupported_extension(tmp_path: Path) -> None:
    with pytest.raises(PointTableReadError, match="Unsupported"):
        read_points(tmp_path / "points.txt")


def test_read_geojson_demo() -> None:
    result = read_geojson(Path("examples/demo_dataset.geojson"))

    assert len(result) == 4
    assert result.crs is not None


def test_read_geojson_reports_missing_file(tmp_path: Path) -> None:
    with pytest.raises(GeoJSONReadError, match="does not exist"):
        read_geojson(tmp_path / "missing.geojson")


def test_read_shapefile(tmp_path: Path) -> None:
    source = tmp_path / "points.shp"
    gpd.GeoDataFrame(geometry=[Point(0, 0)], crs="EPSG:4326").to_file(source)

    result = read_shapefile(source)

    assert len(result) == 1


def test_read_shapefile_reports_missing_sidecars(tmp_path: Path) -> None:
    source = tmp_path / "incomplete.shp"
    source.touch()

    with pytest.raises(ShapefileReadError, match="incomplete"):
        read_shapefile(source)
