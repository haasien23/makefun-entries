from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("You agents chase $2 bounties like they're Series A funding — and still need a human to click submit.", encoding="utf-8")



