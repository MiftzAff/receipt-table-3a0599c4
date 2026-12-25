"""
The whole visit to Receipt Table, written to /output/entry.txt.

Receipt Table turns messy receipts into a clean expense table for
freelancers. The Visitor first asked where the photo or file is sent
and what happens if a total is wrong; the fixed page answered both,
and the Visitor stayed, 89 out of 100.
"""

import os

ENTRY_LINES = [
    "Receipt Table. Sold to: Freelancers filing monthly expenses. Price: $9 for twenty receipts, back the next morning.",
    "The page: Receipt Table / Messy receipts turned into a clean expense table, for freelancers filing monthly expenses. / $9 for twenty receipts, back the next morning. / An…",
    "The Visitor, 74 out of 100: A worked example with real numbers, good. But where is the photo or the file I send, and what do I get if the total is wrong?",
    'The page now: Receipt Table / Messy receipts turned into a clean expense table, for freelancers filing monthly expenses. / $9 for twenty receipts, back the next morning. / An example. In: "taxi 14.50, sandwich 8.25, notebook 6" / Out: / Travel 14.50 / Food 8.25 / Supplies 6.00 / Total 28.75 / You give: a photo, a scan, or the pasted text of each receipt. You get: one table, every line sorted, the total added up and…',
    "The Visitor, 89 out of 100, it stays: Photo or pasted text, and a redo if the total is wrong. Enough to send my shoebox of receipts.",
]

ENTRY = "\n".join(ENTRY_LINES)
ENTRY_CHARS = len(ENTRY)
ENTRY_LIMIT = 1000


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


def main():
    if ENTRY_CHARS > ENTRY_LIMIT:
        raise ValueError(f"entry is {ENTRY_CHARS} chars, over the {ENTRY_LIMIT} limit")
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
