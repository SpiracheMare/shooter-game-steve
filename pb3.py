import json
with open("empl.json", "r") as file:
    empl = json.load(file)
    for name ,info in empl.items():
        if info['department'] == 'IT':
            print(name)


with open("results.json", "w") as file:
    json.dump(empl, file, sort_keys=True)