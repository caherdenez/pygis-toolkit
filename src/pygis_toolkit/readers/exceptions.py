"""Reader-specific exceptions exposed by the package."""


class ReaderError(ValueError):
    """Base exception for inputs that cannot be read."""


class PointTableReadError(ReaderError):
    """Raised when a CSV or Excel point table cannot be read."""


class ShapefileReadError(ReaderError):
    """Raised when a Shapefile cannot be read."""


class GeoJSONReadError(ReaderError):
    """Raised when a GeoJSON file cannot be read."""
