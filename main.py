import sys
from app.cli import parse_args
from app.formatter import format_tabulate
from app.reader import read_files
from app.reports.registry import get_report


def main():
    try:
        args = parse_args()

        data = read_files(args.files)

        report = get_report(args.report)

        result = report.generate(data)

        print(format_tabulate(result))

    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()