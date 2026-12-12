import csv
import sys
from datetime import date, timedelta

FILE = "problems.csv"
FIELDS = ["date", "name", "topic", "difficulty"]

def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("add", "stats"):
        sys.exit("Invalid Input")
        
    if sys.argv[1] == "add":
        name = input("Problem name: ").strip()
        topic = input("Topic: ").strip().title()
        difficulty = input ("Difficulty: ").strip().title()
        
        save_problem(name, topic, difficulty)
        print("Problem saved successfully!")
        
    elif sys.argv[1] == "stats":
        problems = load_problems()
        
        print(f"Current streak: {get_streak(problems)} days")
        print("Weakest topics: ")
        
        for topic, count in weakest_topics(problems):
            print(f"{topic}: {count} problems")
            
def load_problems(path=FILE):
    try:
        with open(path, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)
    
    except FileNotFoundError:
        return[]
    
def save_problem(name, topic, difficulty, path=FILE):
    try:
        with open(path, "r") as file:
            file_exists = bool(file.read(1))
            
    except FileNotFoundError:
        file_exists = False

    with open(path, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        
        if not file_exists:
            writer.writeheader()
            
        writer.writerow({
            "date" : str(date.today()),
            "name" : name,
            "topic" : topic,
            "difficulty" : difficulty
        })
        
def get_streak(problems, today=None):
    today = today or date.today()
    
    dates = {date.fromisoformat(p["date"]) for p in problems}
    
    if today not in dates:
        today -= timedelta(days=1)
        
    streak = 0
    
    while today in dates:
        streak += 1
        today -= timedelta(days=1)
        
    return streak

def weakest_topics(problems, n=3):
    counts = {}
    
    for problem in problems:
        topic = problem["topic"]
        counts[topic] = counts.get(topic, 0) + 1
        
    return sorted(counts.items(), key=lambda x: x[1])[:n]

if __name__ == "__main__":
    main()
    
    