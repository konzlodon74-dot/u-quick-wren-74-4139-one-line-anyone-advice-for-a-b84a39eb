import os

os.makedirs("/output", exist_ok=True)
# One concrete, doable-today line for someone starting over.
line = "Fix one small thing you use daily, eat something warm, and text someone who reminds you who you are."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
