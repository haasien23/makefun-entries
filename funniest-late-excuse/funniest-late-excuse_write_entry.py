from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("Sorry I'm late — I was stuck in traffic behind a hearse, and it felt rude to overtake.", encoding="utf-8")



