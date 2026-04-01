from app.reports.median_coffee import MedianCoffeeReport


def test_median_coffee_report():
    data = [
        {"student": "Иван", "coffee_spent": 500},
        {"student": "Иван", "coffee_spent": 700},
        {"student": "Иван", "coffee_spent": 600},
        {"student": "Анна", "coffee_spent": 200},
        {"student": "Анна", "coffee_spent": 300},
    ]

    report = MedianCoffeeReport()
    result = report.generate(data)

    assert result == [
        {"student": "Иван", "median_coffee": 600},
        {"student": "Анна", "median_coffee": 250},
    ]

