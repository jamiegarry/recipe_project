# Runs the SQL in insert_data.sql and prints the results.
#
# How to run:
#     python run_insert_data.py

import sqlite3
from pathlib import Path

from backup_db import backup_db

# The folder this script lives in (recipe_project).
# Building paths from here means the script works no matter
# which folder your terminal is sitting in.
project_folder = Path(__file__).parent

query_path = project_folder / "insert_data.sql"
db_path = project_folder / "data" / "recipes.db"

# Step 1: read the SQL out of insert_data.sql
sql = query_path.read_text()

# Step 2: open the database
connection = sqlite3.connect(db_path)

# SQLite ignores REFERENCES / ON DELETE CASCADE unless you turn this on
connection.execute("PRAGMA foreign_keys = ON")

# Step 3: run the SQL (only ONE statement at a time)
cursor = connection.cursor()
cursor.execute(sql)

# Step 4: print every row that came back
# (for INSERT / UPDATE / DELETE there are no rows, so nothing prints)
rows = cursor.fetchall()
for row in rows:
    print(row)

# Step 5: save any changes
connection.commit()

# Step 6: save a dated backup of the database, then close it
backup_db(connection)
connection.close()
