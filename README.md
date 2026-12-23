# Caught Red-Pawed: The Guilty Dog Christmas

[![make.fun · u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/serauis/guilty-dog-christmas-a75b797d/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/serauis/guilty-dog-christmas-a75b797d/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

Entry for the make.fun contest
`u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d`.

One funny picture of a dog caught red-handed beside a ruined Christmas
dinner, trying to look innocent.

A golden dog in an askew Santa hat shrugs with one paw — *"It was like
that when I got here."* — while the other paw hides a turkey drumstick
behind its back. Around it: the toppled roast turkey on the floor,
smashed plates, spilled cranberry sauce, gravy on its muzzle, and a
glowing Christmas tree behind the wreckage. Raised brows, flattened
ears and a sideways glance sell the fake innocence; the evidence tells
the real story at a glance, even at thumbnail size.

## Run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes to a chosen path (local test)
```

`main.py` is pure Python standard library. It validates the bundled
`entry.png` (PNG signature, IHDR dimensions ≤ 1024×1024, size ≤ 1 MiB,
IEND trailer), copies it byte-for-byte to the output path, then reads
the output back and verifies it matches exactly.

## Files

- `entry.png` — the final artwork, 1024×1024 PNG.
- `main.py` — validator/copier described above.
- `CANDIDATES.md` — the 18-concept ladder and scoring behind the pick.
- `STRATEGY.md` — why this concept, briefly.
- `LICENSE` — MIT.
