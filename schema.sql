CREATE TABLE IF NOT EXISTS recipes (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL UNIQUE,
    source_url   TEXT UNIQUE,
    instructions TEXT,
    servings     INTEGER,
    created_at   TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS ingredients (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL UNIQUE,
    is_staple INTEGER NOT NULL DEFAULT 0,
    walmart_item_id TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS recipe_ingredients (
    recipe_id   INTEGER NOT NULL REFERENCES recipes(id) ON DELETE CASCADE,
    ingredient_id   INTEGER NOT NULL REFERENCES ingredients(id),
    quantity    REAL,
    unit    TEXT,
    PRIMARY KEY (recipe_id, ingredient_id)         
);

CREATE TABLE IF NOT EXISTS rand_history (
    recipe_id INTEGER,
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at   TEXT NOT NULL DEFAULT (datetime('now'))
);
