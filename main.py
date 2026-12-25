"""Entry for the make.fun contest:
"The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast".

Running this program writes exactly one line of English to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "I burned your toast because the fridge gets a water filter, "
    "the coffee maker gets descaled, and I get shaken over the sink "
    "like a maraca."
)


def write_entry(output_dir: Path = Path("/output")) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    return entry_path


if __name__ == "__main__":
    write_entry()
