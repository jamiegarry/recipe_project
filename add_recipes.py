# Adds every recipe listed in recipe_intake.json to the database.
# recipe_intake.json is a throwaway input: the database is the real copy.
# Recipes already in the database (same name) are skipped,
# so it's safe to run this again with old recipes still in the file.
#
# How to run:
#     python add_recipes.py

import json
import sqlite3
from pathlib import Path

from backup_db import backup_db

project_folder = Path(__file__).parent
intake_path = project_folder / "recipe_intake.json"
db_path = project_folder / "data" / "recipes.db"


def add_recipe(connection, recipe):
    cursor = connection.cursor()

    # Step 1: skip it if a recipe with this name is already saved
    cursor.execute("SELECT id FROM recipes WHERE name = ?", (recipe["name"],))
    if cursor.fetchone() is not None:
        print("Skipped (already added):", recipe["name"])
        return

    # Step 2: add the recipe and remember the id SQLite gave it
    cursor.execute(
        "INSERT INTO recipes (name, source_url, instructions, servings) VALUES (?, ?, ?, ?)",
        (recipe["name"], recipe["source_url"], recipe["instructions"], recipe["servings"]),
    )
    recipe_id = cursor.lastrowid

    # Step 3: add each ingredient and link it to the recipe
    for item in recipe["ingredients"]:
        # Add the ingredient if it's new (OR IGNORE = do nothing if the name exists)
        cursor.execute("INSERT OR IGNORE INTO ingredients (name) VALUES (?)", (item["name"],))

        # Look up the ingredient's id, whether it was just added or already there
        cursor.execute("SELECT id FROM ingredients WHERE name = ?", (item["name"],))
        ingredient_id = cursor.fetchone()[0]

        cursor.execute(
            "INSERT INTO recipe_ingredients (recipe_id, ingredient_id, quantity, unit) VALUES (?, ?, ?, ?)",
            (recipe_id, ingredient_id, item["quantity"], item["unit"]),
        )

    # Step 4: save. If anything above failed, we never get here,
    # so a half-added recipe is never saved.
    connection.commit()
    print("Added:", recipe["name"])


connection = sqlite3.connect(db_path)
connection.execute("PRAGMA foreign_keys = ON")

# recipe_intake.json holds a list of recipes. Add each one in order.
recipes = json.loads(intake_path.read_text())
for recipe in recipes:
    add_recipe(connection, recipe)

backup_db(connection)
connection.close()
