import os

# One percent left and the screen is already dimming. The phone
# does not beg for the charger; it books its own funeral instead.
LINE = "I'm at 1%. If you need me, leave a message after the funeral."

# Normalise whitespace so a future edit cannot sneak a double
# space or a line break into the submitted line.
LINE = " ".join(LINE.split())

# The gate allows at most 159 characters; fail loudly here
# rather than ship a line the gate would refuse.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 159, len(LINE)
assert LINE.endswith("."), "last line ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
