-- insert into recipes (name, source_url, instructions, servings)
-- values 
--     (
--         'Peanut Butter and Jelly Sandwhich', 
--         null, 
--         'Spread jelly on one slice of bread, and peanut butter on another. Repeat four times.',
--         4
--     ),
--     (
--         'Dirty Rice',
--         null,
--         'Chop pepper. Brown meat. Fill pan with 3 cups of water and add mix. Bring to boil with lid, then add pepper and simmer for 25 minutes.',
--         4
--     ),
--     (
--         'Baked Chicken with Rice and Frozen Vegetables',
--         null,
--         'Turn on Rice cooker and preheat oven to 325. Season chicken and place in oven for one hour. Microwave frozen vegetables.',
--         4
--     )
-- ;

-- insert into ingredients(name)
-- values
--     ("Uncle Ben's Dirty Rice"),
--     ('Green Bell Pepper'),
--     ('Water'),
--     ('Chicken Breast'),
--     ('Ground Beef'),
--     ('Frozen Mixed Vegetables'),
--     ('White Rice'),
--     ('Peanut Butter'),
--     ('Strawberry Jelly')

-- insert into recipe_ingredients (recipe_id, ingredient_id, quantity, unit)
-- values
--     -- 1: Peanut Butter and Jelly Sandwhich (4 servings)
--     (1, 8, 8, 'tbsp'),    -- Peanut Butter
--     (1, 9, 8, 'tbsp'),    -- Strawberry Jelly
--
--     -- 2: Dirty Rice (4 servings)
--     (2, 1, 1, 'box'),     -- Uncle Ben's Dirty Rice
--     (2, 2, 1, 'whole'),   -- Green Bell Pepper
--     (2, 3, 3, 'cup'),     -- Water
--     (2, 5, 1, 'lb'),      -- Ground Beef
--
--     -- 3: Baked Chicken with Rice and Frozen Vegetables (4 servings)
--     (3, 4, 2, 'lb'),      -- Chicken Breast
--     (3, 7, 2, 'cup'),     -- White Rice (uncooked)
--     (3, 6, 16, 'oz')      -- Frozen Mixed Vegetables
-- ;

-- Show every recipe with its ingredients
select recipes.name, ingredients.name, recipe_ingredients.quantity, recipe_ingredients.unit
from recipe_ingredients
join recipes on recipes.id = recipe_ingredients.recipe_id
join ingredients on ingredients.id = recipe_ingredients.ingredient_id
order by recipes.id;
