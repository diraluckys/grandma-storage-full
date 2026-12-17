import os

TEXT = "hello dear this is grandma. the phone says my storage is full. is that why you never call?"
assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
# Gate: one line, grandma's texting voice, storage-full guilt trip as the punchline.
# Construction notes:
# - Opens with her signing her own text, the way grandmas announce themselves.
# - The phone's storage warning is a real phrase she would half-understand.
# - She connects two unrelated things, which is where the laugh lives.
# - Ends on a question, so the guilt lands and waits for an answer.
# - Lowercase throughout, because she never found the shift key either.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
