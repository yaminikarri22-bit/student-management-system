student={}
while True:
    print("    STUDENT MANAGEMENT   SYSTEM")
    print("1.add student")
    print("2.view student")
    print("3.update student")
    print("4.delete student")
    print("5.exit")
    choice=input("enter your choice:")
    if choice=="1":
        name=input("enter student name:")
        age=input("enter student age:")
        course=input("enter student course:")
        student["name"]=name
        student["age"]=age
        student["course"]=course
        print("student added successfully!")
    elif choice=="2":
        if student:
            print("student detail")
            print("name:",student["name"])
            print("age:",student["age"])
            print("course:",student["course"])
        else:
            print("no student found")
    elif choice=="3":
        if student:
            name=input("enter new student name:")
            student["name"]=name
            print("student name updated successfully!")
        else:
            print("no student found")
    elif choice=="4":
        if student:
            student.clear()
            print("student deleted successfully!")
        else:
            print("no student found")
    elif choice=="5":
        print("thankyou for using student management system!")
        break
    else:
        print("invalid choice! please try again:")



