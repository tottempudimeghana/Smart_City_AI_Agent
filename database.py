import sqlite3

DATABASE = "smart_city.db"


def create_database():
    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT UNIQUE,
            citizen_name TEXT,
            complaint TEXT,
            category TEXT,
            priority TEXT,
            department TEXT,
            location TEXT,
            ai_analysis TEXT,
            recommended_action TEXT,
            status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_complaint(data):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints (
            complaint_id,
            citizen_name,
            complaint,
            category,
            priority,
            department,
            location,
            ai_analysis,
            recommended_action,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["complaint_id"],
        data["citizen_name"],
        data["complaint"],
        data["category"],
        data["priority"],
        data["department"],
        data["location"],
        data["ai_analysis"],
        data["recommended_action"],
        data["status"]
    ))

    conn.commit()
    conn.close()


def get_all_complaints():

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM complaints
        ORDER BY created_at DESC
    """)

    complaints = cursor.fetchall()

    conn.close()

    return complaints