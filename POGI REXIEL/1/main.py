import json
from pathlib import Path

script_path = Path(__file__)
script_dir = script_path.parent
json_file = script_dir / 'database.json'

def ask(prompt, choices):
    while True:
        user_Ask = input(prompt).lower().strip()
        if user_Ask in choices:
            return user_Ask
        else:
            input("Press Enter to try Again!")

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def load_data(filename=json_file):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"collections": {"snacks": [], "students": [], "sales": []}}

def save_data(data, filename=json_file):
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

def add_entry(user_Data, user_Data_Type):
    data = load_data()
    if "collections" not in data:
        data["collections"] = {}
    if user_Data_Type not in data["collections"]:
        data["collections"][user_Data_Type] = []
    data["collections"][user_Data_Type].extend(user_Data)
    save_data(data)

def show_info():
    data = load_data()
    snack_Type_Chip = [snack["name"] for snack in data["collections"]["snacks"] if snack["category"] == "Chips"]
    grade_10_Students = [s for s in data["collections"]["students"] if s["grade_level"] == "10"]
    grade_10_Ids = {s["student_id"] for s in grade_10_Students}
    grade_10_Sales = [sale for sale in data["collections"]["sales"] if sale["student_id"] in grade_10_Ids]
    snacks_Sold_Today = sum(1 for sale in data["collections"]["sales"] if sale["date"] == "2026-03-16")

    print("\nThe snacks that are in the Chips category are:")
    for i, item in enumerate(snack_Type_Chip, 1):
        print(f"{i}.) {item}")

    print("\nThe students(grade 10) who bought are:")
    for i, sale in enumerate(grade_10_Sales, 1):
        student = next(s for s in grade_10_Students if s["student_id"] == sale["student_id"])
        print(f"{i}.) {student['first_name']} {student['last_name']}")

    print(f"\nThe snacks sold today (2026-03-16) is: {snacks_Sold_Today}")
    input("\nPress enter to continue.\n")

def edit_snack_price():
    data = load_data()
    for index, snack in enumerate(data["collections"]["snacks"]):
        print(f"{index+1}.) {snack['name']} - Price: {snack['price']}")
        if ask("> Edit this? [y/n] ", ["y","n"]) == "y":
            new_price = input(f"Enter new price for {snack['name']}: ")
            if is_number(new_price):
                snack["price"] = new_price
                save_data(data)
                print("Snack price updated.")

def change_student_grade():
    data = load_data()
    for index, student in enumerate(data["collections"]["students"]):
        print(f"{index+1}.) {student['first_name']} {student['last_name']} - Grade: {student['grade_level']}")
        if ask("> Edit this? [y/n] ", ["y","n"]) == "y":
            new_grade = input(f"Enter new grade level for {student['first_name']}: ")
            student["grade_level"] = new_grade
            save_data(data)
            print("Student grade updated.")

def update_sale():
    data = load_data()
    for index, sale in enumerate(data["collections"]["sales"]):
        print(f"{index+1}.) Sale Id: {sale['sale_id']} - Quantity: {sale['quantity']}")
        if ask("> Edit this? [y/n] ", ["y","n"]) == "y":
            new_qty = input(f"Enter new quantity for Sale {sale['sale_id']}: ")
            if is_number(new_qty):
                sale["quantity"] = new_qty
                save_data(data)
                print("Sale quantity updated.")

def remove_snack():
    data = load_data()
    for index, snack in enumerate(data["collections"]["snacks"]):
        print(f"{index+1}.) {snack['name']}")
        if ask("> Delete this? [y/n] ", ["y","n"]) == "y":
            data["collections"]["snacks"].pop(index)
            save_data(data)
            print("Snack deleted.")
            break

def remove_student():
    data = load_data()
    for index, student in enumerate(data["collections"]["students"]):
        print(f"{index+1}.) {student['first_name']} {student['last_name']}")
        if ask("> Delete this? [y/n] ", ["y","n"]) == "y":
            data["collections"]["students"].pop(index)
            save_data(data)
            print("Student deleted.")
            break

def remove_sale():
    data = load_data()
    for index, sale in enumerate(data["collections"]["sales"]):
        print(f"{index+1}.) Sale Id: {sale['sale_id']}")
        if ask("> Delete this? [y/n] ", ["y","n"]) == "y":
            data["collections"]["sales"].pop(index)
            save_data(data)
            print("Sale deleted.")
            break

