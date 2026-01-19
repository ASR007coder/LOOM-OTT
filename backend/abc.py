import sqlite3
import os

# 1. Find the database file
db_path = "sql_app.db" # Or "database.db" - check your backend folder for the .db file
if not os.path.exists(db_path):
    print(f"Error: Could not find {db_path} in this folder!")
    exit()

# 2. Connect directly via SQLite
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("\n--- 🟢 USER TABLE ---")
cursor.execute("SELECT id, first_name, phone FROM users")
for row in cursor.fetchall():
    print(f"ID: {row[0]} | Name: {row[1]} | Phone: {row[2]}")

print("\n--- 🔴 SUBSCRIPTION TABLE ---")
try:
    cursor.execute("SELECT user_id, plan_name, is_active, order_id FROM subscriptions")
    rows = cursor.fetchall()
    if not rows:
        print("Table is empty (0 users subscribed)")
    for row in rows:
        status = "✅ ACTIVE" if row[2] else "❌ INACTIVE"
        print(f"UserID: {row[0]} | Plan: {row[1]} | Status: {status} | Order: {row[3]}")
except Exception as e:
    print(f"Could not read subscriptions: {e}")

conn.close()