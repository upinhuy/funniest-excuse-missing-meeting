#!/usr/bin/env python3
"""Write the make.fun bounty entry to /output/entry.txt.

Bounty: The Funniest Excuse for Missing a Meeting
(u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
"""

import os

LINE = "I remembered the meeting so hard my brain filed it under 'already attended'."

assert 1 <= len(LINE) <= 150
assert LINE.strip()
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"Wrote {len(LINE)} characters to /output/entry.txt")
