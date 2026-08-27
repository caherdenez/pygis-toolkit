import geopandas as gpd
from shapely.geometry import LineString, Point, Polygon

from pygis_toolkit.validation.geometry import check_invalid_geometries


def test_valid_geometries_pass() -> None:
    gdf = gpd.GeoDataFrame(geometry=[Point(0, 0), Point(1, 1)])

    result = check_invalid_geometries(gdf, expected_type="Point")

    assert result.passed
    assert result.issue_count == 0


def test_missing_empty_and_wrong_type_are_reported() -> None:
    gdf = gpd.GeoDataFrame(geometry=[None, Point(), LineString([(0, 0), (1, 1)])])

    result = check_invalid_geometries(gdf, expected_type="Point")

    assert not result.passed
    assert result.issue_count == 3


def test_self_intersecting_polygon_is_invalid() -> None:
    bowtie = Polygon([(0, 0), (1, 1), (1, 0), (0, 1), (0, 0)])

    result = check_invalid_geometries(gpd.GeoDataFrame(geometry=[bowtie]))

    assert result.issue_count == 1
    assert "invalid" in result.issues[0]["description"]
