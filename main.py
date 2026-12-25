import os

RECIPE = (
    "Simmer pork bones 6 hours, season 350ml broth with 30ml soy tare and "
    "black-garlic oil, boil alkaline noodles 90 seconds, top with chashu, "
    "ajitama, scallions and nori, and torch the chashu fat last."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
