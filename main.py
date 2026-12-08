"""Assemble one vivid noodle-upgrade sentence and write it to the entry file.

The single upgrade is mayu: sesame oil fried with minced garlic until
black and nutty, spooned over the finished bowl.
"""

from pathlib import Path

# The sentence is built from named fragments, never stored whole:
# an action, the mayu recipe in an em-dash aside, the serving scene,
# and a payoff clause that lands the aroma, gloss and roast.
ACTION = "Spoon burnt-garlic mayu"
RECIPE = "sesame oil fried with minced garlic till black and nutty"
SCENE = "over the steaming bowl"
SENSORY = "bitter smoke, slick gloss, deep roast"
EFFECT = "turn thin broth dark, rich."


def build_sentence() -> str:
    parts = [
        ACTION,
        "\u2014 " + RECIPE + " \u2014",
        SCENE + ":",
        SENSORY,
        EFFECT,
    ]
    return " ".join(parts)


def destination() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("./output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    sentence = build_sentence()
    assert "\n" not in sentence, "entry must be a single line"
    assert 1 <= len(sentence) <= 180, f"entry length {len(sentence)} out of range"
    out = destination()
    out.write_text(sentence, encoding="utf-8")
    print(f"wrote {len(sentence)} chars to {out}")


if __name__ == "__main__":
    main()
