from students import students
from utils.helpers import highest_score, lowest_score


def display_students():
    """Display all students and their scores."""
    print("Student Scores")
    print("-" * 30)

    for student in students:
        print(f"{student['name']}: {student['score']}")


def main():
    display_students()

    highest = highest_score(students)
    lowest = lowest_score(students)

    print("\nResults")
    print("-" * 30)
    print(
        f"Highest score: {highest['name']} "
        f"({highest['score']})"
    )
    print(
        f"Lowest score: {lowest['name']} "
        f"({lowest['score']})"
    )


if __name__ == "__main__":
    main()
