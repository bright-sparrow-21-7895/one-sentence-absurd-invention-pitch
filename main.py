from pathlib import Path

# The entry: one sentence pitching an absurd invention for a tiny everyday annoyance.
ENTRY = "Introducing the Snooze Button for Group Chats: it mutes everyone, retroactively, including your past self."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
