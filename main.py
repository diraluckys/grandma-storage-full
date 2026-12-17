import os

TEXT = "hello dear this is grandma. the phone says my storage is full. is that why you never call?"
assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
# Gate: one line, grandma's texting voice, storage-full guilt trip as the punchline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
