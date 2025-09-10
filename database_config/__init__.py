import sqlite3
import json

class DatabaseConfig:

    def __init__(self):
        self.connectionDB = sqlite3.connect('ibatan.db')
        self.cursor = self.connectionDB.cursor()

    def make_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT,
            word_attributes TEXT
        )
    """)
        self.connectionDB.commit()
    
    def insert_word(self, page_data):
        self.cursor.execute(
            "INSERT INTO words (word, word_attributes) VALUES (?, ?)",
            (page_data[0]["title"], json.dumps(page_data[1]))
        )
        self.connectionDB.commit()
        
    def close(self):
        self.cursor.close()
        self.connectionDB.close()