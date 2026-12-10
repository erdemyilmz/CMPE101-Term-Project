def read_catalog(filename):
    catalog = {}
    with open(filename) as file:
        for line in file:
            section, credits, quota, times, required = line.strip().split(";")
            hours = []
            for meeting in times.split(","):
                day, interval = meeting.split()
                start, end = interval.split("-")
                hours.append((day, start, end))

            prerequisites = []
            if required != "-" and required != "":
                prerequisites = required.split(",")

            catalog[section] = {
                "course": section.split(".")[0],
                "credits": int(credits),
                "quota": int(quota),
                "hours": hours,
                "prerequisites": prerequisites
            }
    return catalog

def read_students(filename):
    students = {}
    with open(filename) as file:
        for line in file:
            student_id, courses, limit = line.strip().split(";")
            completed = []
            if courses != "-" and courses != "":
                completed = courses.split(",")
            students[student_id] = {
                "completed": completed,
                "max_credits": int(limit)
            }
    return students

def same_course(section, current_sections, catalog):
    for other in current_sections:
        if other != section and catalog[other]["course"] == catalog[section]["course"]:
            return True
    return False

def is_completed(section, student, catalog):
    return catalog[section]["course"] in student["completed"]

def missing_prerequisite(section, student, catalog):
    for course in catalog[section]["prerequisites"]:
        if course not in student["completed"]:
            return True
    return False

def has_conflict(section, current_sections, catalog):
    for other in current_sections:
        for day1, start1, end1 in catalog[other]["hours"]:
            for day2, start2, end2 in catalog[section]["hours"]:
                if day1 == day2 and start1 < end2 and start2 < end1:
                    return True
    return False

def exceeds_credit_limit(section, student, current_sections, catalog):
    total = catalog[section]["credits"]
    for other in current_sections:
        total += catalog[other]["credits"]
    return total > student["max_credits"]

def check_rules(student_id, section, catalog, students, enrollments):
    student = students[student_id]
    current = enrollments[student_id]
    if same_course(section, current, catalog):
        return "SAME_COURSE"
    if is_completed(section, student, catalog):
        return "COMPLETED"
    if missing_prerequisite(section, student, catalog):
        return "PREREQ"
    if has_conflict(section, current, catalog):
        return "CONFLICT"
    if exceeds_credit_limit(section, student, current, catalog):
        return "CREDIT_LIMIT"
    return None
