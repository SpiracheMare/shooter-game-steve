import json

with open("grades.json", "r") as file:
    grades = json.load(file)
    for student in grade:
        if student["grade"] == 10:
            print(student["name"])