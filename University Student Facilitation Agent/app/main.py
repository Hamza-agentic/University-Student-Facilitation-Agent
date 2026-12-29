
from .environment import (
    get_student_record,
    get_course_record,
    get_registration_policy,
    get_all_courses
)

from .planner import (
    create_plan,
    forward_planning,
    backward_planning
)

from .replanner import replan


def registration_agent(student_id, course_id):

    print("\nUNIVERSITY STUDENT FACILITATION AGENT")
    print("=" * 45)

    # Step 1: Identify student
    print("\nStep 1: Identify student")

    student = get_student_record(student_id)

    if not student:
        return "Student record not found."

    print("Student:", student["name"])

    # Step 2: Retrieve transcript
    print("\nStep 2: Retrieve transcript")
    print("Completed:", student["completed_courses"])
    print("Failed:", student["failed_courses"])

    # Step 3: Retrieve course
    print("\nStep 3: Retrieve course information")

    course = get_course_record(course_id)

    if not course:
        return "Course not found."

    print("Course:", course["name"])

    # Step 4: Retrieve policy
    print("\nStep 4: Retrieve registration policy")

    policy = get_registration_policy()

    for rule in policy["registration_rules"]:
        print("-", rule)

    # Planning workflow
    print("\nPLANNING WORKFLOW")

    for task in create_plan():
        print("Executing:", task)

    # Forward planning
    missing = forward_planning(student, course)

    # Backward planning
    backward_planning(student, course)

    # Step 5: Check registration restrictions
    print("\nStep 5: Check registration restrictions")

    if student["registration_hold"]:
        return "Registration blocked due to an administrative hold."

    # Step 6: Check prerequisites
    print("\nStep 6: Check prerequisites")

    if missing:
        return (
            f"Not eligible for {course_id}. "
            f"Missing prerequisites: {missing}"
        )

    # Step 7: Check course availability
    print("\nStep 7: Check course availability")

    if not course["available"]:

        alternatives = replan(
            student,
            course,
            get_all_courses()
        )

        return (
            "Course unavailable. "
            f"Alternative eligible courses: {alternatives}"
        )

    # Step 8: Determine eligibility
    print("\nStep 8: Determine eligibility")

    print("All registration conditions satisfied.")

    # Step 9: Generate response
    print("\nStep 9: Generate recommendation")

    return (
        f"{student['name']} is eligible "
        f"to register for {course_id} - {course['name']}."
    )


def run_all_tests():

    test_cases = [
        ("S101", "CS401", "Eligible"),
        ("S102", "CS401", "Missing prerequisite"),
        ("S103", "CS401", "Registration hold"),
        ("S101", "CS402", "Course unavailable")
    ]

    print("\nUNIVERSITY AGENT - TESTING ALL CASES")
    print("=" * 55)

    for student_id, course_id, expected in test_cases:

        print("\n\nTEST CASE:", student_id, "+", course_id)
        print("-" * 55)

        result = registration_agent(student_id, course_id)

        print("\nFINAL RESULT")
        print(result)

        print("\nEXPECTED:", expected)


if __name__ == "__main__":
    run_all_tests()

