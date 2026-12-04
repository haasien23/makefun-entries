"""One Emoji for Your Wallet Today — a single cricket emoji.

The wallet is so empty that only crickets remain. Writes exactly one
emoji, no trailing newline, to /output/entry.txt.
"""

from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text('🦗', encoding="utf-8")

# Verify: exactly one emoji, no trailing newline.
assert out.read_text(encoding="utf-8") == "🦗"