from pathlib import Path

ENTRY = "I can't come in today: I coughed into my coffee, it coughed back, and now we're both seeing a doctor about boundaries."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
