import csv
from dataclasses import dataclass


@dataclass
class ScheduleItem:
    subject: str
    catalog: str
    section: str
    instructor: str
    days: str
    start_time: str
    end_time: str
    room: str

    @property
    def key(self):
        return (self.subject, self.catalog, self.section)

    @classmethod
    def from_row(cls, row):
        return cls(
            subject=row["Subject"].strip(),
            catalog=row["Catalog"].strip(),
            section=row["Section"].strip(),
            instructor=row["Instructor"].strip(),
            days=row["Days"].strip(),
            start_time=row["Mtg Start"].strip(),
            end_time=row["Mtg End"].strip(),
            room=row["Room"].strip(),
        )

    def __str__(self):
        meeting = (
            f"{self.days} {self.start_time}-{self.end_time}"
            if self.days
            else "Time not listed"
        )
        return (
            f"{self.subject} {self.catalog} {self.section} | "
            f"{self.instructor} | {meeting} | Room {self.room}"
        )


def read_courses(filename):
    """Return course records and the total number of CSV rows read."""
    courses = []
    rows_read = 0

    with open(filename, newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            rows_read += 1

            if row.get("DUP", "").strip():
                continue

            courses.append(ScheduleItem.from_row(row))

    return courses, rows_read
