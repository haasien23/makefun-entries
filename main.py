"""The One-Line Laugh-Off — one Wi-Fi joke.

Writes exactly one sentence, no trailing newline, to /output/entry.txt.
"""

from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text('I told my Wi-Fi a joke — now it keeps dropping the connection.', encoding="utf-8")

# Verify: one line, no trailing newline.
assert out.read_text(encoding="utf-8") == 'I told my Wi-Fi a joke — now it keeps dropping the connection.'