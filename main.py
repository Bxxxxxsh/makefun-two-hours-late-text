"""Text to the boss after waking up two hours late (under 25 words).

Honest first, joke second, already moving third: the order a boss wants.
"""

from pathlib import Path

LINE = (
    "Boss, I just woke up two hours late - my alarm and I are no longer "
    "on speaking terms, but I'm on my way."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
