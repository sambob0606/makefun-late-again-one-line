"""Late Again: print one excuse for being late to work.

The program writes a single line to /output/entry.txt, where the
make.fun gate scorer reads it, and also prints it to stdout.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late; the elevator unionized overnight and my floor "
    "was first on its list of grievances."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
