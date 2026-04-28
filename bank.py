import data

def show_balance():
    print("Balance:", data.money)

def add_money(amount):
    data.money = data.money + amount
    data.records.append("Add " + str(amount))

def take_money(amount):
    if amount <= data.money:
        data.money = data.money - amount
        data.records.append("Take " + str(amount))
    else:
        print("Less balance")

def show_records():
    for r in data.records:
        print(r)