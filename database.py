import sqlite3

class Database:
    # Constructor - database connect karo aur table banao
    def __init__(self, db_path="contacts.db"):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.create_table()

    # Contacts table banao agar pehle se nahi hai
    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                name    TEXT NOT NULL,
                phone   TEXT NOT NULL,
                email   TEXT,
                address TEXT
            )
        """)
        self.conn.commit()

    # Naya contact add karo
    def add_contact(self, name, phone, email, address):
        self.cursor.execute(
            "INSERT INTO contacts (name, phone, email, address) VALUES (?, ?, ?, ?)",
            (name, phone, email, address)
        )
        self.conn.commit()

    # Saray contacts lao
    def get_all(self):
        self.cursor.execute("SELECT * FROM contacts ORDER BY name")
        return self.cursor.fetchall()

    # Name ya phone se search karo
    def search(self, keyword):
        self.cursor.execute(
            "SELECT * FROM contacts WHERE name LIKE ? OR phone LIKE ?",
            (f"%{keyword}%", f"%{keyword}%")
        )
        return self.cursor.fetchall()

    # Contact update karo
    def update_contact(self, contact_id, name, phone, email, address):
        self.cursor.execute(
            "UPDATE contacts SET name=?, phone=?, email=?, address=? WHERE id=?",
            (name, phone, email, address, contact_id)
        )
        self.conn.commit()

    # Contact delete karo
    def delete_contact(self, contact_id):
        self.cursor.execute("DELETE FROM contacts WHERE id=?", (contact_id,))
        self.conn.commit()

    # Connection band karo
    def close(self):
        self.conn.close()
