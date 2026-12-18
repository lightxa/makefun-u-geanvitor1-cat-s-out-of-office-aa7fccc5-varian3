"""Out of office notice, written by the cat who stayed home.

The joke rests on a small reversal of responsibility. A normal
auto reply names a colleague who can actually help. This one
names a kitchen appliance with a timer, because from the cat's
point of view the feeder is the only household member with a
reliable schedule. The cat, meanwhile, offers the one service
it has always offered: watching, closely, and helping not at
all. That contrast between the feeder's punctuality and the
cat's serene uselessness is the whole gag, so the code keeps
the sentence in pieces and assembles it in order.
"""

from pathlib import Path


class CatOutOfOffice:
    """Assemble and deliver the cat's vacation auto reply."""

    CLAUSES = (
        "My human is on vacation.",
        "For emergencies, contact the automatic feeder:",
        "it responds at 6 a.m. sharp,",
        "while I maintain direct eye contact",
        "and do absolutely nothing.",
    )

    OUTPUT_PATH = Path("/output/entry.txt")
    EXPECTED_LENGTH = 163

    @classmethod
    def compose(cls):
        """Join the clauses into the single finished sentence."""
        opening = " ".join(cls.CLAUSES[:2])
        closing = " ".join(cls.CLAUSES[2:])
        sentence = opening + " " + closing
        return sentence

    @classmethod
    def deliver(cls):
        """Write the sentence to the output file, creating dirs."""
        message = cls.compose()
        assert len(message) == cls.EXPECTED_LENGTH, len(message)
        folder = cls.OUTPUT_PATH.parent
        folder.mkdir(parents=True, exist_ok=True)
        cls.OUTPUT_PATH.write_text(message + "\n", encoding="utf-8")
        return message


def main():
    """Entry point required by the kit harness."""
    CatOutOfOffice.deliver()


if __name__ == "__main__":
    main()
