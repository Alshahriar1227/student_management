from storage import fetch_students, save_students
from create_student import create_student
from show_student import show_students
from delete_student import delete_student
def menu_bar():
    print("----This is the menu bar----")
    print("1. Create Student")
    print("2. View All Student")
    print("3. Delete Student")
    print("4. Exit")
    print("-----------------------------")


def main():
    print("Welcome to Student Management System")
    print("Loading student records from students.json... Done!")
    

    #fetch students from storage file
    students = fetch_students()

    while True:
        menu_bar()
        choice = input("Enter your choice: ")
        if choice == '1':
            create_student(students)
       
        elif choice == '2':
            show_students(students)
       
        elif choice == '3':
            delete_student(students)

        elif choice == '4':
           print("Exiting the program. Goodbye!")
           break
        else:
            print("Invalid choice. Please try again.")

main()

