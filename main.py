from student import Student

Students = Student()

while True:

    print("\n----- Student Record System -----\n ")
    print("Enter Prees 1 to Add Student: ")
    print("Enter Prees 2 to View Record: ")
    print("Enter Prees 3 to Student Record: ")
    print("Enter Prees 4 to Delet Student Record: ")
    print("Enter Prees 5 to Closs Program: ")
    user_choice = input("\n Select Nuber if you want : ")

    if user_choice == "1":
        Students.add_student()
    elif user_choice == "2": 
        Students.view_student()
    elif user_choice == "3": 
        Students.record_student()
    elif user_choice == "4": 
        Students.delet_student()
    elif user_choice == "5": 
        print("Program Close")
        break   
    
