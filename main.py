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
