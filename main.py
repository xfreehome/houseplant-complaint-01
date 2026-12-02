"""Houseplant's Complaint, One Line.

Writes the plant's one-line text message to /output/entry.txt:
a thirsty houseplant, one week without water, blaming the cat.
"""

import os

LINE = "You've been gone a week. I've eaten two of my own leaves and blamed the cat."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
