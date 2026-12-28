# Grilled cheese one-liner entry.
import os

LINE = (
    "Spread mayo (not butter) on thick sourdough, pile sharp cheddar plus "
    "gruyere and a whisper of mustard inside, cook low and slow 4 min a side "
    "under a lid, rest 1 min so the cheese sets into a pull."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
