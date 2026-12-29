import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("UniversityServices")

BASE = Path(__file__).parent / "data"

def load_data(filename):
    with open(BASE / filename, encoding="utf-8") as f:
        return json.load(f)

@mcp.tool()
def get_student(student_id: str) -> str:
    """Retrieve a student academic record."""
    students = load_data("students.json")

    return json.dumps(
        students.get(student_id, {"error": "Student not found"})
    )

@mcp.tool()
def get_course(course_id: str) -> str:
    """Retrieve course information."""
    courses = load_data("courses.json")

    return json.dumps(
        courses.get(course_id, {"error": "Course not found"})
    )

@mcp.tool()
def check_prerequisites(student_id: str, course_id: str) -> str:
    """Check whether a student completed course prerequisites."""

    students = load_data("students.json")
    courses = load_data("courses.json")

    student = students.get(student_id)
    course = courses.get(course_id)

    if not student or not course:
        return json.dumps({"error": "Student or course not found"})

    completed = student["completed_courses"]
    required = course["prerequisites"]

    missing = [c for c in required if c not in completed]

    return json.dumps({
        "passed": len(missing) == 0,
        "missing_courses": missing
    })

@mcp.resource("university://policies/registration")
def registration_policy() -> str:
    """Registration policy information."""
    return json.dumps(load_data("policies.json"))

@mcp.prompt()
def analyze_registration(student_id: str, course_id: str) -> str:
    """Reusable template for analyzing registration eligibility."""
    return (
        f"Analyze registration eligibility for student {student_id} "
        f"and course {course_id}. Check prerequisites, restrictions, "
        "course availability, and applicable registration policy. "
        "Explain the evidence and identify any unresolved checks."
    )

if __name__ == "__main__":
    mcp.run(transport="stdio")