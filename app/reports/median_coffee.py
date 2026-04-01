from collections import defaultdict
from statistics import median
from typing import List, Dict

from app.reports.base import BaseReport


class MedianCoffeeReport(BaseReport):
    def generate(self, data: List[Dict]) -> List[Dict]:
        grouped = defaultdict(list)

        for row in data:
            student = row["student"]
            grouped[student].append(row["coffee_spent"])

        result = []

        for student, values in grouped.items():
            result.append(
                {
                   "student": student,
                    "median_coffee": median(values)
                }
            )

        result.sort(key = lambda x: x["median_coffee"], reverse=True)

        return result