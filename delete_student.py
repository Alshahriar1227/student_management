from storage import save_students
from validat_input import roll_validate
def delete_student(students):
    try:
        roll = input("Enter the roll number of the student to delete: ")
        roll = roll_validate(roll)

        if any(s['roll'] == roll for s in students):
            print(f"are you sure you want to delete student with roll number {roll}? (y/n)")
            confirmation = input().lower()
            if confirmation != 'y':
                print("Deletion cancelled.")
            else:
                students[:] = [s for s in students if s['roll'] != roll]
                save_students(students)
                print(f"Student with roll number {roll} has been deleted.")
               


        else:
            print(f"No student found with roll number {roll}.")
    
    except ValueError as e:
        print(f"Invalid input: {e}. Please try again.")
