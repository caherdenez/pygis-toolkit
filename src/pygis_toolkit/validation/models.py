"""Shared result model for all validation checks."""

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class ValidationResult:
    """Serializable outcome from one validation check."""

    check: str
    passed: bool
    issue_count: int
    issues: list[dict[str, Any]] = field(default_factory=list)
    total_count: int = 0

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-compatible dictionary."""
        return asdict(self)
