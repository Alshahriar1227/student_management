import json 
file="students.json"

def fetch_students():
    try:
        with open(file, 'r') as f:
            students = json.load(f)
    except FileNotFoundError:
        students = []
    return students

def save_students(students):
    with open(file, 'w') as f:
        json.dump(students, f)