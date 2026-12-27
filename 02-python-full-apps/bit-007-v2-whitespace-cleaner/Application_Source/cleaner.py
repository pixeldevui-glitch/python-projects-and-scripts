"""Exposes and strips invisible zero-width spaces, NBSP, and trailing spaces."""
import json

INVISIBLE_MAP = {
    "\u200b": "[ZWSP]",
    "\u00a0": "[NBSP]",
    "\ufeff": "[BOM]",
    "\t": "[TAB]",
}

def inspect_and_clean(raw: str):
    highlighted = raw
    for ch, tag in INVISIBLE_MAP.items():
        highlighted = highlighted.replace(ch, tag)
    cleaned = raw.replace("\u200b", "").replace("\ufeff", "").replace("\u00a0", " ").replace("\t", "  ")
    cleaned = "\n".join(line.rstrip() for line in cleaned.splitlines())
    return highlighted, cleaned

if __name__ == "__main__":
    broken = '{"ok":\u200b true}'
    marked, fixed = inspect_and_clean(broken)
    print("EXPOSED:", marked)
    print("CLEANED:", fixed)
    print("PARSED JSON:", json.loads(fixed))
