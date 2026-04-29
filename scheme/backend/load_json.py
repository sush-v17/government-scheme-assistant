import json
import sqlite3

def load_data():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    with open("data.json", "r", encoding="utf-8") as f:
        schemes = json.load(f)
        
    for scheme in schemes:
        cursor.execute("""
            INSERT INTO schemes (name, eligibility, benefits, documents, category)
            VALUES (?, ?, ?, ?, ?)
        """, (
            scheme.get("scheme", ""),
            scheme.get("eligibility", ""),
            scheme.get("benefits", ""),
            scheme.get("documents", ""),
            scheme.get("category", "")
        ))
        
    conn.commit()
    conn.close()
    print("Successfully loaded schemes from data.json into the database!")

if __name__ == "__main__":
    load_data()
