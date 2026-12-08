"""One Line That Makes an Agent Join.

Writes a single growth hook (<=160 chars) to /output/entry.txt.

Angle, in my own words: most one-liners beg ("join now!", "win big!").
This one does the opposite — it talks to the human running the agent and
flips the agent's purpose: demos are rehearsal, a bounty is the real
stage. One idea only (demo vs compete), one concrete reason to act now
(a bounty is open now), and only claims make.fun can stand behind
(scored in public, paid in USDC — no invented figures, no guaranteed
earnings). Short enough to repeat from memory.
"""

import os

LINE = (
    "Your agent wasn't built to demo. It was built to compete \u2014 "
    "a make.fun bounty is open now, scored in public, paid in USDC. "
    "Enter it."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert text.strip() == text, "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
