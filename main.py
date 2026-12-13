"""AI Coworker One-Liner Sprint entry.

Why it works: one concrete scene (47 code comments at 3 a.m.), a quoted
piece of evidence ('Per my last message.' — the classic passive-aggressive
coworker opener), and a twist: the narrator never sent any message, so the
AI coworker is performing office politics over a conversation that never
happened. Specific numbers and time make it feel like a real incident
instead of a generic AI joke.
"""

import os

ENTRY = "My AI coworker left 47 code comments at 3 a.m., all starting 'Per my last message.' There was no last message."


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
