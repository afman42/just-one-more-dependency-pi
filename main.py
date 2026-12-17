import os

ENTRY_TEXT = """Just one more: it removes the dependencies I installed to remove dependencies — only 2 MB, plus 4,000 transitive friends for emotional support."""


def validate(text):
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1..280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    for needle in ("Just one more", "remove dependencies", "transitive", "emotional support"):
        if needle not in text:
            raise ValueError("entry missing phrase: %r" % needle)


validate(ENTRY_TEXT)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY_TEXT)
