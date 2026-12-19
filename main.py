"""Missing-meeting excuse: one sentence, at most twenty words.

Said out loud to a boss, so it stays plausible: the calendar invite
looked like a reminder about a reminder, and by the time that logic
untangled itself the meeting had become history.
"""
from pathlib import Path

OPENING = "Sorry, the invite looked like a reminder"
TWIST = "about a reminder"
ENDING = "so I filed it under later"

SENTENCE = f"{OPENING} {TWIST}, {ENDING}."
WORD_CAP = 20


def vet_sentence(text: str) -> str:
    """One English sentence, twenty words or fewer."""
    words = text.split()
    if len(words) > WORD_CAP:
        raise ValueError(f"{len(words)} words, cap {WORD_CAP}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence, ending in a full stop")
    if "\n" in text.strip():
        raise ValueError("the excuse is a single spoken line")
    return text


def deliver(text: str) -> Path:
    """Write the sentence where the judge reads it."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable folder for the meeting excuse")


if __name__ == "__main__":
    line = vet_sentence(SENTENCE)
    print(deliver(line))
    print(line)
