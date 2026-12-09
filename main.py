import os

ENTRY = "I bit the inside of my cheek yesterday and have spent all day heroically finding the wound again by accident."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
