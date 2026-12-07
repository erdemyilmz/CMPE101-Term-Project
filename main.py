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