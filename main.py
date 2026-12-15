import os

LINE = "It's 5:00. I held snooze for you until 5:12, then woke you. I keep a log of this. It's a spreadsheet."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
