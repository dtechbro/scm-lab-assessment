def highest_score(students):
    """Return the student with the highest score."""
    if not students:
        return None

    return max(students, key=lambda student: student["score"])


def lowest_score(students):
    """Return the student with the lowest score."""
    if not students:
        return None

    return min(students, key=lambda student: student["score"])
