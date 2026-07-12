class Student:

    def add_student(self):

        name = input("Enter Nname: ")
        roll_no = input("Enter Roll No: ")
        city = input("Enter City: ")

        with open("student.txt","a") as f:

            f.write(f"Name: {name}\n")
            f.write(f"Roll_No {roll_no}\n")
            f.write(f"City: {city}\n")
            f.write(f"-------------------\n ")
        print("\nStudent Added Successfully.\n")    

    def view_student(self):
        with open("student.txt", "r") as file:
            print("\n===== Student Records =====\n")
            print(file.read())

    def record_student(self):
        roll_no = input("Enter Roll No: ")
        try:
            with open("student.txt", "r") as file:

                data = file.read()

                if f"Roll_No {roll_no}" in data:
                    print("Student Found")
                else:
                    print("Student Not Found")   

        except FileNotFoundError:
            print("Student Record Not Found")  

    def delet_student(self):   
        roll_no = input("Enter Roll No: ")

        try:

            with open("student.txt", "r") as file:
                records = file.read().split("-------------------\n")

            new_records = []
            found = False

            for record in records:

                if f"Roll_No {roll_no}" in record:
                    found = True
                elif record.strip():
                    new_records.append(record)


            with open("student.txt", "w") as file:

                for record in new_records:
                    file.write(record)
                    file.write(f"-------------------\n ")

            if found:
                 print("\nStudent Deleted Successfully.\n")
            else:
                print("\nStudent Not Found.\n")
        
        except FileNotFoundError:
            print("No Student Record Found.")

                

