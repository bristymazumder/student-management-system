from .db import create_connection, close_connection
from .utils import print_table
from .validation import get_int_input, get_date_input, get_grade_input

# --- Students ---
def view_students():
    conn, cursor = create_connection()
    if not conn:
        return
    try:
        cursor.execute("SELECT * FROM students;")
        students = cursor.fetchall()
        print_table(students, ["ID", "First Name", "Last Name", "DOB", "Email"])
    except Exception as e:
        print("Error fetching students:", e)
    finally:
        close_connection(conn, cursor)

def add_student():
    first_name = input("First Name: ")
    last_name = input("Last Name: ")
    dob = get_date_input("Date of Birth (YYYY-MM-DD): ")
    email = input("Email: ")
    conn, cursor = create_connection()
    if not conn:
        return
    try:
        cursor.execute("""
            INSERT INTO students (first_name, last_name, date_of_birth, email)
            VALUES (%s, %s, %s, %s);
        """, (first_name, last_name, dob, email))
        conn.commit()
        print(f"Student {first_name} {last_name} added successfully!")
    except Exception as e:
        print("Error adding student:", e)
    finally:
        close_connection(conn, cursor)

# --- Courses ---
def view_courses():
    conn, cursor = create_connection()
    if not conn:
        return
    try:
        cursor.execute("SELECT * FROM courses;")
        courses = cursor.fetchall()
        print_table(courses, ["Course ID", "Course Name", "Credits"])
    except Exception as e:
        print("Error fetching courses:", e)
    finally:
        close_connection(conn, cursor)

# --- Enrollments ---
def enroll_student():
    student_id = get_int_input("Student ID: ")
    course_id = get_int_input("Course ID: ")
    enrollment_date = get_date_input("Enrollment Date (YYYY-MM-DD): ")
    conn, cursor = create_connection()
    if not conn:
        return
    try:
        cursor.execute("""
            INSERT INTO enrollments (student_id, course_id, enrollment_date)
            VALUES (%s, %s, %s);
        """, (student_id, course_id, enrollment_date))
        conn.commit()
        print(f"Student {student_id} enrolled in course {course_id}.")
    except Exception as e:
        print("Error enrolling student:", e)
    finally:
        close_connection(conn, cursor)

# --- Grades ---
def add_grade():
    enrollment_id = get_int_input("Enrollment ID: ")
    grade = get_grade_input("Grade (A/B/C/D/F): ")
    conn, cursor = create_connection()
    if not conn:
        return
    try:
        cursor.execute("""
            INSERT INTO grades (enrollment_id, grade)
            VALUES (%s, %s);
        """, (enrollment_id, grade))
        conn.commit()
        print(f"Grade {grade} added for enrollment {enrollment_id}.")
    except Exception as e:
        print("Error adding grade:", e)
    finally:
        close_connection(conn, cursor)

# --- Student Report ---
def student_report():
    conn, cursor = create_connection()
    if not conn:
        return
    try:
        cursor.execute("""
            SELECT s.student_id, s.first_name, s.last_name, c.course_name, g.grade
            FROM students s
            LEFT JOIN enrollments e ON s.student_id = e.student_id
            LEFT JOIN courses c ON e.course_id = c.course_id
            LEFT JOIN grades g ON e.enrollment_id = g.enrollment_id
            ORDER BY s.student_id;
        """)
        report = cursor.fetchall()
        print_table(report, ["ID", "First Name", "Last Name", "Course", "Grade"])
    except Exception as e:
        print("Error generating report:", e)
    finally:
        close_connection(conn, cursor)
