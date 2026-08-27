import geopandas as gpd
from shapely.geometry import LineString, Point

from pygis_toolkit.validation.coordinates import check_coordinate_ranges


def test_coordinates_in_range_pass() -> None:
    result = check_coordinate_ranges(
        gpd.GeoDataFrame(geometry=[Point(-74, 4), LineString([(0, 0), (1, 1)])])
    )

    assert result.passed


def test_out_of_range_coordinates_are_reported() -> None:
    result = check_coordinate_ranges(gpd.GeoDataFrame(geometry=[Point(181, 91)]))

    assert result.issue_count == 1
    assert "outside" in result.issues[0]["description"]


def test_missing_coordinates_are_reported() -> None:
    result = check_coordinate_ranges(gpd.GeoDataFrame(geometry=[None, Point()]))

    assert result.issue_count == 2
