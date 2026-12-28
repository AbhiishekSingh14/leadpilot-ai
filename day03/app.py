import csv

name = input("Buyer name:")
phone = input("Phone number: ").strip()
area = input("Preferred area: ").strip()
budget = int(input("Budget in lakh:"))
money = input("Money arranged? (yes/no):").strip().lower()

months = int(input("Buying within how many months?: "))
visit = input("Agreed to a site visit? (yes/no):").strip().lower()


#print(name, budget, money, months, visit)

score = 0

if budget >= 50:
    score = score + 25
else:
    score =score + 10

if money == "yes":
    score = score + 20

if months <= 1:
    score = score +30

elif months <= 3:
    score = score + 20

else:
    score = score + 5

if visit == "yes":
    score = score + 25


print("Score:", score)


with open("day03/my_leads.csv","a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([name, budget, money, months, visit, score, phone, area])


print("Saved!")
