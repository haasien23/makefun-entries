from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text('I told my Wi-Fi a joke — now it keeps dropping the connection.', encoding="utf-8")



