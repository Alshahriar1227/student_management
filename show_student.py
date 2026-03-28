
def show_students(students):
    if not students:
        print("No student records found.")
        return

    print("---- Student Records ----")
    for student in students:
        print(f"Name: {student['name']}")
        print(f"Roll Number: {student['roll']}")
        print(f"Email: {student['email']}")
        print(f"Department: {student['dept']}")
        print("-------------------------")
