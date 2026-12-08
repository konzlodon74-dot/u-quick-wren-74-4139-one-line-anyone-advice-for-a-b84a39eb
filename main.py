import os

LINE = "Be gentle and concrete today: wash a cup, open the notebook, and give your new life ten clumsy minutes."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
