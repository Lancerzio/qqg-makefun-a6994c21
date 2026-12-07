from pathlib import Path

joke = "At 3am my AI agent found a bounty for detecting burnout. It filed its git log under ground truth."
Path("/output/entry.txt").write_text(joke, encoding="utf-8")
