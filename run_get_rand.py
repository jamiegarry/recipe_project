import sqlite3
from pathlib import Path
from backup_db import backup_db

project_folder = Path(__file__).parent
db_path = project_folder / "data" / "recipes.db"

connection = sqlite3.connect(db_path)
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()

# pick a random recipe that was not picked in last 7 days and write to history table
cursor.execute(
    """
    INSERT INTO rand_history (recipe_id)
	select
		id
	from recipes
	where id NOT IN (
		select recipe_id
		from rand_history
		where created_at >= datetime('now', '-7 days')
	)
	order by random()
    limit 1;
    """
)

# return non-staple ingredients for most recent pick in history table
cursor.execute(
    """
    select
        r.name as recipe_name,
        i.name as ingredient_name,
        ri.quantity as ingredient_quantity,
        ri.unit as ingredient_quantity_unit
    from rand_history h
    inner join recipes r
        on h.recipe_id = r.id
    inner join recipe_ingredients ri
        on r.id = ri.recipe_id
    inner join ingredients i
        on ri.ingredient_id = i.id
    where 
        h.id = (select max(id) from rand_history)
        and i.is_staple = 0
;
    """
)

rows = cursor.fetchall()
for row in rows:
    print(row)

backup_db(connection)

connection.commit()
connection.close()