from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text('Somewhere between this word and the next, the whole world held its breath — and never let it go.', encoding="utf-8")



