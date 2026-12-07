# Recipe Project

A small SQLite database of recipes, plus a script that picks a random recipe and lists the ingredients you'll need to buy.

## Files

| File | Purpose |
|---|---|
| `schema.sql` | Table definitions for the database |
| `run_get_rand.py` | Picks a random recipe, logs the pick, prints its non-staple ingredients, then backs up the database |
| `backup_db.py` | Writes a timestamped SQL dump of the database to `backups/` (used by `run_get_rand.py`; can also be run directly) |
| `data/recipes.db` | The SQLite database (git-ignored) |
| `backups/` | Dated SQL backups, e.g. `recipes_2026-12-07_114448.sql` |

## Database schema

```
recipes ──< recipe_ingredients >── ingredients
   │
   └──< rand_history
```

### `recipes`
One row per recipe.

| Column | Type | Notes |
|---|---|---|
| `id` | INTEGER | Primary key, auto-increment |
| `name` | TEXT | Required, unique |
| `source_url` | TEXT | Optional, unique |
| `instructions` | TEXT | Optional |
| `servings` | INTEGER | Optional |
| `created_at` | TEXT | Defaults to the current UTC time |

### `ingredients`
One row per ingredient, shared across recipes.

| Column | Type | Notes |
|---|---|---|
| `id` | INTEGER | Primary key, auto-increment |
| `name` | TEXT | Required, unique |
| `is_staple` | INTEGER | `1` = pantry staple (always on hand), `0` = needs buying. Defaults to `0` |

### `recipe_ingredients`
Links recipes to ingredients, with the amount used.

| Column | Type | Notes |
|---|---|---|
| `recipe_id` | INTEGER | References `recipes(id)`; rows are deleted when the recipe is deleted |
| `ingredient_id` | INTEGER | References `ingredients(id)` |
| `quantity` | REAL | Optional |
| `unit` | TEXT | Optional, e.g. `g`, `cup` |

Primary key is (`recipe_id`, `ingredient_id`), so an ingredient appears at most once per recipe.

### `rand_history`
A log of every recipe picked by `run_get_rand.py`.

| Column | Type | Notes |
|---|---|---|
| `id` | INTEGER | Primary key, auto-increment. The highest `id` is the latest pick |
| `recipe_id` | INTEGER | The recipe that was picked (not enforced as a foreign key) |
| `created_at` | TEXT | Defaults to the current UTC time |

## Getting a random recipe

```
python run_get_rand.py
```

What it does:

1. Picks one recipe at random, skipping any recipe picked in the last 7 days, and adds it to `rand_history`.
2. Prints the latest pick's **non-staple** ingredients, one row per ingredient: `(recipe_name, ingredient_name, quantity, unit)`.
3. Saves a backup to `backups/`.
4. Commits the changes.

Example output:

```
('Spaghetti', 'Ground Beef', 0.5, 'lb')
('Spaghetti', 'Penne', 1.0, 'box')
Backup saved to .../backups/recipes_2026-12-07_114448.sql
```

## Backups

`run_get_rand.py` saves a backup every time it runs. To make one by hand:

```
python backup_db.py
```

Each backup is a plain SQL script (`CREATE TABLE` statements plus an `INSERT` for every row). To restore, run it against an empty database:

```
sqlite3 data/recipes.db < backups/recipes_YYYY-MM-DD_HHMMSS.sql
```

## Helper scripts

### `build_db.py`
Creates `data/recipes.db` and runs `schema.sql` against it.

```
python build_db.py
```

Safe to re-run: tables that already exist are left as they are. That also means changes to `schema.sql` (e.g. a new column) won't reach an existing database this way.

### `add_recipes.py` and `recipe_intake.json`
Adds every recipe in `recipe_intake.json` to the database, then saves a backup.

```
python add_recipes.py
```

- `recipe_intake.json` is a throwaway input file. Replace its contents with the new recipes each time; the database is the real copy.
- Recipes whose name is already in the database are skipped, so leftovers in the file are harmless.
- New ingredients are added automatically with `is_staple = 0`. Mark staples by hand in the database.

Format of `recipe_intake.json`: a list of recipes like this:

```json
[
    {
        "name": "Spaghetti",
        "source_url": null,
        "instructions": "Brown meat with seasoning. Boil water. Add pasta. Add sauce.",
        "servings": 4,
        "ingredients": [
            {"name": "Penne", "quantity": 1, "unit": "box"},
            {"name": "Ground Beef", "quantity": 0.5, "unit": "lb"}
        ]
    }
]
```

All keys are required. Use `null` for values you don't have.
