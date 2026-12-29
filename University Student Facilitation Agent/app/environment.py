
import json
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data folder
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    """Load JSON data from the data directory."""

    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_student_record(student_id):
    students = load_json("students.json")
    return students.get(student_id)


def get_course_record(course_id):
    courses = load_json("courses.json")
    return courses.get(course_id)


def get_registration_policy():
    return load_json("policies.json")


def get_all_courses():
    return load_json("courses.json")


def get_all_students():
    return load_json("students.json")

