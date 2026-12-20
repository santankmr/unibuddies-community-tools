"""Seed the local catalogue with fictional records for controlled demos."""

from .database import connect, initialise

DEMO_RESOURCES = [
    {
        "title": "Demo: Introduction to Microeconomics — Practice Set",
        "description": "Fictional demo entry for testing resource discovery. No real file is attached.",
        "subject": "Economics",
        "institution": "Demo University",
        "course": "B.Com (Demo)",
        "semester": "Semester 1",
        "source_channel": "Demo dataset",
        "url": "",
    },
    {
        "title": "Demo: Business Law — Contract Basics",
        "description": "Fictional demo entry for testing subject filters and search.",
        "subject": "Business Law",
        "institution": "Demo University",
        "course": "B.Com (Demo)",
        "semester": "Semester 2",
        "source_channel": "Demo dataset",
        "url": "",
    },
    {
        "title": "Demo: Financial Accounting — Revision Outline",
        "description": "Fictional metadata-only record; it does not contain academic course material.",
        "subject": "Accounting",
        "institution": "Sample College",
        "course": "B.Com (Demo)",
        "semester": "Semester 1",
        "source_channel": "Demo dataset",
        "url": "",
    },
    {
        "title": "Demo: Business Statistics — Formula Topics",
        "description": "Synthetic listing for usability testing. No student information is included.",
        "subject": "Business Statistics",
        "institution": "Sample College",
        "course": "B.Com (Demo)",
        "semester": "Semester 3",
        "source_channel": "Demo dataset",
        "url": "",
    },
    {
        "title": "Demo: Marketing Management — Topic Guide",
        "description": "Fictional resource catalogue entry for testing text search.",
        "subject": "Marketing",
        "institution": "Demo University",
        "course": "B.Com (Demo)",
        "semester": "Semester 4",
        "source_channel": "Demo dataset",
        "url": "",
    },
]


def seed_demo_data() -> int:
    """Insert missing demo rows and return the number added."""
    initialise()
    inserted = 0
    with connect() as db:
        for resource in DEMO_RESOURCES:
            exists = db.execute(
                "SELECT id FROM resources WHERE title = ? AND source_channel = ?",
                (resource["title"], resource["source_channel"]),
            ).fetchone()
            if exists:
                continue
            db.execute(
                """
                INSERT INTO resources
                    (title, description, subject, institution, course,
                     semester, source_channel, url)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    resource["title"],
                    resource["description"],
                    resource["subject"],
                    resource["institution"],
                    resource["course"],
                    resource["semester"],
                    resource["source_channel"],
                    resource["url"],
                ),
            )
            inserted += 1
    return inserted


if __name__ == "__main__":
    count = seed_demo_data()
    print(f"Added {count} synthetic demo resources.")
