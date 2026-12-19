"""Write the room-scent recipe entry for the make.fun bounty."""

import os

ENTRY = 'Toasted Vanilla-Coffee Room Scent\n\nOne small room: 500 ml water, 18 g whole coffee beans, 8 g cocoa nibs, 1 vanilla pod, 10 g dark brown sugar, 4 g fresh orange peel (no pith), 1 g fine salt.\n\n1. Crack beans with a rolling pin; do not grind. Toast beans and nibs dry on low heat for 90 seconds, until nutty.\n2. Split the pod, scrape seeds in, and add water, sugar, peel and salt. Simmer uncovered on lowest heat for 12 minutes; never boil or leave unattended.\n3. Rest 10 minutes, strain, then warm half on low heat for 5 minutes for a second release.\n\nScent: dark coffee first, then vanilla and cocoa, with a clean orange lift. Room scent only, never for skin; ventilate. Freeze leftovers as cubes labelled not for consumption, away from food ice; melt 2 in 250 ml hot water to refresh.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 800
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
