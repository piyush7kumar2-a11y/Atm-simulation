import bank
while True:
    print("\n1 Balance")
    print("2 Add")
    print("3 Take")
    print("4 Records")
    print("5 Exit")
    
    ch = input("Choice: ")

    if ch == "1":
        bank.show_balance()

    elif ch == "2":
        amt = int(input("Money: "))
        bank.add_money(amt)

    elif ch == "3":
        amt = int(input("Money: "))
        bank.take_money(amt)

    elif ch == "4":
        bank.show_records()

    elif ch == "5":
        break

    else:
        print("Wrong")