"""A one-line cheeseburger recipe, for a make.fun bounty.

Three angles were drafted: a strict no-shortcuts method, a sensory
fast-food method ending with a one-minute wrap, and cheese-first
glue logic. The wrap version won because every phrase is a texture,
pickle snap and draped cheese, and the resting wrap is the trick
that makes it taste like a real counter burger.
Revised after re-reading the brief: one line, complete recipe,
inside the 160-character gate.
"""
import os

ENTRY = (
    "Hot griddle, smashed patty, cheese draped to the edges, pickle "
    "snap, diced onion, sauce both sides, wrap one minute."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 160
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
