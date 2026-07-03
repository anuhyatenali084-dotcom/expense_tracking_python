expenses = []
while True:
    print("\n ===== EXPENSE TRACKERING ===== ")
    print("1.Add Expense")
    print("2.View Expense")
    print("3.Total Spent")
    print("4.Exit")

    user = input("Enter Your Option: ")
    if user == "4":
        print("Existing...!")
        break
    elif user == "1":
        amount = float(input("Enter Your Amount: "))
        category = input("Enter Your Category: ")
        expense = {"amount": amount,"category": category}
        expenses.append(expense)
        print("Expense added successfully!")
    elif user == "2":
        if not expenses:
            print("No expenses found!")
        else:
            print("\n Your Expenses:")
            for exp in expenses:
                print("Amount:",exp["amount"],"Category:",exp["category"])
    elif user == "3":
        total = 0
        for exp in expenses:
            total+=exp["amount"]

        print("Total Spent:",total)
    
    else:
        print("Invalid option! Please choose 1-4. ")

    
