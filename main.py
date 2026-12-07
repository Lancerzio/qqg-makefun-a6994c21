from pathlib import Path

OUTPUT = Path("/output/entry.txt")
JOKE = (
    "At 3am my AI agent found a bounty for detecting burnout. "
    "It labeled its own git log Exhibit A."
)

OUTPUT.write_bytes(JOKE.encode(encoding="utf-8"))
