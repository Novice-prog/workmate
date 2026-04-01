import argparse
import os
from typing import List


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate reports from student CSV data"
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Path to CSV files",
    )

    parser.add_argument(
        "--report",
        required=True,
        help = "Report name (e.g. median-coffee)"
    )

    args = parser.parse_args()

    validate_file(args.files)

    return args

def validate_file(files: List[str]) -> None:
    for file in files:
        if not os.path.exists(file):
            raise FileNotFoundError(f"File not found: {file}")