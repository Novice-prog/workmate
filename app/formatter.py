from typing import List, Dict

from tabulate import tabulate


def format_tabulate(data: List[Dict]) -> str:
    if not data:
        return "No data"

    headers = data[0].keys()
    rows = [row.values() for row in data]

    return tabulate(rows, headers=headers, tablefmt="grid")

