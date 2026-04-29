import json

students = [
    {
        "name": "Zach",
        "age": 13,
        "favorite_subject": "Computer Science",
        "favorite_color": "Blue",
        "favorite_song": "Risk it All"
    },
    {
        "name": "Kim",
        "age": 14,
        "favorite_subject": "Math 3",
        "favorite_color": "Blue",
        "favorite_song": "Kusapiling"
    },
    {
        "name": "Sophia",
        "age": 13,
        "favorite_subject": "Math 2",
        "favorite_color": "Green",
        "favorite_song": "If I say I love you"
    },
    {
        "name": "Arya",
        "age": 13,
        "favorite_subject": "Biology",
        "favorite_color": "Blue",
        "favorite_song": "Peaches"
    },
    {
        "name": "Chevy",
        "age": 15,
        "favorite_subject": "Computer Science",
        "favorite_color": "Purple",
        "favorite_song": "NA"
    }
]

def create():
    with open("database.json", "w") as file:
        json.dump(students, file, indent=4)

def read():
    with open("database.json", "r") as file:
        data = json.load(file)

    for student in data:
        print(student)

def update():
    with open("database.json", "r") as file:
        data = json.load(file)

    for student in data:
        student["school"] = "PSHS CVISC"

    with open("database.json", "w") as file:
        json.dump(data, file, indent=4)

def delete():
    with open("database.json", "r") as file:
        data = json.load(file)

    filtered_students = [
        student for student in data
        if student["favorite_color"].lower() not in ["red", "blue", "yellow"]
    ]

    with open("database.json", "w") as file:
        json.dump(filtered_students, file, indent=4)


create()
read()
update()
delete()
read()