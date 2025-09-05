from .crud import view_students, add_student, view_courses, enroll_student, add_grade, student_report

def main_menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. View Students")
        print("2. Add Student")
        print("3. View Courses")
        print("4. Enroll Student")
        print("5. Add Grade")
        print("6. Student Report")
        print("0. Exit")
        
        choice = input("Enter your choice: ")
        menu_actions = {
            "1": view_students,
            "2": add_student,
            "3": view_courses,
            "4": enroll_student,
            "5": add_grade,
            "6": student_report
        }
        if choice == "0":
            print("Exiting... Goodbye!")
            break
        elif choice in menu_actions:
            menu_actions[choice]()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()