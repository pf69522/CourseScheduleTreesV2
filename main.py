from pathlib import Path

from schedule_item import read_courses


def main():
    filename = Path(__file__).with_name("courses_2023.csv")
    courses, rows_read = read_courses(filename)

    print("CSV rows read:", rows_read)
    print("Course records loaded:", len(courses))
    print("First course key:", courses[0].key)


if __name__ == "__main__":
    main()