def reports():
    data = load_data()
    snacks = data["collections"]["snacks"]
    students = data["collections"]["students"]
    sales = data["collections"]["sales"]

    print("\n=== reports & ANSWERS ===")

    chips = [s["name"] for s in snacks if s["category"] == "Chips"]
    print("1.) Snacks in Chips category:", ", ".join(chips))

    grade10_ids = {s["student_id"] for s in students if s["grade_level"] == "10"}
    buyers = {sale["student_id"] for sale in sales if sale["student_id"] in grade10_ids}
    grade10_buyers = [s for s in students if s["student_id"] in buyers]
    print("2.) Grade 10 students who bought:", ", ".join(f"{s['first_name']} {s['last_name']}" for s in grade10_buyers))

    sold_today = sum(int(sale["quantity"]) for sale in sales if sale["date"] == "2026-03-16")
    print("3.) Total snacks sold on 2026-03-16:", sold_today)

    grade10_qty = sum(int(sale["quantity"]) for sale in sales if sale["student_id"] in grade10_ids)
    print("4.) Total quantity sold by Grade 10 students:", grade10_qty)

    totals = {}
    for sale in sales:
        totals[sale["student_id"]] = totals.get(sale["student_id"], 0) + int(sale["quantity"])
    top_student_id = max(totals, key=totals.get)
    top_student = next(s for s in students if s["student_id"] == top_student_id)
    print(f"5.) Student who bought the most: {top_student['first_name']} {top_student['last_name']} ({totals[top_student_id]} snacks)")

    max_snack = max(snacks, key=lambda s: float(s["price"]))
    print(f"6.) Snack with highest price: {max_snack['name']} ({max_snack['price']})")

    day_counts = {}
    for sale in sales:
        day_counts[sale["day"]] = day_counts.get(sale["day"], 0) + 1
    top_day = max(day_counts, key=day_counts.get)
    print(f"7.) Day with most sales: {top_day} ({day_counts[top_day]} transactions)")

    input("\nPress enter to continue.\n")

def main():
    snacks_data= [
        {"snack_id":"1","name":"Piattos","category":"Chips","price":"20"},
        {"snack_id":"2","name":"Nova","category":"Chips","price":"18"},
        {"snack_id":"3","name":"Oreo","category":"Cookies","price":"15"},
        {"snack_id":"4","name":"Kitkat","category":"Chocolate","price":"25"},
        {"snack_id":"5","name":"Skyflakes","category":"Crackers","price":"12"}
    ]
    student_data = [
        {"student_id":"1","first_name":"Alice","last_name":"Cruz","grade_level":"10"},
        {"student_id":"2","first_name":"Brian","last_name":"Santos","grade_level":"9"},
        {"student_id":"3","first_name":"Caria","last_name":"Reyes","grade_level":"10"},
        {"student_id":"4","first_name":"David","last_name":"Lim","grade_level":"11"},
        {"student_id":"5","first_name":"Ella","last_name":"Tan","grade_level":"10"}
    ]
    sales_data = [
        {"sale_id":"1","student_id":"1","snack_id":"1","quantity":"2","total_price":"40","date":"2026-03-14","day":"Saturday"},
        {"sale_id":"2","student_id":"3","snack_id":"3","quantity":"1","total_price":"15","date":"2026-03-14","day":"Saturday"},
        {"sale_id":"3","student_id":"2","snack_id":"2","quantity":"3","total_price":"54","date":"2026-03-15","day":"Sunday"},
        {"sale_id":"4","student_id":"5","snack_id":"4","quantity":"1","total_price":"25","date":"2026-03-15","day":"Sunday"},
        {"sale_id":"5","student_id":"1","snack_id":"1","quantity":"1","total_price":"20","date":"2026-03-16","day":"Monday"},
        {"sale_id":"6","student_id":"4","snack_id":"5","quantity":"2","total_price":"24","date":"2026-03-16","day":"Monday"}
    ]

    data = load_data()
    if not data["collections"]["snacks"]:
        add_entry(snacks_Raw_Data, "snacks")
        add_entry(student_data, "students")
        add_entry(sales_data, "sales")

    show_info()
    edit_snack_price()
    change_student_grade()
    update_sale()
    remove_snack()
    remove_student()
    remove_sale()

    reports()

if __name__ == "__main__":
    main()
