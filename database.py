
import sqlite3
import os

# Database location
DB_PATH = os.path.join("data", "skills.db")


def get_connection():
    """Create a connection to the SQLite database."""
    os.makedirs("data", exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the required database tables."""

    connection = get_connection()
    cursor = connection.cursor()

    # Table 1: Store student skills
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill_name TEXT NOT NULL UNIQUE,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table 2: Store assessment history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill_id INTEGER NOT NULL,
            score REAL NOT NULL,
            assessment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            notes TEXT,
            FOREIGN KEY (skill_id) REFERENCES skills(id)
        )
    """)

    connection.commit()
    connection.close()


def add_skill(skill_name, category):
    """Add a new skill to the database."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO skills (skill_name, category) VALUES (?, ?)",
            (skill_name, category)
        )
        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def get_all_skills():
    """Retrieve all stored skills."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM skills ORDER BY skill_name")
    skills = cursor.fetchall()

    connection.close()
    return skills


def add_assessment(skill_id, score, notes=""):
    """Save a new assessment result."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO assessments (skill_id, score, notes)
        VALUES (?, ?, ?)
        """,
        (skill_id, score, notes)
    )

    connection.commit()
    connection.close()


def get_assessments(skill_id):
    """Retrieve assessment history for a particular skill."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM assessments
        WHERE skill_id = ?
        ORDER BY assessment_date
        """,
        (skill_id,)
    )

    assessments = cursor.fetchall()

    connection.close()
    return assessments


def get_all_assessments():
    """Retrieve all assessment records."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            assessments.id,
            skills.skill_name,
            assessments.score,
            assessments.assessment_date,
            assessments.notes
        FROM assessments
        JOIN skills ON assessments.skill_id = skills.id
        ORDER BY assessments.assessment_date
    """)

    records = cursor.fetchall()

    connection.close()
    return records
