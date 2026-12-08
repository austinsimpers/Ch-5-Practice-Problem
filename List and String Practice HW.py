total = 0
satisfied = 0

with open("ratings.txt", "r") as file:
    for line in file:
        line = line.strip()
        if line != "":
            rating = int(line)
            total += 1
            if rating >= 4:
                satisfied += 1

percent = satisfied / total * 100

print("Total ratings:", total)
print("Satisfied customers (4 or 5):", satisfied)
print("Percentage satisfied:", round(percent, 1), "%")
