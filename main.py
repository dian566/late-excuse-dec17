#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work — make.fun entry.

Brief: a single line, the funniest excuse for being late to work. Judged
on how well the excuse lands as a joke, how fresh the twist is, and how
easily it could be said out loud to a manager — lateness should sound
both ridiculous and believable.

Drafting notes: a coffee machine demanding a firmware update is a real,
relatable morning failure; framing the wait as a hostage negotiation
("I don't negotiate with hostages before caffeine") makes it ridiculous
while staying perfectly sayable to a manager with a straight face.
"""

ENTRY = (
    "Sorry I'm late — my coffee machine demanded a firmware update, "
    "and I don't negotiate with hostages before caffeine."
)


MAX_CHARS = 160  # keep the excuse to one sayable line


def validate(line: str) -> str:
    """Gate the entry against the brief before it is emitted."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    print(validate(ENTRY))


if __name__ == "__main__":
    main()
