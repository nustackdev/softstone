# nuglyph

The icons of nustack. One curve at the core, a few laws, and every icon composed from them. Warm comes from the curve, reliable from balance: weight, white and size agree, and nothing pulls.

![the approved icons of nuglyph, outlined and filled](proofs/nuglyph.png)

It draws with the same curve as the typeface [nupen](../nupen/README.md) and the pattern [nubend](../nubend/README.md).

## Use it

Every icon comes in two states with the same outer shape: [`svg/outlined`](svg/outlined) is the default, [`svg/filled`](svg/filled) means selected or on. Switching between them looks like the icon fills in.

An svg is one path in a box of 24, in the colour of the text around it:

```html
<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="..."/></svg>
```

They are made for 16 px next to labels of 13 and 14 px, and for 20 and 24. They hold when they are large too. Do not stretch them, do not add a stroke, and do not mix them with icons of another set in one row.

The names are those of [lucide](https://lucide.dev), so `trash-2` here stands for `trash-2` there. Names, tags, categories and status as one json for a product:

```sh
uv run python -m nuglyph.build --catalogue icons.json
```

## What is in it

[docs/list.md](docs/list.md) names the icons the set will have. An icon is a **draft** when it is drawn and passes the check, and **approved** when it went through [the whole loop](docs/loop.md). Only approved ones are locked and safe to build on. What is where today:

```sh
uv run python -m nuglyph.plan
```

To see them all, download [specimen/index.html](specimen/index.html) and open it in a browser. It is one file and works offline.

## Build and test

The icons are drawn in Python. You need [uv](https://docs.astral.sh/uv/). Run the commands in this folder, `nuglyph/`.

```sh
uv run python -m nuglyph.build         # all icons, svg/outlined and svg/filled
uv run python -m nuglyph.check         # does every icon keep the laws that can be measured
uv run pytest -q tests                 # nothing approved has moved, the files are current, the check finds what it should
uv run python specimen/build.py        # specimen/index.html and the pictures of docs/laws.md
uv run python proofs/render.py all     # pictures to judge by, in proofs/out; needs Chrome
```

How to draw an icon is in [docs/guide.md](docs/guide.md), how to change an approved one in [CONTRIBUTING.md](CONTRIBUTING.md).

## Where things are

| Folder | Holds |
|---|---|
| `svg/` | the finished files, outlined and filled |
| `sources/nuglyph/icons/` | the drawings, one file for each icon with everything that is said about it |
| `sources/nuglyph/` | the pen, the shared parts, the build and the check |
| `docs/` | how the set works and why |
| `specimen/` | the page that shows the set |
| `proofs/` | pictures for judging icons: next to lucide, variations, blind sheets |
| `reference/` | the lucide icons of the list, with their license |
| `tests/` | the lock on approved icons, and tests of the tools |

To understand the design, read in this order:

1. [laws.md](docs/laws.md): the voice, the curve, the laws
2. [guide.md](docs/guide.md): how to draw by them, with numbers and mistakes
3. [loop.md](docs/loop.md): how an icon gets approved
4. [list.md](docs/list.md) and [batches.md](docs/batches.md): what will be drawn, and in which order
5. [decisions.md](docs/decisions.md): what was decided, and why

## Status

1492 of the 1500 icons of the list are approved and locked. Next:

- Eight drafts are drawn again: `rectangle-circle`, `power-off`, `beer-off`, `citrus`, `cookie`, `croissant`, `egg`, `egg-off`
- A package for the products

## License

Proprietary, all rights reserved. Copyright 2026 Gor Arakelyan. The products of nustack may ship the icons as part of them. See [LICENSE](LICENSE). The lucide icons in `reference/` keep [their own license](reference/LICENSE).
