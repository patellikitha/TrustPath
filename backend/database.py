
import sqlite3


def connect_database():
    connection = sqlite3.connect("trustpath.db")
    return connection


def create_tables():
    connection = connect_database()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS policies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_ip TEXT,
            port INTEGER,
            action TEXT
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_tables()
    print("TrustPath database created successfully!")
