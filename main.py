"""HR Got the Matching Copy -- make.fun entry.

Candidates (lesson check: recent titles cluster on burglars, smoke
alarms, fruitcake, cats and the reindeer union; winners end on an
irreversible consequence, not a cute event):
  1. Smoke alarm apologising for the turkey -- rejected, the field.
  2. Tooth fairy repaying a 2009 debt with interest -- cute, no stakes.
  3. Secret Santa returning the stapler Tom stole in March, with HR
     holding the matching copy -- chosen: confession plus evidence
     that cannot be taken back.

Writes one gift tag to /output/entry.txt (gate: 1-120 chars).
"""
import os

LINE = (
    "To: Tom. From: your Secret Santa. Inside is the stapler you stole "
    "in March, gift-wrapped. HR got the matching copy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
