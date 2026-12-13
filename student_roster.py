import sqlite3

connection = sqlite3.connect("school.db")
cursor = connection.cursor()

# start fresh each run so students don't get added twice
cursor.execute("DROP TABLE IF EXISTS students")
cursor.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        grade INTEGER NOT NULL,
        gpa REAL
    )
""")
connection.commit()


# CREATE
def add_student(name, grade, gpa):
    cursor.execute("INSERT INTO students (name, grade, gpa) VALUES (?, ?, ?)", (name, grade, gpa))
    connection.commit()


# READ - all students
def get_all_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()


# READ - one student, returns None if the id doesn't exist
def get_student_by_id(student_id):
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    return cursor.fetchone()


# UPDATE
def update_student_gpa(student_id, new_gpa):
    cursor.execute("UPDATE students SET gpa = ? WHERE id = ?", (new_gpa, student_id))
    connection.commit()


# DELETE
def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    connection.commit()


def print_students(title):
    print(f"\n=== {title} ===")
    for student_id, name, grade, gpa in get_all_students():
        print(f"  [{student_id}] {name} - Grade {grade} - GPA {gpa}")


# Main
add_student("Maria Lopez", 10, 3.6)
add_student("Jordan Lee", 11, 3.1)
add_student("Aisha Patel", 12, 3.9)
add_student("Tyler Brooks", 9, 2.8)

print_students("All Students")

print(f"\nStudent #2: {get_student_by_id(2)}")

update_student_gpa(4, 3.2)
print(f"\nUpdated Tyler's GPA: {get_student_by_id(4)}")

delete_student(2)
print(f"\nDeleted student #2. Looking them up now gives: {get_student_by_id(2)}")

print_students("All Students After Changes")

connection.close()
