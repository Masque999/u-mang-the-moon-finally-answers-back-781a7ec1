LINE = "You wished on me for centuries, and tonight I answer back: yes, I heard every wish — even the ones you only thought."

# One line only: between 1 and 240 characters, no newlines allowed.
assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars"
assert "\n" not in LINE
assert "answer" in LINE.lower(), "the line must be the moon answering back"

import os

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

assert LINE == LINE.strip(), "line must not have leading or trailing whitespace"

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

# Read it back: a bad write must fail loudly instead of shipping an empty file.
with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
    written = f.read()
assert written == LINE, "entry.txt content does not match LINE"
