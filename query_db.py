import sqlite3

def query_facilities():
    try:
        conn = sqlite3.connect("facilities.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM facilities LIMIT 5")
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        print("Columns:", columns)
        for row in rows:
            print(row)
        conn.close()
    except sqlite3.Error as e:
        print(f"Database error: {e}")

if __name__ == "__main__":
    query_facilities()