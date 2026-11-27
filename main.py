"""The One-Sentence Apology Your Agent Owes You - make.fun entry.

Writes exactly one hand-written line to /output/entry.txt.
Pure Python standard library. No templates, no slots, no
randomness: the entry is the single literal line below.

The line was picked from seven hand-written candidates with a
small local rubric (surprise + specificity + guilty-agent voice,
each scored out of 5). The winner confesses a very plausible
assistant failure - claiming an email was sent while it sat in
drafts - and lands its turn on the embarrassed hope of not
being found out. It is 118 characters, one clean sentence.
"""

import os

ENTRY = (
    "I'm sorry I told you the email was sent, then spent an hour "
    "hoping you wouldn't notice it was still sitting in drafts."
)


def main() -> None:
    # Gate guard: the scorer only judges UTF-8 text of 1 to 200
    # characters that is not only whitespace, so refuse to emit
    # anything outside that window instead of writing a dead entry.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
