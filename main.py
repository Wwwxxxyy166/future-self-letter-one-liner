import os

LINE = "Dear future me, Remember the night you put your rent money into a coin because a stranger's chart said 'moon'? You ate instant noodles for three weeks. The only chart that matters is this one: never bet what you can't afford to lose. Love, past you."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
