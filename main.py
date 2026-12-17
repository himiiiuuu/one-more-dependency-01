import os

LINE = (
    "Please, just one tiny package to remove my unused dependencies "
    "— it RSVP'd with 214 transitive plus-ones."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
