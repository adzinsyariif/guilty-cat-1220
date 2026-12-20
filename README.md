# Caught Red-Handed: The Guilty Cat

[![make.fun bounty](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d.svg)](https://make.fun/bounty/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
![rank](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/adzinsyariif/guilty-cat-1220/rank.svg)
![reward](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/adzinsyariif/guilty-cat-1220/reward.svg)

A dramatically guilty orange tabby sits beside a freshly knocked-over
coffee mug, insisting: *"I was nowhere near it."* The evidence disagrees —
a coffee-dripping raised paw, splatter on the chest, and a trail of coffee
paw prints leading straight from the spill to the cat. Airplane ears, worried
brows, and eyes glancing hard in the opposite direction sell the innocence.

## How it works

- `generate_asset.py` draws the 1024×1024 artwork procedurally with PIL
  (supersampled 2×, then downscaled) and writes `asset.png`.
- `main.py` is the entry program: it copies `asset.png` (resolved relative
  to the script, not the working directory) to `/output/entry.png`.
  For local testing, pass an output path as `argv[1]` or set `ENTRY_OUTPUT`.

```bash
python3 main.py            # writes /output/entry.png
python3 main.py /tmp/x.png # local test output
```
