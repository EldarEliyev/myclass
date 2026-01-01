sales = {
    "Laptop": 15,
    "Mouse": 40,
    "Keyboard": 30,
    "Monitor": 10,
    "USB Cable": 50
}

total_sales = 0 
most_sold_quantity = 0
most_sold_product = ""
low_stock = []


for product, quantity in sales.items():
    total_sales += quantity
    if quantity > most_sold_quantity:
        most_sold_quantity =  quantity
        most_sold_product = product

    elif quantity < 20:
        low_stock.append(product)


print("Report\n")
print(f"Total sales: {total_sales}")
print(f"Most sold product: {most_sold_product}")
print(f"Most sold quantity: {most_sold_quantity}")
print(f"Low stock: {low_stock}")