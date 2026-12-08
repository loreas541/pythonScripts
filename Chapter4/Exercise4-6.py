from random import choice

bloodtype = ["A", "B", "AB", "O"]
rhesus = ["+", "-"]

people = []
for i in range(20):
    people.append(choice(bloodtype) + choice(rhesus))

print(people)

blood_count = {}

for i in people:
    if i not in blood_count.keys():
        blood_count[i] = 1
    else:
        blood_count[i] += 1
print(blood_count)

        