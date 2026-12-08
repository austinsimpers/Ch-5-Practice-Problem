sales = {
    "Laptop": 120,
    "Smartphones": 200,
    "Tablet": 90,
    "Headphones": 150,
    "Smartwatch": 80
}

# 1. Ask for a product name and show the units sold
product = input("Enter a product name: ")
if product in sales:
    print(product, "units sold:", sales[product])
else:
    print("Product not found")

# 2. Add a new product
sales["Monitor"] = 110

# 3. Update the Smartphones sales
sales["Smartphones"] = 220

print()
print(sales)
