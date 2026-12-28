import json

lead = {"name": "Sharma Coaching", "has_website": False}

with open("lead.json","w") as file:
    json.dump(lead,file)

with open("lead.json", "r") as file:
    saved = json.load(file)

print(saved["name"])
print(saved["has_website"])