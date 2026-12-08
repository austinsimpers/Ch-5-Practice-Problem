text = input("Enter a list of names separated by commas and spaces: ")
names = text.split(", ")

formatted = []
for name in names:
    parts = name.split(" ")
    first = parts[0]
    last = parts[-1]
    formatted.append(last + ", " + first)

formatted.sort()

for name in formatted:
    print(name + ";", end=" ")
print()
