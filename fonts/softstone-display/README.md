# softstone display

The typeface of softstone. A few pieces, a few laws, and every letter composed from them. Warm comes from one wide bend, reliable from the straight stem that stands against it.

![softstone display, all letters, the figures and some signs](proofs/softstone-display.png)

![the word softstone in the five weights, from Regular to Black](docs/family.svg)

It is made for names and headlines. From about 20 px up it is at home. For long text and small interface labels take another face.

## Use it

**On a computer:** install the files in [`fonts/otf`](fonts/otf). If a program does not take otf, use those in [`fonts/ttf`](fonts/ttf). Regular and Bold are linked, so the B button of a program turns one into the other. Some programs list Medium, SemiBold and Black as families of their own, like `softstone display Medium`.

**On the web:** copy the weights you use from [`fonts/woff2`](fonts/woff2) next to your css. Each one is about 13 kB and gets its own `@font-face` with its own `font-weight`.

```css
@font-face {
  font-family: "softstone display";
  src: url(softstone-display-Regular.woff2) format('woff2');
  font-weight: 400;
  font-display: swap;
}

@font-face {
  font-family: "softstone display";
  src: url(softstone-display-Bold.woff2) format('woff2');
  font-weight: 700;
  font-display: swap;
}

h1 {
  font: 700 64px/1.1 "softstone display", system-ui, sans-serif;
}
```

Kerning is part of the font and works without a setting. A very large line may stand a little tighter, about `letter-spacing: -.012em`.

A browser places underlines by its own rule. To get the line of the font, with the height and weight of `_`, add:

```css
a {
  text-decoration-thickness: from-font;
  text-underline-position: from-font;
}
```

## What is in it

Five weights with the same 178 characters and the same heights:

| Weight | `font-weight` | File | How it was made |
|---|---|---|---|
| Regular | 400 | `softstone-display-Regular` | drawn |
| Medium | 500 | `softstone-display-Medium` | calculated between Regular and Bold |
| SemiBold | 600 | `softstone-display-SemiBold` | calculated between Regular and Bold |
| Bold | 700 | `softstone-display-Bold` | drawn; the measure for all others |
| Black | 900 | `softstone-display-Black` | drawn |

There is no 800. A browser that is asked for it takes Black.

| | |
|---|---|
| Letters | a to z, A to Z |
| Figures | 0 to 9, ¹ ² ³ ¼ ½ ¾ |
| Text | points, quotes, brackets, dashes, & @ # % § ¶ © ® ™ and more |
| Code and maths | < > \ ^ ` ~ \| + − × ÷ ≠ ≈ ≤ ≥ ∞ √ ∑ π µ |
| Money | $ € £ ¥ ¢ ₹ ₿ |
| Interface | ← ↑ → ↓ ↗ ↵ ✓ ✕ ● ○ ■ □ ▲ ★ ⌘ ⌥ ⇧ and more |

The whole list is in [docs/glyphs.md](docs/glyphs.md). To see it, and to type with it in every weight, download [specimen/index.html](specimen/index.html) and open it in a browser. It is one file and works offline.

## Build and test

The letters are drawn in Python. You need [uv](https://docs.astral.sh/uv/). Run the commands in this folder, `fonts/softstone-display/`.

```sh
uv run python -m softstone_display.build           # all weights: fonts/otf, fonts/ttf, fonts/woff2
uv run pytest -q tests                 # nothing approved has moved, the files are current
uv run python specimen/build.py        # specimen/index.html and the pictures of the docs
uv run python proofs/render.py         # pictures to judge by, in proofs/out; needs Chrome
```

All five weights are approved and locked: a test fails when a point, a width or a kerning pair moves. How to change one is in [CONTRIBUTING.md](CONTRIBUTING.md).

## Where things are

| Folder | Holds |
|---|---|
| `fonts/` | the finished files: otf, ttf, woff2 |
| `sources/softstone_display/` | the drawings, and the build that turns them into fonts |
| `docs/` | how the face works and why |
| `specimen/` | the page that shows the face |
| `proofs/` | pictures for judging a change |
| `tests/` | the lock on approved glyphs, and checks of the files |

To understand the design, read in this order:

1. [primer.md](docs/primer.md): type design in ten minutes, on these letters
2. [pieces.md](docs/pieces.md): the strokes, and how letters grow from each other
3. [laws.md](docs/laws.md): how pieces meet and how heavy they are
4. [spacing.md](docs/spacing.md): the white between letters
5. [glyphs.md](docs/glyphs.md): every character, in groups
6. [decisions.md](docs/decisions.md): what was decided, and why

## Status

All five weights are complete, approved and locked. Next:

- A variable font. Many outlines have a different number of points from weight to weight, so they have to be matched first
- Letters with accents
- Figures of equal width, for tables
- A higher hyphen in front of >, so that `->` makes a straight arrow

## License

Proprietary, all rights reserved. Copyright 2026 Gor Arakelyan. See [LICENSE](LICENSE).
