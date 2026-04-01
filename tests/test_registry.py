import pytest

from app.reports.registry import get_report


def test_unknown_report():
    with pytest.raises(ValueError):
        get_report("unknown-report")

