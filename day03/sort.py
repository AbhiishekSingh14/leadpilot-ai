import csv

with open("day03/my_leads.csv", "r", encoding="utf-8") as file:
    leads = list(csv.DictReader(file))

def get_score(lead):
    return int(lead["score"])

leads.sort(key=get_score, reverse=True)

for lead in leads:
    print(lead["name"], lead["score"], lead["phone"], lead["area"])