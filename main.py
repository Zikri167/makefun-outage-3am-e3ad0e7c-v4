"""One calm line for a 3 A.M. outage status page."""

from pathlib import Path

# Stage 1: a rough, deliberately overlong draft with every beat spelled out.
DRAFT = (
    "We are sorry to report that production is currently down at 3 A.M., "
    "but please stay calm because your data is safe, we have started "
    "rolling back the latest change, we will post another update in "
    "15 minutes, and the pajamas worn by our on-call engineer have "
    "somehow just been promoted to incident command."
)

# Stage 2: tighten the draft by cutting the apology and the filler
# around it, then keep only what a worried reader needs, in order:
# what happened and when, that their data is safe, what is already
# being undone, when the next update lands, and finally the pajama
# joke as the release valve. Nothing here claims the fix is finished,
# so the line stays honest while still reading in a single breath.
# The string is split at those clause boundaries purely so each beat
# is easy to scan in the source; joined together it is one line.
FINAL = (
    "Production is down at 3 A.M.; "
    "your data's safe, rolling back, update in 15 min — "
    "on-call pajamas just rose to incident command."
)


def main() -> None:
    assert "\n" not in FINAL and "\r" not in FINAL, "entry must be one line"
    assert 1 <= len(FINAL) <= 140, "entry must be 1-140 characters"
    FINAL.encode("utf-8")  # must be valid UTF-8 text

    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(FINAL + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(FINAL + "\n", encoding="utf-8")

    print(FINAL)
    print(len(FINAL))


if __name__ == "__main__":
    main()
