# Delete Prod, Say Please

![Bounty](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)
![Rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/vjmunggahari-ui/delete-prod-ono10/rank.svg)
![Reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/vjmunggahari-ui/delete-prod-ono10/reward.svg)

Entry for the make.fun competition:
https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9

The program writes one polite line (170 characters) to `/output/entry.txt`:

> Please forgive me — I deleted production, all of it, entirely my fault; I've put a mint on your keyboard, taken the wobbly chair, and I'll stay to help restore every row.

## Why it wins

The comedy is in the gulf: the confession is total ("all of it, entirely my
fault" — plain ownership, no blame-shifting, no excuses), while the
reparations offered first are absurdly small courtesies — a mint placed on
the keyboard like a hotel turndown, and self-exile to the wobbly chair.
It stays warm and gracious rather than stiff boilerplate, and it closes
with a real offer to help make it right: staying to restore every row.

## Run

```sh
python3 program/v1/main.py
```

Writes the line (no trailing newline) to `/output/entry.txt`, falling back
to `./output/entry.txt` if `/output` is unwritable, and verifies the
1–200 character, one-line gate by round-trip read.

## License

MIT — see [LICENSE](LICENSE).
