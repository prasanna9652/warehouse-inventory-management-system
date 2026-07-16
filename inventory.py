class Item:
    def __init__(self, item_id, name, quantity):
        self.item_id = item_id
        self.name = name
        self.quantity = quantity

    def add_stock(self, stock):
        self.quantity = self.quantity + stock
        print("Stock Added Successfully")

    def remove_stock(self, stock):
        if stock <= self.quantity:
            self.quantity = self.quantity - stock
            print("Stock Removed Successfully")
        else:
            print("Not Enough Stock")

    def display(self):
        print("Item ID :", self.item_id)
        print("Item Name :", self.name)
        print("Quantity :", self.quantity)


class PerishableItem(Item):
    def __init__(self, item_id, name, quantity):
        super().__init__(item_id, name, quantity)

    def check_stock(self):
        if self.quantity < 5:
            print("Low Stock Alert")


class NonPerishableItem(Item):
    def __init__(self, item_id, name, quantity):
        super().__init__(item_id, name, quantity)

    def check_stock(self):
        if self.quantity < 5:
            print("Low Stock Alert")


items = {}

while True:
    print("\n------ Inventory Management ------")
    print("1. Add Item")
    print("2. View Item")
    print("3. Add Stock")
    print("4. Remove Stock")
    print("5. Exit")

    choice = input("Enter your choice : ")

    if choice == "1":
        item_id = input("Enter Item ID : ")
        name = input("Enter Item Name : ")
        quantity = int(input("Enter Quantity : "))
        item_type = input("Enter Type (Perishable / NonPerishable) : ")

        if item_type.lower() == "perishable":
            item = PerishableItem(item_id, name, quantity)
        else:
            item = NonPerishableItem(item_id, name, quantity)

        items[item_id] = item
        print("Item Added Successfully")

    elif choice == "2":
        if len(items) == 0:
            print("No Items Available")
        else:
            for item in items.values():
                item.display()
                item.check_stock()
                print("----------------------")

    elif choice == "3":
        item_id = input("Enter Item ID : ")

        if item_id in items:
            stock = int(input("Enter Stock to Add : "))
            items[item_id].add_stock(stock)
        else:
            print("Item Not Found")

    elif choice == "4":
        item_id = input("Enter Item ID : ")

        if item_id in items:
            stock = int(input("Enter Stock to Remove : "))
            items[item_id].remove_stock(stock)
        else:
            print("Item Not Found")

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid Choice")