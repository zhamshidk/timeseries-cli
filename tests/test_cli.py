
import pytest
from unittest.mock import patch

from main import main


@pytest.mark.parametrize("value", ["nan", "inf", "-inf"])
def test_min_value_rejects_non_finite_numbers(value):
    with patch("sys.argv", [
        "main.py",
        "--input", "data/timeseries.json",
        "--mode", "process",
        "--min-value", value
    ]):
        with pytest.raises(SystemExit) as error:
            main()

    assert error.value.code == 2


def test_min_value_accepts_finite_number():
    with patch("sys.argv", [
        "main.py",
        "--input", "data/timeseries.json",
        "--mode", "process",
        "--min-value", "21"
    ]):
        assert main() == 0


def test_window_rejects_zero():
    with patch("sys.argv", [
        "main.py",
        "--input", "data/timeseries.json",
        "--window", "0"
    ]):
        with pytest.raises(SystemExit) as error:
            main()

    assert error.value.code == 2
