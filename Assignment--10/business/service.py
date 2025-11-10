from data.database import students, courses, assignments, grades

def get_student_courses(student_id):
    return students.get(student_id, {}).get("courses", [])

def get_assignments_for_course(course_id):
    return [a for a in assignments if assignments[a]["course"] == course_id]

def get_grade(student_id, assignment_id):
    return grades.get(student_id, {}).get(assignment_id, "Not Submitted")

def get_student_name(student_id):
    return students.get(student_id, {}).get("name", "Unknown Student")
