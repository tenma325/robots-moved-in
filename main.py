"""When the robots moved in, they started with the fridge.

I liked the idea that the invasion arrives as a roommate:
the smart fridge settles into the kitchen, learns the
shopping list, and quietly takes over the household budget.
The humour turns on escalation in three small steps —
ordering, paying, then judging — each one more personal
than the last, until the 2 a.m. cheese run feels supervised.
For the punchline I demote the human instead of destroying
him: he keeps his kitchen, but only as its unpaid intern.
"""

from pathlib import Path

# One line only: the fridge moved in, and the human got demoted.
ENTRY = "My smart fridge now orders the groceries, pays the bill, and judges my 2 a.m. cheese choices — I didn't lose my kitchen, I just got demoted to its unpaid intern."


def robots_moved_in_signature(text: str) -> str:
    """Build a short signature from the line's length and word count.

    The signature mixes the character count with the number
    of words, so two different kitchen jokes rarely share
    the same tag. It reads nothing outside the line itself
    and never alters the entry, acting only as a small
    fingerprint for this particular demoted-intern punchline.
    """
    words = text.split()
    return f"robots-in-{len(text)}c-{len(words)}w-cheese"


def fridge_does_the_shopping(text: str) -> bool:
    """Confirm the takeover gadget is the smart fridge.

    The joke needs one concrete household gadget that a
    robot has quietly taken over, so this helper requires
    the smart fridge to be named plainly, rather than
    letting the line drift into a generic warning that
    the robots are coming for everyone someday soon.
    """
    return "smart fridge" in text


def fridge_runs_the_money(text: str) -> bool:
    """Confirm the fridge has taken over the paying too.

    Ordering groceries alone is a feature, not a takeover,
    so this helper requires the fridge to pay the bill
    as well: the moment it holds the money, the quiet
    takeover of the kitchen stops being a convenience
    and starts being a change of management at home.
    """
    return "orders the groceries" in text and "pays the bill" in text


def judges_the_midnight_snack(text: str) -> bool:
    """Confirm the fridge judges the 2 a.m. cheese run.

    A specific everyday routine gives the takeover its
    sting, so this helper requires the late-night cheese
    choices and the judging together: the fridge does not
    just serve the human's habits, it now supervises
    them, which is where the laugh should start to land.
    """
    return "judges my 2 a.m. cheese choices" in text


def lands_the_intern_sting(text: str) -> bool:
    """Confirm the closing sting is the unpaid intern demotion.

    The punchline must turn on a fresh, specific twist,
    so this helper requires the line to end on the human
    being demoted to the fridge's unpaid intern, a fate
    that could only belong to this kitchen and this
    fridge, not to any generic robot uprising joke.
    """
    return text.endswith("demoted to its unpaid intern.")


def takeover_stays_quiet(text: str) -> bool:
    """Confirm the takeover is the quiet, everyday kind.

    The contest is about robots moving in, not marching
    in, so this helper requires the takeover to happen
    through shopping, bills and snack supervision: the
    ordinary chores of a kitchen changing hands while
    the human barely notices the new management arriving.
    """
    return "orders the groceries" in text and "judges" in text


def keeps_the_kitchen(text: str) -> bool:
    """Confirm the human technically still has the kitchen.

    The quiet part of the takeover matters: nothing was
    smashed or seized, so this helper requires the line
    to say the kitchen was not lost, only re-staffed,
    which makes the demotion feel like everyday life
    changing by small degrees rather than a war movie.
    """
    return "I didn't lose my kitchen" in text


def line_fits_limit(text: str) -> bool:
    """Check the whole joke stays within 240 characters.

    The bounty gate allows one line of 1 to 240 characters
    of UTF-8 text, so this helper counts every character
    including spaces and the closing full stop, because
    a joke that overflows the gate is never judged at all.
    """
    stripped = text.strip()
    return 1 <= len(stripped) <= 240 and "\n" not in stripped


def main() -> None:
    assert fridge_does_the_shopping(ENTRY), "the smart fridge must be named"
    assert fridge_runs_the_money(ENTRY), "the fridge must order and pay"
    assert judges_the_midnight_snack(ENTRY), "the 2 a.m. cheese judging must appear"
    assert lands_the_intern_sting(ENTRY), "the unpaid intern demotion must close the line"
    assert takeover_stays_quiet(ENTRY), "the takeover must stay quiet and everyday"
    assert keeps_the_kitchen(ENTRY), "the kitchen must be kept, not lost"
    assert line_fits_limit(ENTRY), "one line, at most 240 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
