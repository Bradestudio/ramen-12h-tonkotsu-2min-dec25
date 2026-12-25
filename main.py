"""One-line ramen recipe, written to /output/entry.txt.

Pairwise pick over 5 rivals (8-hour tonkotsu, burnt miso, shoyu
dashi, tantanmen, fried noodle brick): the winner inverts ramen
assumptions -- the broth is built in the bowl, not the pot, and a
yolk-Kewpie emulsion fakes 12-hour tonkotsu in 2 minutes. All five
judged parts in 198/200 chars: broth (400ml chicken stock), noodles
(120g, 90s), tare (soy, sesame oil, garlic), toppings (6-min egg,
scallions, chili crisp), one memorable trick (the emulsion).
"""

import os

LINE = (
    "Whisk 1 yolk, 15ml Kewpie, 10ml soy, 5ml sesame oil, garlic in "
    "bowl; pour in 400ml hot chicken stock, add 120g noodles boiled "
    "90s, top 6-min egg, scallions, chili crisp: emulsion fakes 12h "
    "tonkotsu."
)


def main() -> None:
    # Gate self-check: 198 characters, one line, inside the 200 cap.
    assert len(LINE) == 198 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
