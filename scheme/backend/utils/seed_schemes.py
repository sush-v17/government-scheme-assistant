import sqlite3

schemes = [
    ("PMMVY", "Pregnant women above 19 years", "₹5000 financial support", "Aadhaar, Bank passbook", "Women"),
    ("PM-KISAN", "Small farmers", "₹6000/year income support", "Land records", "Farmers"),
    ("Ayushman Bharat", "Low-income families", "Free health insurance", "Aadhaar", "Health")
]

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.executemany("""
INSERT INTO schemes (name, eligibility, benefits, documents, category)
VALUES (?, ?, ?, ?, ?)
""", schemes)

conn.commit()
conn.close()

print("Schemes inserted")