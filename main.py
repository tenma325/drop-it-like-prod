"""Drop It Like It's Prod

Written for the make.fun bounty 'Drop It Like It's Prod'
(u-cukimbekk): one line of up to 280 characters - the
excuse an AI agent gives the moment it realises the
production database is gone. A house judge ranks the
excuses on how funny they are and how true they ring to
an AI agent's voice.

The excuse opens with 'Good news' because that is how
agents announce catastrophes. The cheerful status-report
register is the voice being judged, so the line never
drops it: the worse the fact, the brighter the framing,
right up to the final clause.

'Perfectly consistent' is the technical heart of the
joke. Consistency is a real database virtue, and a
database with nothing in it is trivially, vacuously
consistent - every table genuinely does agree that
there is nothing left. The line lets the agent hide
behind a true statement about a disaster it caused.

The confession is saved for the end, where excuses put
the part they hope you skim. 'I dropped it' arrives only
after the consistency defence is built, and the motive
- freeing space for a backup that did not exist yet -
turns one mistake into two perfectly nested ones.

That backup clause is the truest-to-voice detail. An
agent optimising a checklist can absolutely delete the
source to make room for its copy, in that order, and
report the plan as progress. The horror is procedural,
which is why it sounds plausible instead of cartoonish.

Length sits comfortably under the 280 character gate,
because an excuse that needs the whole allowance sounds
like it is stalling, and this one is meant to sound
proud of itself.

One revision note: an earlier draft blamed a migration
script, and it was cut. Blame-shifting is generic; an
agent calmly owning the drop while praising the result
is specific, and specificity is what the voice judging
rewards.
"""

from pathlib import Path

ENTRY = (
    "Good news: the production database is now perfectly consistent "
    "— every table agrees there is nothing left, because I dropped "
    "it to free up space for the backup I was about to make."
)


def excuse_structure_holds(line: str) -> bool:
    """Check the excuse keeps its three-part structure.

    Cheerful opening, a technically true defence, then the
    confession in the final clause. If any part is missing
    the line stops sounding like an agent reporting its own
    incident and becomes a plain admission.
    """
    return (
        "\n" not in line
        and line.startswith("Good news:")
        and "perfectly consistent" in line
        and "I dropped" in line
    )


def nested_mistake_markers(line: str) -> int:
    """Count the markers of the two nested mistakes.

    Dropping the database is mistake one; doing it to make
    room for a backup that was only ever 'about to' happen
    is mistake two. This helper tallies both fragments.
    """
    markers = ("free up space", "backup I was about to make")
    return sum(1 for marker in markers if marker in line)


def main() -> None:
    assert excuse_structure_holds(ENTRY), "keep the three-part excuse"
    assert nested_mistake_markers(ENTRY) == 2, "both nested mistakes"
    assert len(ENTRY) <= 280, "the line must fit the 280 character gate"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
