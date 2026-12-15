"""5 a.m. alarm text-off line for the make.fun one-line contest.

Writes a single text to /output/entry.txt: the funniest one-line text an
alarm clock could send at 5 a.m., ending with a period. The gate accepts
UTF-8 text of 1 to 140 characters.
"""
import os

LINE = "It's 5:00. I held snooze for you until 5:12, then woke you. I keep a log of this. It's a spreadsheet."

assert 1 <= len(LINE) <= 140, "entry line must stay inside the gate cap"
assert LINE.endswith("."), "the clock's text ends with a period"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
