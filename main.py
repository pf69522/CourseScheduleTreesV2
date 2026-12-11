import csv
from pathlib import Path

from schedule import Schedule


def display_courses(courses):
    if not courses:
        print("No matching courses.")
        return

    for course in courses:
        print(course)

    print(f"\nCourses shown: {len(courses)}")


def main():
    filename = Path(__file__).with_name("courses_2023.csv")
    schedules = {}

    try:
        for backend in ("BST", "AVL"):
            schedule = Schedule(backend)
            schedule.load_csv(filename)
            schedules[backend] = schedule
    except (OSError, UnicodeError, csv.Error, KeyError, ValueError) as error:
        print(f"Could not load the course schedule: {error}")
        return

    backend = "BST"

    while True:
        schedule = schedules[backend]

        print(f"\nCourse Schedule — {backend}")
        print("1. View all courses")
        print("2. Search by subject")
        print("3. Search by subject and catalog")
        print("4. Search for an exact section")
        print("5. Search by instructor")
        print("6. Switch between BST and AVL")
        print("7. Display tree height")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_courses(schedule.all_courses())

        elif choice == "2":
            subject = input("Subject, such as CSC: ")
            display_courses(schedule.find_courses(subject=subject))

        elif choice == "3":
            subject = input("Subject: ")
            catalog = input("Catalog number: ")
            display_courses(
                schedule.find_courses(subject=subject, catalog=catalog)
            )

        elif choice == "4":
            subject = input("Subject: ")
            catalog = input("Catalog number: ")
            section = input("Section: ")
            course = schedule.find_exact(subject, catalog, section)
            display_courses([course] if course is not None else [])

        elif choice == "5":
            instructor = input("Instructor name or part of a name: ")
            display_courses(schedule.find_courses(instructor=instructor))

        elif choice == "6":
            backend = "AVL" if backend == "BST" else "BST"
            print(f"Switched to {backend}.")

        elif choice == "7":
            print(f"{backend} tree height: {schedule.height()}")
            print(f"CSV rows read: {schedule.rows_read}")
            print(f"Unique courses stored: {len(schedule.all_courses())}")

        elif choice == "0":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()