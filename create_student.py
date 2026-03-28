from validat_input import empty_check, roll_validate, name_validate
from storage import save_students
def create_student(students):

    while True:
        try:
            name = input("Enter student name: ")
            name = empty_check(name, "Name")
            name = name_validate(name)
            break


        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")

    while True:
        try:
            roll = input("Enter student roll number: ")
            roll = roll_validate(roll)
            #check for duplicate roll number
            if any(s['roll'] == roll for s in students):
                raise ValueError("Roll number already exists. Please enter a unique roll number.")
                continue
            break
        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")      

    
    while True:
        try:
            email = input("Enter student email: ")
            email = empty_check(email, "Email")
            break
        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")
    
    while True:
        try:
            dept = input("Enter student department: ")
            dept = empty_check(dept, "Department")
            break
        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")
    #add student to list
    students.append(
        {
            "name": name,
            "roll": roll,
            "email": email,
            "dept": dept
        }
    )
    # print(name, roll, email, dept)

#save students to storage file
    save_students(students)
    print("Student created successfully!")

        
   
