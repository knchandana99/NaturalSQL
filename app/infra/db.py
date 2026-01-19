import sqlite3


DB_PATH = "user.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    age INTEGER,
    department TEXT,
    salary REAL
    )""")


    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.executemany(
        "INSERT INTO users (name,email,age,department,salary) VALUES (?,?,?,?,?)",
        [
        ("Alice","a@x.com",28,"Engineering",90000),
        ("Bob","b@x.com",35,"Engineering",100000),
        ("Carol","c@x.com",42,"HR",80000),
        ("David","d@x.com",30,"HR",85000),
        ("Eve","e@x.com",38,"Engineering",110000)
        ]
        )
    conn.commit()
    conn.close()




def execute(sql, params):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute(sql, params)
    return [dict(r) for r in cur.fetchall()]