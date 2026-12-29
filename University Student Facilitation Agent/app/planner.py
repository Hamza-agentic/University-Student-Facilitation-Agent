
def create_plan():

    tasks = [
        "identify_student",
        "retrieve_transcript",
        "retrieve_course",
        "retrieve_policy",
        "check_prerequisites",
        "check_restrictions",
        "check_availability",
        "determine_eligibility",
        "generate_response"
    ]

    return tasks


def forward_planning(student, course):

    print("\nFORWARD PLANNING")

    print("Current state:", student)

    print("Step 1: Retrieve transcript")

    print("Step 2: Retrieve course prerequisites")

    completed = student["completed_courses"]
    required = course["prerequisites"]

    missing = [
        item for item in required
        if item not in completed
    ]

    print("Step 3: Check prerequisite completion")
    print("Missing prerequisites:", missing)

    print("Step 4: Check registration restrictions")
    print("Registration hold:", student["registration_hold"])

    print("Step 5: Determine eligibility")

    return missing


def backward_planning(student, course):

    required_conditions = [
        "prerequisites_completed",
        "no_registration_hold",
        "course_available"
    ]

    print("\nBACKWARD PLANNING")
    print("Goal: Student registration eligibility")

    for condition in required_conditions:
        print("Required condition:", condition)

    return required_conditions

