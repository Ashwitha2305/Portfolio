from business.service import (
    get_student_courses,
    get_assignments_for_course,
    get_grade,
    get_student_name
)

print("=== LMS INTERFACE ===")

student_id = "S102"

print(f"\nStudent ID: {student_id}")
print("Student Name:", get_student_name(student_id))

courses = get_student_courses(student_id)
print("\nEnrolled Courses:", courses)

for c in courses:
    print(f"\nAssignments for Course {c}:")
    assignment_list = get_assignments_for_course(c)
    print("Assignment IDs:", assignment_list)

    for a in assignment_list:
        print(f" - Grade for {a}: {get_grade(student_id, a)}")
