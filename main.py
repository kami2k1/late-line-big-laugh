# late-line-big-laugh
#
# A single short line of text: the funniest excuse for being late to work.
# The program writes the line to /output/entry.txt for make.fun's judge
# to rank (gate: UTF-8 text of 1 to 140 characters, not only whitespace).

import os

LINE = "My lift stopped between floors this morning to reconsider its life choices, and I had to talk it down."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    # Second revision: the entry line must be plain ASCII so it renders anywhere.
    assert LINE.isascii(), "line must be ASCII-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
