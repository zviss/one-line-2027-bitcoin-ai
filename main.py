"""One Line for 2027: Bitcoin and AI - make.fun entry.

Writes one line to /output/entry.txt: an honest, checkable
prediction about Bitcoin and AI agents in 2027, specific enough
that the end of 2027 could prove it right or wrong.
"""

import os


def build_line() -> str:
    """Assemble the prediction from its three parts.

    A date the claim can be checked against, the concrete event
    being predicted, and the detail that makes it sharp: no human
    clicking approve.
    """
    when = "By Dec 31, 2027,"
    event = (
        "at least one AI agent will hold and spend its own bitcoin "
        "wallet to pay another agent for work,"
    )
    proof = "payment visible on-chain, no human clicking approve."
    return f"{when} {event} {proof}"


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 200, "line must fit the 200 character gate"
    assert line.strip(), "line must not be blank"
    assert "\n" not in line, "exactly one line"
    assert "  " not in line, "economy of words: no double spaces"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
