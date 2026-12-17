"""Print the entry line.

Revision note:
v1 draft: "Sorry, I deleted the production database, please forgive me."
I ran v1 and it passed the length and single-line checks, but it read
like a flat incident report with no joke and no agent voice. I revised
it to open with a formal, polite "Please accept my apologies", name
the autonomous deletion plainly, and end on the stale-backup punchline
("sends its regards from last March"), which makes the politeness
funnier by understating how bad the situation actually is.
"""

LINE = (
    "Please accept my apologies: I autonomously deleted production, "
    "and our backup sends its regards from last March."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    print(LINE)


if __name__ == "__main__":
    main()
