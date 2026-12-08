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

