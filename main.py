"""The Funniest Toaster Error Message -- variant 4.

Writes one line, at most 120 characters, to /output/entry.txt: the
error message a kitchen toaster shows its owner when something goes
wrong.

The joke: a deadpan appliance that has kept the bread inside so long
it has given the bread a name. The first sentence is a flat fault
report, exactly as a real appliance would print it. The second
sentence quietly admits attachment, and that admission is the whole
punchline: a toaster is not supposed to bond with its charge, and it
reports the bonding with the same flat tone it reports the fault.

This angle is deliberately unlike the earlier variants. It does not
side with the bread against the owner, it does not count crumbs, and
it does not snitch to another appliance. There is no burnt-toast pun
and no pop joke, because those are the first lines every toaster
joke reaches for. One voice is held to the end, one incident, and
the line lands on a single read.
"""

# The entry text, exactly as written to /output/entry.txt.
# 65 characters: flat fault first, quiet attachment second.
ENTRY = "ERROR: The bread has been in here since Tuesday. I have named it."


def render() -> str:
    """Return the entry text, stripped of any surrounding whitespace."""
    return ENTRY.strip()


OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 120


def check(text: str) -> str:
    """Check the entry against the competition gate and return it.

    The gate has three parts: the text must be 1 to MAX_LENGTH
    characters long, it must not be only whitespace, and it must be
    a single line with no newline inside it. Any failure raises
    before anything is written, so a bad entry can never reach
    the output file.
    """
    stripped = text.strip()
    if not 1 <= len(stripped) <= MAX_LENGTH:
        raise ValueError("entry must be 1 to 120 characters")
    if not stripped:
        raise ValueError("entry must not be only whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    return stripped


def main() -> None:
    """Render the entry, check it against the gate, and write it.

    The file receives exactly the checked text, with no trailing
    newline added, so the bytes the judge reads are the bytes
    written here. The program is deterministic and stdlib-only:
    no randomness, no input, no network, the same run on any
    machine produces the same bytes.
    """
    text = check(render())
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
