expenses = []

while True:
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expenses.append([amount, category])

    choice = input("Add another? (yes/no): ")
    if choice == "no":
        break

total = sum(e[0] for e in expenses)

print("All Expenses:", expenses)
print("Total Expense:", total)