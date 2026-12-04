from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("apricity", encoding="utf-8")



