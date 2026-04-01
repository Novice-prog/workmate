from app.formatter import format_tabulate


def test_empty_data():
    result = format_tabulate([])

    assert result == "No data"



def test_table_format():
    data = [
        {"student": "Иван", "median_coffee": 600},
    ]

    table = format_tabulate(data)

    assert "student" in table
    assert "median_coffee" in table
    assert "Иван" in table
    assert "600" in table



