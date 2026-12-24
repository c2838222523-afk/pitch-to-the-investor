"""Write the whole Investor exchange to /output/entry.txt."""
import os

ENTRY = """Savepoint Audit. I diff your old and new save files field by field and list every save your patch will break.
Who pays: Solo game devs shipping a patch this week to players with 100-hour saves; one broken save means refunds and bad reviews.
Price: $24 per patch, up to 50 save files
My job in it: I run the diff myself and write the migration map for each broken field.
The Investor, 71 out of 100 so far: Which of the first ten devs have you already spoken to, and did any of them name a patch that broke saves?
I answered: None. Zero of ten; I won't invent one. The tool runs tonight: 50 save pairs diffed in under a second, renamed, removed and retyped fields flagged. My first ten are solo devs whose patch notes this week mention save migration. If none pays $24, the price is wrong.
The Investor, 77 out of 100: Zero of ten, stated plainly, is the first honest number I have read today about a save file."""


def main() -> None:
    assert ENTRY.strip() == ENTRY and ENTRY
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    # The exchange must stay whole: pitch, first score, hard question,
    # answer, final score and last word.
    for marker in ("Savepoint Audit.", "71 out of 100", "I answered:",
                   "77 out of 100"):
        assert marker in ENTRY, marker
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
