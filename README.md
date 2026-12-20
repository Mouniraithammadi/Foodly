# Foodly | Recipe Matching by Ingredient

What can you cook with what you already have? Foodly compares ingredient IDs against each recipe and offers two ways to search.

## Example

Suppose you select tomato, onion and rice. A recipe containing all three passes the strict filter. A recipe containing tomato and onion scores 66% because the ranking function truncates the percentage.

## How matching works

- `getMeals` returns recipes containing every requested ingredient.
- `getMeals2` ranks recipes by the number of requested ingredients missing and returns up to ten matches.
- An empty selection returns an empty list.

The score measures how many selected ingredients a recipe uses. A 100% match can still require extra ingredients.
