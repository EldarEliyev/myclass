transactions = {
    "Monday": 120,
    "Tuesday": -30,
    "Wednesday": 250,
    "Thursday": 0,
    "Friday": 90,
    "Saturday": -50,
    "Sunday": 180
}

total = 0
max_amount = 0
negative_days = []

for transaction in transactions:
    transaction_amount = transactions[transaction]
    total += transaction_amount

    if transaction_amount > max_amount:
        max_amount = transaction_amount

    elif transaction_amount < 0:
        negative_days.append(transaction_amount)

print(f"Total: {total} -> Max amount: {max_amount} -> Negative days: {negative_days}")