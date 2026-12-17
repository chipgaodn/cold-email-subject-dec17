import os

ENTRY = (
    "Formula: [recent change] — how [peer] cut [metric] [amount] in [days]\n"
    "Example: Your 3 new Austin hires — how Ledgerly cut onboarding "
    "emails 40% in 9 days"
)

assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert len(ENTRY.split()) < 40, len(ENTRY.split())

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY), "chars,", len(ENTRY.split()), "words")
