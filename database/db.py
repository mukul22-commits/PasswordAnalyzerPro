import sqlite3

conn = sqlite3.connect(
    "database/history.db",
    check_same_thread=False
)

cur = conn.cursor()

cur.execute("""

CREATE TABLE IF NOT EXISTS history(

id INTEGER PRIMARY KEY AUTOINCREMENT,

timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,

entropy REAL,

score INTEGER,

length INTEGER,

crack_time TEXT

)

""")

conn.commit()


def save_history(

        entropy,

        score,

        length,

        crack_time

):

    cur.execute(

        """

        INSERT INTO history(

        entropy,

        score,

        length,

        crack_time

        )

        VALUES(

        ?,?,?,?

        )

        """,

        (

            entropy,

            score,

            length,

            crack_time

        )

    )

    conn.commit()


def get_history():

    cur.execute("""
        SELECT
            id,
            timestamp,
            entropy,
            score,
            length,
            crack_time
        FROM history
        ORDER BY id DESC
    """)

    return cur.fetchall()