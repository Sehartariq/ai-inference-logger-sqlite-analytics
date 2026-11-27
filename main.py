# main.py
import sqlite3

# Connect to a local database file (create it if missing).
connection = sqlite3.connect("ai_events.db")

# Create a cursor to execute SQL commands.
cursor = connection.cursor()

print("Connected to SQLite successfully.")

# Close the connection after database operations.
connection.close()