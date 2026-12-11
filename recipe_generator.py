#!/usr/bin/env python3
"""Recipe Generator - random, cookable recipes from real ingredients and steps."""
import argparse, random

RECIPES = [
    {"name": "Garlic Butter Pasta", "cuisine": "Italian", "time": 20,
     "ingredients": ["200g pasta", "3 cloves garlic", "2 tbsp butter", "chilli flakes", "parmesan", "salt"],
     "steps": ["Boil pasta in salted water until al dente.", "Melt butter, fry garlic until golden.",
               "Toss pasta in the garlic butter.", "Top with chilli flakes and parmesan. Serve hot."]},
    {"name": "Veggie Fried Rice", "cuisine": "Asian", "time": 15,
     "ingredients": ["2 cups cooked rice", "1 cup mixed vegetables", "2 eggs", "soy sauce", "spring onions", "oil"],
     "steps": ["Heat oil in a pan and scramble the eggs; set aside.", "Stir-fry vegetables for 3 minutes.",
               "Add rice and soy sauce, fry for 5 minutes.", "Mix in eggs and spring onions. Serve."]},
    {"name": "Masala Omelette", "cuisine": "Indian", "time": 10,
     "ingredients": ["3 eggs", "1 onion, chopped", "1 tomato, chopped", "green chilli", "coriander", "salt", "butter"],
     "steps": ["Whisk eggs with salt.", "Mix in onion, tomato, chilli and coriander.",
               "Pour into a hot buttered pan.", "Cook until set, fold and serve with bread."]},
    {"name": "Honey Glazed Chicken", "cuisine": "American", "time": 30,
     "ingredients": ["500g chicken", "3 tbsp honey", "2 tbsp soy sauce", "2 cloves garlic", "pepper", "oil"],
     "steps": ["Mix honey, soy sauce and garlic into a glaze.", "Pan-fry chicken until golden.",
               "Pour glaze over chicken and simmer 10 minutes.", "Serve with rice or salad."]},
    {"name": "Fruit Smoothie Bowl", "cuisine": "Healthy", "time": 10,
     "ingredients": ["1 banana", "1 cup berries", "1/2 cup yoghurt", "granola", "honey", "chia seeds"],
     "steps": ["Blend banana, berries and yoghurt until smooth.", "Pour into a bowl.",
               "Top with granola, chia seeds and a drizzle of honey."]},
]

def generate(cuisine=None, count=2, seed=None):
    if seed is not None:
        random.seed(seed)
    pool = [r for r in RECIPES if cuisine is None or r["cuisine"].lower() == cuisine.lower()] or RECIPES
    return random.sample(pool, min(count, len(pool)))

def main():
    p = argparse.ArgumentParser(description="Generate random recipes.")
    p.add_argument("--cuisine", default=None, help="Filter by cuisine, e.g. Italian, Indian")
    p.add_argument("--count", type=int, default=2)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()
    print("Recipe Generator\n" + "-" * 45)
    for r in generate(args.cuisine, args.count, args.seed):
        print(f"{r['name']}  ({r['cuisine']} | {r['time']} min)")
        print("Ingredients: " + ", ".join(r["ingredients"]))
        for i, s in enumerate(r["steps"], 1):
            print(f"  {i}. {s}")
        print()

if __name__ == "__main__":
    main()
