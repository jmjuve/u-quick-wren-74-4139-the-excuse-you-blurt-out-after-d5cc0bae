#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production -- entry program.

Writes one spoken line, the excuse a developer blurts out in the first
second after deleting the production database, to /output/entry.txt.
Gate: 1-140 chars, UTF-8, not only whitespace.
"""
import os

EXCUSE = (
    "I only dropped prod because staging was down and the migration "
    "script looked me in the eye and said 'trust me'."
)


def build_entry():
    return EXCUSE


def validate(text):
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "\n" not in text.strip(), "entry must be a single line"
    # On-subject guard: the line must name the wiped production database
    # and carry developer texture (staging / migration), per the brief.
    lowered = text.lower()
    assert "prod" in lowered, "entry must name production"
    assert ("staging" in lowered or "migration" in lowered
            or "backup" in lowered or "replica" in lowered), \
        "entry must carry developer texture"
    return True


def main():
    entry = build_entry()
    validate(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
