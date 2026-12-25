import os

RECIPE = (
    "Simmer pork bones 6h for tonkotsu, whisk 30ml soy tare and black-garlic "
    "oil into 350ml broth, boil alkaline noodles 90 seconds, top with torched "
    "chashu, ajitama, scallions and nori, and warm the bowl."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
