import os

# Revised: shorter tag, and the dog now implies a whole family courtroom saga.
LINE = "To Ben: Grandma's lucky socks. One wear won her bingo, a raffle, and custody of the dog. Wash separately."

assert len(LINE) <= 120, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
print(len(LINE))
