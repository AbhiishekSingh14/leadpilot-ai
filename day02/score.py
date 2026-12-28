budget = int(input("Budget in lakh:"))
loan = input("Money arranged(own funds or loan)?(yes/no): ").strip().lower()
months = int(input("Buying within how many months? "))
visit = input("Agreed to a site visit? (yes/no):").strip().lower()

score = 0

if budget >= 50:
    score = score +25
else:
    score = score + 10


if loan == "yes":
    score = score +20

if months <= 1:
    score = score + 30
elif months <= 3:
    score = score + 20
else:
    score = score + 5


if visit == "yes":
    score = score + 25

print("Lead Score:", score)    