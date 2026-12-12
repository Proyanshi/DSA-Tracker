from project import load_problems, save_problem, get_streak, weakest_topics
from datetime import date

def test_load_problems(tmp_path):
    path = tmp_path / "problems.csv"
    assert load_problems(path) == []
    path.write_text(
        "date,name,topic,difficulty\n"
        "2026-12-10,Two Sum,Arrays,Easy\n"
    )
    assert load_problems(path) == [
        {
            "date": "2026-12-10",
            "name": "Two Sum",
            "topic": "Arrays",
            "difficulty": "Easy"
        }
    ]
    
def test_save_problem(tmp_path):
    path = tmp_path / "problems.csv"
    save_problem("Two Sum", "Arrays", "Easy", path)
    problems = load_problems(path)
    
    assert len(problems) == 1
    assert problems[0]["name"] == "Two Sum"
    assert problems[0]["topic"] == "Arrays"
    assert problems[0]["difficulty"] == "Easy"
    assert problems[0]["date"] == str(date.today())
    
    save_problem("Binary Search", "Searching", "Medium", path)
    problems = load_problems(path)
    assert len(problems) == 2
    assert problems[1]["name"] == "Binary Search"
    
def test_get_streak():
    problems = [
        {"date": "2026-12-08"},
        {"date": "2026-12-09"},
        {"date": "2026-12-10"}
    ]
    
    assert get_streak(problems, date(2026, 12, 10)) == 3
    assert get_streak(problems, date(2026, 12, 11)) == 3
    assert get_streak(problems, date(2026, 12, 12)) == 0
    assert get_streak([], date(2026, 12, 10)) == 0
    assert get_streak([
        {"date": "2026-12-10"},
        {"date": "2026-12-10"}
    ], date(2026, 12, 10)) == 1
    
def test_weakest_topics():
    problems = [
        {"topic":"Arrays"},
        {"topic":"Arrays"},
        {"topic": "Arrays"},
        {"topic": "Sorting"},
        {"topic": "Sorting"},
        {"topic": "Graphs"}
    ]
    
    assert weakest_topics(problems) == [
        ("Graphs", 1),
        ("Sorting", 2),
        ("Arrays", 3)
    ]
    
    assert weakest_topics(problems, n=1) == [
        ("Graphs", 1)
    ]
    
    assert weakest_topics([]) == []