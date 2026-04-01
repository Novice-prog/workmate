from typing import List, Dict
import csv

def read_files(files: List[str]) -> List[Dict]:
    all_data = []

    for file in files:
        data = read_file(file)
        all_data.extend(data)

    return all_data

def read_file(file: str) -> List[Dict]:
    results = []

    with open(file, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            parsed_row = parse_row(row)
            results.append(parsed_row)

    return results

def parse_row(row: Dict) -> Dict:
    return {
        "student": row["student"],
        "date": row["date"],
        "coffee_spent": int(row["coffee_spent"]),
        "sleep_hours": float(row["sleep_hours"]),
        "study_hours": int(row["study_hours"]),
        "mood": row["mood"],
        "exam": row["exam"],
    }