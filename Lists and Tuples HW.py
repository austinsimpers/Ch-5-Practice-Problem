months = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]

rainfall = []
for name in months:
    amount = float(input("Enter the rainfall for " + name + ": "))
    rainfall.append(amount)

total = sum(rainfall)
average = total / 12
highest = months[rainfall.index(max(rainfall))]
lowest = months[rainfall.index(min(rainfall))]

print()
print("Total rainfall for the year:", total)
print("Average monthly rainfall:", round(average, 2))
print("Month with the highest rainfall:", highest)
print("Month with the lowest rainfall:", lowest)
