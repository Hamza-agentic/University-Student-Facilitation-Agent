
def replan(student, course, all_courses):
    print("\nREPLANNING")

    if course["available"]:
        print("Original course is available.")
        return [course]

    print("Original plan is invalid.")
    print("Reason: Course is unavailable.")
    print("Searching for alternative courses...")

    alternatives = []

    completed = student["completed_courses"]
    failed = student.get("failed_courses", [])

    for course_id, alternative in all_courses.items():

        # Skip unavailable courses
        if not alternative["available"]:
            continue

        # Skip courses already completed or failed
        if course_id in completed or course_id in failed:
            continue

        # Check prerequisites
        missing = [
            prereq
            for prereq in alternative["prerequisites"]
            if prereq not in completed
        ]

        if not missing:
            alternatives.append({
                "course_id": course_id,
                "name": alternative["name"]
            })

    print("Available eligible alternatives:", alternatives)

    return alternatives

