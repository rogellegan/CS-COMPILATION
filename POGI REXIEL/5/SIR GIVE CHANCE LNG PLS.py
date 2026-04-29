# SIR SORRY FOR THE LATE SUBMISSION.
# PLS READ Explanation: Sir after the bayo, walay electricity. After nabalik ang electricity wala mi wifi, kay ang among wifi router nabasa tas naguba pag bagyo so wla mi wifi pero naay kuryente. Pls understand sir kay wednesday pa nabalik ang wifi ToT 
sightings = [
    [2, 3, 1, 4, 5],  # Metroville
    [0, 1, 2, 1, 3],  # Starburg
    [1, 2, 0, 3, 2]   # Moonfield
]

cities = ["Metroville", "Starburg", "Moonfield"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]

while True:
    print("\n[1] Print all data")
    print("[2] Select city")
    print("[3] Update data")
    print("[4] Summarize data")
    print("[5] Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        for i in range(len(cities)):
            print(cities[i], "–", sightings[i])
    
    elif choice == "2":
        print("\nSelect city:")
        for idx in range(len(cities)):
            print(f"[{idx}] {cities[idx]}")
        city_choice = int(input("Enter choice: "))
        print(cities[city_choice], "–", sightings[city_choice])
    
    elif choice == "3":
        print("\nSelect city to update:")
        for idx in range(len(cities)):
            print(f"[{idx}] {cities[idx]}")
        city_choice = int(input("Enter choice: "))
        
        print("\nSelect day to update:")
        for idx in range(len(days)):
            print(f"[{idx}] {days[idx]}")
        day_choice = int(input("Enter choice: "))
        
        new_value = int(input("Enter new strangeness value (0-5): "))
        sightings[city_choice][day_choice] = new_value
        print("Updated", cities[city_choice], "on", days[day_choice], "to", new_value)
    
    elif choice == "4":
        for i in range(len(cities)):
            total = sum(sightings[i])
            avg = total / len(sightings[i])
            minimum = min(sightings[i])
            maximum = max(sightings[i])
            print(f"{cities[i]} – Total Sightings: {total}    Average: {avg:.2f}    Min: {minimum}    Max: {maximum}")
    
    elif choice == "5":
        print("Exiting Alien Sightings Tracker...")
        break
    
    else:
        print("Invalid choice, try again.")


