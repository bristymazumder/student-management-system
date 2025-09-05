from datetime import datetime

def get_int_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Enter a number.")

def get_date_input(prompt):
    while True:
        date_str = input(prompt)
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")

def get_grade_input(prompt):
    valid_grades = ['A', 'B', 'C', 'D', 'F']
    while True:
        grade = input(prompt).upper()
        if grade in valid_grades:
            return grade
        print(f"Invalid grade. Choose from {valid_grades}")