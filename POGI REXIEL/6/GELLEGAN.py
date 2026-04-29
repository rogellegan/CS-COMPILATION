names = []
prices = []

def add_product():
    name = input("Enter product name: ").title()
    while True:
        try:
            price = float(input("Enter product price:"))
            if price <= 0:
                print("Price cannot be less than or equal to 0! >:O")
            else:
                names.append(name)
                prices.append(price)
                break
        except ValueError:
            print("Invalid price! Please enter a number. >:(")

def display_products():
    if len(names) == 0:
        print("Add items first!\n")
    else:
        for i in range(len(names)):
            print(f"{i+1}. {names[i]} - {prices[i]}")
        print()

def update_price():
    if len(names) == 0:
        print("Add items first!\n")
        return
    while True:
        item = input("Enter item name to update price: ").title()
        if item in names:
            index = names.index(item)
            try:
                new_price = float(input("Enter new price: "))
                prices[index] = new_price
                break
            except ValueError:
                print("Invalid price! Please enter a number.")
        else:
            print("Item not found!")

def search_product():
    if len(names) == 0:
        print("Add items first!\n")
        return
    while True:
        item = input("Enter item: ").title()
        if item in names:
            index = names.index(item)
            print(f"{names[index]} {prices[index]}")
            break
        else:
            print("Product not found!\n")
            break

def main():
    print("Welcome to TREX's AI interface, where you can arrange products in a more faster and neater way!")
    while True:
        print("[1] Add product")
        print("[2] Display all products")
        print("[3] Update a price")
        print("[4] Search for a product")
        print("[5] Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            display_products()
        elif choice == "3":
            update_price()
        elif choice == "4":
            search_product()
        elif choice == "5":
            print("Thank you for using TREX AI, make sure you come back soon!")
            break
        else:
            print("Invalid choice. Please try again")

main()


