import sqlite3
import os

DB_PATH = os.path.abspath("MyDay.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

sample_data = [
    ("Khushi", "Morning Exercise", 15, True, "2026-09-01", None),
    ("Khushi", "Study Python", 25, True, "2026-09-01", None),
    ("Khushi", "Read Book", 10, False, "2026-09-01", None),
    ("Khushi", "Practice SQL", 20, True, "2026-09-01", None),
    ("Khushi", "Walk", 10, True, "2026-09-01", None),
    ("Khushi", "Project Work", 20, True, "2026-09-01", None),

    ("Khushi", "Morning Exercise", 15, True, "2026-09-02", None),
    ("Khushi", "Study Python", 25, True, "2026-09-02", None),
    ("Khushi", "Read Book", 10, True, "2026-09-02", None),
    ("Khushi", "Practice SQL", 20, False, "2026-09-02", None),
    ("Khushi", "Walk", 10, True, "2026-09-02", None),
    ("Khushi", "Project Work", 20, True, "2026-09-02", None),

    ("Khushi", "Morning Exercise", 15, True, "2026-09-03", None),
    ("Khushi", "Study Python", 25, True, "2026-09-03", None),
    ("Khushi", "Read Book", 10, True, "2026-09-03", None),
    ("Khushi", "Practice SQL", 20, True, "2026-09-03", None),
    ("Khushi", "Walk", 10, True, "2026-09-03", None),
    ("Khushi", "Project Work", 20, True, "2026-09-03", None),

    # Golden Day
    ("Khushi", "Morning Exercise", 15, True, "2026-09-04", "Completed everything today! 🌟"),
    ("Khushi", "Study Python", 25, True, "2026-09-04", "Completed everything today! 🌟"),
    ("Khushi", "Read Book", 10, True, "2026-09-04", "Completed everything today! 🌟"),
    ("Khushi", "Practice SQL", 20, True, "2026-09-04", "Completed everything today! 🌟"),
    ("Khushi", "Walk", 10, True, "2026-09-04", "Completed everything today! 🌟"),
    ("Khushi", "Project Work", 20, True, "2026-09-04", "Completed everything today! 🌟"),

    # Blue / Difficult Day
    ("Khushi", "Morning Exercise", 15, False, "2026-09-05", "Today was difficult, but I learned something. 💙"),
    ("Khushi", "Study Python", 25, True, "2026-09-05", "Today was difficult, but I learned something. 💙"),
    ("Khushi", "Read Book", 10, False, "2026-09-05", "Today was difficult, but I learned something. 💙"),
    ("Khushi", "Practice SQL", 20, False, "2026-09-05", "Today was difficult, but I learned something. 💙"),
    ("Khushi", "Walk", 10, True, "2026-09-05", "Today was difficult, but I learned something. 💙"),
    ("Khushi", "Project Work", 20, False, "2026-09-05", "Today was difficult, but I learned something. 💙"),


    ("Aradhana", "Exercise", 20, True, "2026-09-01", None),
    ("Aradhana", "Study", 30, True, "2026-09-01", None),
    ("Aradhana", "Reading", 15, False, "2026-09-01", None),
    ("Aradhana", "Coding", 25, True, "2026-09-01", None),
    ("Aradhana", "Meditation", 10, True, "2026-09-01", None),

    ("Aradhana", "Exercise", 20, True, "2026-09-02", None),
    ("Aradhana", "Study", 30, True, "2026-09-02", None),
    ("Aradhana", "Reading", 15, True, "2026-09-02", None),
    ("Aradhana", "Coding", 25, True, "2026-09-02", None),
    ("Aradhana", "Meditation", 10, False, "2026-09-02", None),

    ("Aradhana", "Exercise", 20, True, "2026-09-03", None),
    ("Aradhana", "Study", 30, False, "2026-09-03", None),
    ("Aradhana", "Reading", 15, True, "2026-09-03", None),
    ("Aradhana", "Coding", 25, True, "2026-09-03", None),
    ("Aradhana", "Meditation", 10, True, "2026-09-03", None),

    # Golden Day
    ("Aradhana", "Exercise", 20, True, "2026-09-04", "Perfect day! Keep going! 🎉"),
    ("Aradhana", "Study", 30, True, "2026-09-04", "Perfect day! Keep going! 🎉"),
    ("Aradhana", "Reading", 15, True, "2026-09-04", "Perfect day! Keep going! 🎉"),
    ("Aradhana", "Coding", 25, True, "2026-09-04", "Perfect day! Keep going! 🎉"),
    ("Aradhana", "Meditation", 10, True, "2026-09-04", "Perfect day! Keep going! 🎉"),

    # Blue Day
    ("Aradhana", "Exercise", 20, False, "2026-09-05", "Not my best day, but I will try again tomorrow. 💙"),
    ("Aradhana", "Study", 30, True, "2026-09-05", "Not my best day, but I will try again tomorrow. 💙"),
    ("Aradhana", "Reading", 15, False, "2026-09-05", "Not my best day, but I will try again tomorrow. 💙"),
    ("Aradhana", "Coding", 25, False, "2026-09-05", "Not my best day, but I will try again tomorrow. 💙"),
    ("Aradhana", "Meditation", 10, True, "2026-09-05", "Not my best day, but I will try again tomorrow. 💙"),


    ("Amit", "Exercise", 20, True, "2026-09-01", None),
    ("Amit", "Study", 30, True, "2026-09-01", None),
    ("Amit", "Reading", 15, True, "2026-09-01", None),
    ("Amit", "Coding", 25, False, "2026-09-01", None),
    ("Amit", "Walk", 10, True, "2026-09-01", None),

    ("Amit", "Exercise", 20, True, "2026-09-02", None),
    ("Amit", "Study", 30, False, "2026-09-02", None),
    ("Amit", "Reading", 15, True, "2026-09-02", None),
    ("Amit", "Coding", 25, True, "2026-09-02", None),
    ("Amit", "Walk", 10, True, "2026-09-02", None),

    ("Amit", "Exercise", 20, False, "2026-09-03", None),
    ("Amit", "Study", 30, True, "2026-09-03", None),
    ("Amit", "Reading", 15, True, "2026-09-03", None),
    ("Amit", "Coding", 25, True, "2026-09-03", None),
    ("Amit", "Walk", 10, True, "2026-09-03", None),

    # Golden Day
    ("Amit", "Exercise", 20, True, "2026-09-04", "You did it! What a golden day! ✨"),
    ("Amit", "Study", 30, True, "2026-09-04", "You did it! What a golden day! ✨"),
    ("Amit", "Reading", 15, True, "2026-09-04", "You did it! What a golden day! ✨"),
    ("Amit", "Coding", 25, True, "2026-09-04", "You did it! What a golden day! ✨"),
    ("Amit", "Walk", 10, True, "2026-09-04", "You did it! What a golden day! ✨"),

    # Blue Day
    ("Amit", "Exercise", 20, False, "2026-09-05", "Things did not go as planned today. 💙"),
    ("Amit", "Study", 30, False, "2026-09-05", "Things did not go as planned today. 💙"),
    ("Amit", "Reading", 15, True, "2026-09-05", "Things did not go as planned today. 💙"),
    ("Amit", "Coding", 25, False, "2026-09-05", "Things did not go as planned today. 💙"),
    ("Amit", "Walk", 10, True, "2026-09-05", "Things did not go as planned today. 💙"),


    ("Aman", "Exercise", 20, True, "2026-09-01", None),
    ("Aman", "Study", 30, True, "2026-09-01", None),
    ("Aman", "Reading", 15, False, "2026-09-01", None),
    ("Aman", "Coding", 25, True, "2026-09-01", None),
    ("Aman", "Walk", 10, True, "2026-09-01", None),

    ("Aman", "Exercise", 20, True, "2026-09-02", None),
    ("Aman", "Study", 30, True, "2026-09-02", None),
    ("Aman", "Reading", 15, True, "2026-09-02", None),
    ("Aman", "Coding", 25, False, "2026-09-02", None),
    ("Aman", "Walk", 10, True, "2026-09-02", None),

    ("Aman", "Exercise", 20, False, "2026-09-03", None),
    ("Aman", "Study", 30, True, "2026-09-03", None),
    ("Aman", "Reading", 15, True, "2026-09-03", None),
    ("Aman", "Coding", 25, True, "2026-09-03", None),
    ("Aman", "Walk", 10, False, "2026-09-03", None),

    # Golden Day
    ("Aman", "Exercise", 20, True, "2026-09-04", "100% completed! Amazing! 🏆"),
    ("Aman", "Study", 30, True, "2026-09-04", "100% completed! Amazing! 🏆"),
    ("Aman", "Reading", 15, True, "2026-09-04", "100% completed! Amazing! 🏆"),
    ("Aman", "Coding", 25, True, "2026-09-04", "100% completed! Amazing! 🏆"),
    ("Aman", "Walk", 10, True, "2026-09-04", "100% completed! Amazing! 🏆"),

    # Blue Day
    ("Aman", "Exercise", 20, True, "2026-09-05", "A difficult day, but progress still matters. 💙"),
    ("Aman", "Study", 30, False, "2026-09-05", "A difficult day, but progress still matters. 💙"),
    ("Aman", "Reading", 15, False, "2026-09-05", "A difficult day, but progress still matters. 💙"),
    ("Aman", "Coding", 25, False, "2026-09-05", "A difficult day, but progress still matters. 💙"),
    ("Aman", "Walk", 10, True, "2026-09-05", "A difficult day, but progress still matters. 💙"),
]


# cursor.execute("""
# CREATE TABLE IF NOT EXISTS daymaker (
#     Name TEXT,
#     Task TEXT,
#     Weight INTEGER,
#     Status BOOLEAN,
#     Date DATE,
#     Msg TEXT
# )
# """)

# cursor.executemany("""
# INSERT INTO daymaker
# (Name, Task, Weight, Status, Date, Msg)
# VALUES (?, ?, ?, ?, ?, ?)
# """, sample_data)

# conn.commit()

cursor.execute("""
Select * from daymaker
""")
conn.commit()
print(cursor.fetchall())