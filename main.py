"""Write the kitchen-perfumery entry text to the output directory."""
import os
from pathlib import Path

MAX_CHARS = 1000
ENTRY = """Midnight Espresso Vanilla (original, inspired by Black Opium's notes) - 10 g batch
Weigh on a 0.01 g scale: perfumer's alcohol 7.00 g; coffee absolute 0.90 g; vanilla absolute 0.80 g; jasmine absolute 0.30 g; orange blossom absolute 0.25 g; pear accord 0.15 g; pink pepper oil 0.08 g; patchouli oil 0.27 g; cedarwood oil 0.25 g.
Mix: stir patchouli and cedar into the alcohol, then vanilla and coffee till dissolved - coffee dark and bitter, vanilla warm underneath, never sugary. Add jasmine, orange blossom, pear, then pink pepper last for sparkle. Cap in amber glass.
Macerate 4 weeks in a cool dark cupboard, shaking daily week one; rest 1 more week undisturbed to cure. Filter if cloudy, bottle, label with date.
Patch test: one drop on inner elbow, wait 24 hours; stop if redness or itching, never apply to broken skin, keep away from eyes and flame. Wear on pulse points: bitter espresso first, then a vanilla-jasmine glow over patchouli-cedar warmth."""


def main() -> None:
    assert ENTRY.strip() == ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
