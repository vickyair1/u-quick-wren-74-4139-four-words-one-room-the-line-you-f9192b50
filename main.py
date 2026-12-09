"""Entry generator for the Four Words, One Room bounty.

The submitted line is assembled from a short scene cue and the spoken
sentence itself. The scene places the speaker in an interview room
with a running recorder and two officers waiting; the spoken line
begins as a denial, breaks off mid-thought, and ends with a plea to
have the words taken off the tape.

Running this module writes the finished line to the judge's expected
location and prints it for inspection.
"""

from pathlib import Path

SCENE_SETUP = "Recorder on, two officers waiting: "
SPOKEN_LINE = "'I wasn't driving— I was— can that come off the tape?'"

ENTRY_TEXT = SCENE_SETUP + SPOKEN_LINE

OUTPUT_DIR = Path("/output")
OUTPUT_PATH = OUTPUT_DIR / "entry.txt"


def write_entry() -> Path:
    """Write ENTRY_TEXT to OUTPUT_PATH as UTF-8 and return the path."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    write_entry()
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
