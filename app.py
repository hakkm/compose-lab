from flask import Flask
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "db"),
        database=os.getenv("POSTGRES_DB", "demo"),
        user=os.getenv("POSTGRES_USER", "user1"),
        password=os.getenv("POSTGRES_PASSWORD", "pass123"),
    )

@app.route("/")
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()[0]
    cur.close()
    conn.close()
    return f"Connected to PostgreSQL!<br><br>Database version:<br>{version}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

