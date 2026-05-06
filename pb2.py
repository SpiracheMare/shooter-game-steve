import json

with open("notes.json") as file:
    notes = json.load(file)
    print(notes["tags"])
    notes["tags"]. append("waterlemon")
    notes["author"] = "Stefan         "
