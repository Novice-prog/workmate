import subprocess
import sys


def test_nonexistent_file():
    result = subprocess.run(
        [
            sys.executable,
            "main.py",
            "--files",
            "not_exists.csv",
            "--report",
            "median-coffee",
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode != 0
    assert "Error:" in result.stdout
    assert "File not found" in result.stdout

