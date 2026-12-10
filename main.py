import sys
from rules import read_catalog, read_students, check_rules


def add_course(student_id, section, catalog, students, enrollments, rosters):
    if student_id not in students:
        print("REJECT UNKNOWN_STUDENT")
        return
    if section not in catalog:
        print("REJECT UNKNOWN_SECTION")
        return
    if section in enrollments[student_id]:
        print("REJECT ALREADY_ENROLLED")
        return

    reason = check_rules(student_id, section, catalog, students, enrollments)
    if reason is not None:
        print("REJECT", reason)
        return
    if len(rosters[section]) >= catalog[section]["quota"]:
        print("REJECT FULL")
        return


    enrollments[student_id].append(section)
    rosters[section].append(student_id)
    print("OK")


def drop_course(student_id, section, catalog, students, enrollments, rosters):
    if student_id not in students:
        print("REJECT UNKNOWN_STUDENT")
    elif section not in catalog:
        print("REJECT UNKNOWN_SECTION")
    elif section not in enrollments[student_id]:
        print("REJECT NOT_ENROLLED")
    else:
        enrollments[student_id].remove(section)
        rosters[section].remove(student_id)
        print("OK")


def schedule(student_id, catalog, students, enrollments):
    if student_id not in students:
        print("REJECT UNKNOWN_STUDENT")
        return

    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    sections = enrollments[student_id]
    credits = 0
    meetings = []
    for section in sections:
        credits += catalog[section]["credits"]
        for day, start, end in catalog[section]["hours"]:
            meetings.append((days.index(day), start, end, section))

    meetings.sort()
    print(len(sections), "sections,", credits, "credits")
    for day_index, start, end, section in meetings:
        print("  " + days[day_index], start + "-" + end, section)


def roster(section, catalog, rosters):
    if section not in catalog:
        print("REJECT UNKNOWN_SECTION")
        return

    ids = rosters[section]
    print(str(len(ids)) + "/" + str(catalog[section]["quota"]), "enrolled")
    for student_id in ids:
        print("  " + student_id)


def process_commands(filename, catalog, students, enrollments, rosters):
    with open(filename) as file:
        for line in file:
            parts = line.split()
            command = parts[0]
            if command == "ADD":
                add_course(parts[1], parts[2], catalog, students, enrollments, rosters)
            elif command == "DROP":
                drop_course(parts[1], parts[2], catalog, students, enrollments, rosters)
            elif command == "SCHEDULE":
                schedule(parts[1], catalog, students, enrollments)
            elif command == "ROSTER":
                roster(parts[1], catalog, rosters)


def main():
    catalog = read_catalog(sys.argv[1])
    students = read_students(sys.argv[2])
    enrollments = {}
    rosters = {}
    for student_id in students:
        enrollments[student_id] = []
    for section in catalog:
        rosters[section] = []
    process_commands(sys.argv[3], catalog, students, enrollments, rosters)


if __name__ == "__main__":
    main()