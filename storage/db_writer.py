import sqlite3

def save_to_db(books, database_name):
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
                   title TEXT,
                   price TEXT,
                   availability TEXT,
                   rating TEXT
                   )
            """)
    
    cursor.executemany(
        "INSERT INTO books VALUES (?, ?, ?, ?)",
        [(b.title, b.price, b.availability, b.rating) for b in books]
    )

    conn.commit()
    conn.close()
    print(f"Data successfully saved in {database_name}")


