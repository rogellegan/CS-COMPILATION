student = []

for i in range(3):
    student_info = {}
    student_info["name"]=str(input("Enter name: "))
    student_info["age"]=int(input("Enter age: "))
    student_info["grade"]=int(input("Enter grade: "))
    student.append(student_info)
    
print("Class Directory: \n")
for j in student:
    print("\nStudent Records: ")
    print("Name: ", j["name"])
    print("Age: ", j["age"])
    print("Grade: ", j["grade"])
