# Foodly | Recipe Matching by Ingredient

What can you cook with what you already have? Foodly compares ingredient IDs against each recipe and offers two ways to search.

## Example

Suppose you select tomato, onion and rice. A recipe containing all three passes the strict filter. A recipe containing tomato and onion scores 66% because the ranking function truncates the percentage.

## How matching works

- `getMeals` returns recipes containing every requested ingredient.
- `getMeals2` ranks recipes by the number of requested ingredients missing and returns up to ten matches.
- An empty selection returns an empty list.

The score measures how many selected ingredients a recipe uses. A 100% match can still require extra ingredients.

## Try the Flask endpoint

[main.py](main.py) exposes the ranked search at `POST /`. The request accepts ingredient IDs from [ingredients.json](files/ingredients.json), rather than free-form ingredient names.

Review [mongo.py](mongo.py) and the local settings before starting the app. From the repository root, use a Python virtual environment and run the following commands.

```bash
python -m pip install -r requerments.txt
python -m flask --app main run
```

In another terminal, try a single ingredient.

```bash
curl -X POST http://127.0.0.1:5000/ -H 'Content-Type: application/json' -d '{"ingredients":[1]}'
```

A successful match returns `valid` set to `true` and a `meals` list. An empty selection returns `{"valid":false}` from the route. To change how recipes are scored, start with [Food.py](Food.py) and compare the results on the same set of IDs.

---

**Topics** · [python](https://github.com/topics/python) · [flask](https://github.com/topics/flask) · [recipe-search](https://github.com/topics/recipe-search) · [recommendation-system](https://github.com/topics/recommendation-system) · [food](https://github.com/topics/food)
