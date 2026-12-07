# Saves a dated backup of the database as a SQL script.
# The backup contains the CREATE TABLE statements plus an INSERT for every row,
# so running it on an empty database recreates everything.
#
# How to run on its own:
#     python backup_db.py
#
# How to use from another script (after your changes are committed):
#     from backup_db import backup_db
#     backup_db(connection)

import sqlite3
from datetime import datetime
from pathlib import Path

project_folder = Path(__file__).parent
db_path = project_folder / "data" / "recipes.db"
backup_folder = project_folder / "backups"


def backup_db(connection):
    # Step 1: make the backups folder if it doesn't exist yet
    backup_folder.mkdir(exist_ok=True)

    # Step 2: build a dated file name, e.g. recipes_2026-12-01_143005.sql
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    backup_path = backup_folder / f"recipes_{stamp}.sql"

    # Step 3: write out every statement needed to recreate the database
    with open(backup_path, "w") as f:
        for line in connection.iterdump():
            f.write(line + "\n")

    print("Backup saved to", backup_path)


# This part only runs when you run this file directly (python backup_db.py),
# not when another script imports backup_db from it.
if __name__ == "__main__":
    connection = sqlite3.connect(db_path)
    backup_db(connection)
    connection.close()
