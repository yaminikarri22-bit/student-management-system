expenses=[]
while True:
    print('welcome to expense tracker')
    print("1.add expenses")
    print("2.view expenses")
    print("3.exit")
    print("4.total expenses")
    print("5.highest expenses")
    print("6.delete expenses")
    print("7.lowest expenses")
    choice=input("enter your choice:")
    if choice=="1":
        amount=float(input("enter expenses amount:"))
        category=input("enter expense categogry:")
        expense={"amount":amount,"category":category}
        expenses.append(expense)
        print("expenses added sucessfully!")
        print("category:",category)
        print("amount:",amount) 
        print("add expense selected")
    elif choice=="2":
        if len(expenses)==0:
            print("no expenses found")
        else:
            for index,expense in enumerate(expenses,start=1):
                print(index,expense["category"],expense["amount"])
    elif choice=="4":
        total=0
        for expense in expenses:
            total+=expense["amount"]
        print("total expenses:",total)
    elif choice=="5":
        if len(expenses)==0:
            print("no expenses found")
        else:
            highest=max(expense["amount"] for expense in expenses)
            print("highest expense:",highest)
    elif choice=="6":
        if len(expenses)==0:
            print("no expenses to delete")
        else:
            for index,expense in enumerate(expenses,start=1):
                print(index,expense["category"],expense["amount"])
                delete_choice=int(input("enter expense number to delete:"))
                if 1<=delete_choice<=len(expenses):
                    removed=expenses.pop(delete_choice-1)
                    print("deleted:",removed["category"])
                else:
                    print("invalid expense number")
    elif choice=="7":
        if len(expenses)==0:
            print("no expenses found")
        else:
            lowest=min(expense["amount"]for expense in expenses)
            print("lowest expense:",lowest)
    elif choice=="3":
        print("exiting expense tracker")
        break
    else:
        print("invalid choice")

        
