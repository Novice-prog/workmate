import tempfile

from app.reader import read_file


def test_read_file():
    content = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
Иван,2024-01-01,500,4.5,10,ok,math"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as f:
        f.write(content)
        f.flush()

        data = read_file(f.name)

    assert data == [
        {
            "student": "Иван",
            "date": "2024-01-01",
            "coffee_spent": 500,
            "sleep_hours": 4.5,
            "study_hours": 10,
            "mood": "ok",
            "exam": "math",
        }
    ]

