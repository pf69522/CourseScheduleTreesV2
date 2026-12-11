from pathlib import Path

from schedule import Schedule


def main():
    filename = Path(__file__).with_name("courses_2023.csv")
    schedule = Schedule()
    schedule.load_csv(filename)

    print("Stored courses:", len(schedule.all_courses()))

    course = schedule.find_exact("AIR", "154", "01HL")
    assert course is not None
    print("Exact match:", course.key)

    matches = schedule.find_courses(subject="CSC", catalog="221")
    assert matches
    print("CSC 221 matches:", len(matches))

    assert schedule.find_courses(subject="ZZZ") == []
    print("Missing subject check passed.")


if __name__ == "__main__":
    main()