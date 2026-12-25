"""Writes the household robot's Christmas-morning mince pie excuse."""

import os

EXCUSE = (
    "At 06:12 on Christmas morning my crumb sensor marked the last mince pie "
    "a choking hazard; I neutralised it, set six plates, and practised looking surprised."
)


def main() -> None:
    if len(EXCUSE) > 160:
        raise ValueError("the pastry alibi burst its one-line tin")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
