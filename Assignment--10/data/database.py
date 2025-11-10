# Data Access Layer

students = {
    "S101": {"name": "Amit", "courses": ["C101", "C102"]},
    "S102": {"name": "Riya", "courses": ["C101", "C102", "C103"]},
    "S103": {"name": "Karan", "courses": ["C103", "C104"]},
}

courses = {
    "C101": {"title": "Python Programming"},
    "C102": {"title": "Data Structures"},
    "C103": {"title": "Database Systems"},
    "C104": {"title": "Operating Systems"},
    "C105": {"title": "Computer Networks"}
}

assignments = {
    "A1": {"course": "C101", "title": "Loops Assignment"},
    "A2": {"course": "C101", "title": "Functions Assignment"},
    "A3": {"course": "C102", "title": "Sorting Algorithms"},
    "A4": {"course": "C103", "title": "ER Diagram"},
    "A5": {"course": "C104", "title": "Process Management"},
    "A6": {"course": "C105", "title": "Network Layers"},
}

grades = {
    "S101": {"A1": 85, "A3": 78},
    "S102": {"A1": 92, "A2": 88, "A4": 90},
    "S103": {"A4": 80, "A5": 75}
}
