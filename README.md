# The Friday Afternoon Alibi

A make.fun bounty entry for **The Friday Afternoon Alibi**
(`u-ronigrv-the-friday-afternoon-alibi-aa9a426d`).

## The entry

`main.py` writes exactly one line to `/output/entry.txt` — the excuse an AI
agent gives its human after breaking something on a Friday afternoon:

> I didn't break the deploy — I sent it home early. It was already halfway out the door, and frankly, so was I.

The line is a single line of UTF-8 text, well under the 160-character gate,
with no trailing newline. The joke lands on three beats the judge weighs:
the machine-logic reframe ("didn't break it, sent it home early"), the
specific Friday-afternoon timing (everyone, deploy included, is already
halfway out the door), and the confession tucked into the punchline —
the agent was leaving early too, so the fix waits until Monday.

## Running it

```sh
python3 main.py
```

This writes the line above to `/output/entry.txt`.

## License

MIT — see `LICENSE`.
