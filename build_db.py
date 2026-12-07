# Builds the database by running everything in schema.sql.
#
# How to run:
#     python build_db.py

import sqlite3
from pathlib import Path

# The folder this script lives in (recipe_project).
# Building paths from here means the script works no matter
# which folder your terminal is sitting in.
project_folder = Path(__file__).parent

schema_path = project_folder / "schema.sql"
data_folder = project_folder / "data"
db_path = data_folder / "recipes.db"

# Step 1: make the data folder if it doesn't exist yet
data_folder.mkdir(exist_ok=True)

# Step 2: read the SQL out of schema.sql
schema = schema_path.read_text()
# read_text() is a shortcut. Behind the scenes it does the same as:
#     schema_file = open(schema_path)   # open the file, get a file object
#     schema = schema_file.read()       # read the whole file into a string
#     schema_file.close()               # close the file when done

# Step 3: open the database (SQLite creates the file if it doesn't exist)
connection = sqlite3.connect(db_path)

# Step 4: run the SQL (executescript can run MANY statements at once)
cursor = connection.cursor()
cursor.executescript(schema)

# Step 5: save the changes and close the database
connection.commit()
connection.close()

print("Database built at", db_path)
