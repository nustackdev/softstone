# Contributing

An icon is drawn in Python. How a drawing works, and what makes it one of ours, is in [docs/guide.md](docs/guide.md). This page is about the files, the tools and the lock.

## Files

| File | Holds |
|---|---|
| `sources/softstone_icons/icons/<name>.py` | one icon: the drawing, the lucide name, category, tags and status, and why it has a natural curve if it has one |
| `sources/softstone_icons/pen.py` | our curve and the natural ones, points and bends, lines, joining and cutting, soft corners, the svg path |
| `sources/softstone_icons/icon.py` | what an icon is made of: `body`, `line`, `hole`, `dot` and the others, and how both states come from them |
| `sources/softstone_icons/parts.py` | shared drawings: page, folder, person, arrow, badge, slash |
| `sources/softstone_icons/library.py` | finds and loads icons, the categories, the list |
| `sources/softstone_icons/build.py` | writes the svgs |
| `sources/softstone_icons/check.py` | the rules that can be measured |
| `sources/softstone_icons/plan.py` | what is approved, drafted and open |

`pen` knows no icon, `icon` knows no drawing, `parts` knows no icon file. Imports go only this way.

## Add an icon

1. Draw it in a file of its own, `sources/softstone_icons/icons/<name>.py`, with `STATUS = 'draft'`
2. Look at it: `uv run python proofs/render.py show <name>`. Draw it again
3. Draw with our curve. Only if the icon breaks with it, add one with a natural curve (`arc`, `wheel`, `ellipse`) in `variants/` and say what broke, in one line: `CURVE = 'the arrow turns, a squircle stops it'`. [Ours or natural?](docs/guide.md#our-curve) has the examples
4. `uv run python -m softstone_icons.check <name>`, then `uv run python -m softstone_icons.build <name>`
5. Commit three files: the drawing and its two svgs

Nothing else has to change, so many people can do this at the same time. No table is kept by hand: the build, the check, the tests, the specimen and the plan find the icons by their files.

The specimen and the pictures of the docs are made again by one person when a batch is done, not with every icon.

## Change a shared part

A change in `pen.py`, `icon.py` or `parts.py` may move many icons. Build all, look at `uv run python proofs/render.py all`, and run the tests: they name every approved icon that moved.

## How an icon gets locked

An approved icon is locked: `test_nothing_locked_moves` fails when a point of it moves.

1. The icon went through [the loop](docs/loop.md) and was approved
2. Set `STATUS = 'approved'` in its file
3. `uv run python tests/lock.py <name>`. It prints what it changes, and refuses drafts and icons that do not pass the check
4. Commit the drawing, its svgs and `tests/locked/<name>.json` together

A change of an approved icon goes the same way: draw, look, show it before and after, and lock again only after it was approved. A test fails if an approved icon has no lock, or a draft has one.

Never lock to make a test pass.

## Rules of the check

`uv run python -m softstone_icons.check` holds box, line, white, curve, corners, crumbs, the svg, the shared outer shape and the words. `RULES` in `check.py` lists them. If a rule is really wrong for one icon, say so in its file with the reason: `ALLOWED = {'thick': 'three lines meet in one corner'}`.

Every bend is our curve or a true arc. Any icon may have arcs, no list says which, but the check fails when it has one and no `CURVE` with the reason, in a file of `variants/` too. A circle made of many short bends is refused, whatever the file says; only the approved `cog` still has one. The check only sees that a reason is there. Whether it is a good one is seen by the reviewer.

`--report` prints numbers without a verdict: how dark an icon is next to its category, where its middle lies, which long edges miss the pixels at 16.

## Style

- Names say what a thing is. Only `x` and `y`, `l t r b` for the sides and `w` for a width stay short
- One docstring for each icon: what it is made of, or why it is as it is. It never says what the code does
- A number found by eye may stand in the code
- No history, names of people or dates in the code. That is what git is for
- Lines up to 120. `uv run ruff check` finds the rest. Do not run a formatter, point lists read better by hand

## Sheets

`uv run python proofs/render.py --help` lists them. They need Chrome and land in `proofs/out`, which is not kept in the repo. `readme` writes the one picture that is.

The key of a blind sheet goes to `proofs/out/keys`, never into the folder of the sheets. Give a reader the folder of the sheets only.

## The specimen and the pictures of the docs

```sh
uv run python specimen/build.py        # specimen/index.html, docs/laws/*.svg
uv run python specimen/guide.py        # docs/guide/*.png; needs Chrome
uv run python proofs/render.py readme  # proofs/icons.png; needs Chrome
```

The specimen takes its titles from `../fonts/softstone-display`, so it is built inside this repo. `specimen/mistakes.json` holds forms that were dropped on the way. They show what a rule prevents and have no sources here.

## The reference

`uv run python reference/update.py path/to/node_modules/lucide-react` copies the lucide icons of `docs/list.md` and their license. Do it when the list grows or lucide changes a form.
