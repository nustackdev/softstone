# nupen

The typeface of nustack. A few pieces, a few laws, and every letter composed from them. Warm comes from one wide bend, reliable from the straight stem that stands against it.

![nupen, all letters, the figures and some signs](proofs/nupen.png)

It is made for names and headlines. From about 20 px up it is at home. For long text and small interface labels take another face.

## Use it

**On a computer:** install [`fonts/otf/nupen-Bold.otf`](fonts/otf/nupen-Bold.otf). If a program does not take otf, use the file in `fonts/ttf`.

**On the web:** copy [`fonts/woff2/nupen-Bold.woff2`](fonts/woff2/nupen-Bold.woff2) next to your css.

```css
@font-face {
  font-family: nupen;
  src: url(nupen-Bold.woff2) format('woff2');
  font-weight: 700;
  font-display: swap;
}

h1 {
  font: 700 64px/1.1 nupen, system-ui, sans-serif;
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

One weight, Bold, with 178 characters:

| | |
|---|---|
| Letters | a to z, A to Z |
| Figures | 0 to 9, ¹ ² ³ ¼ ½ ¾ |
| Text | points, quotes, brackets, dashes, & @ # % § ¶ © ® ™ and more |
| Code and maths | < > \ ^ ` ~ \| + − × ÷ ≠ ≈ ≤ ≥ ∞ √ ∑ π µ |
| Money | $ € £ ¥ ¢ ₹ ₿ |
| Interface | ← ↑ → ↓ ↗ ↵ ✓ ✕ ● ○ ■ □ ▲ ★ ⌘ ⌥ ⇧ and more |

The whole list is in [docs/glyphs.md](docs/glyphs.md). To see it, and to type with it, download [specimen/index.html](specimen/index.html) and open it in a browser. It is one file and works offline.

## Build and test

The letters are drawn in Python. You need [uv](https://docs.astral.sh/uv/). Run the commands in this folder, `nupen/`.

```sh
uv run python -m nupen.build           # fonts/otf, fonts/ttf, fonts/woff2
uv run pytest -q tests                 # nothing approved has moved, the files are current
uv run python specimen/build.py        # specimen/index.html and the pictures of the docs
uv run python proofs/render.py         # pictures to judge by, in proofs/out; needs Chrome
```

The approved glyphs are locked: a test fails when a point, a width or a kerning pair moves. How to change one is in [CONTRIBUTING.md](CONTRIBUTING.md).

## Where things are

| Folder | Holds |
|---|---|
| `fonts/` | the finished files: otf, ttf, woff2 |
| `sources/nupen/` | the drawings, and the build that turns them into fonts |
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

Bold is finished. Next:

- Lighter and heavier weights, each drawn and judged like Bold
- A variable font from them
- Letters with accents
- Figures of equal width, for tables
- A higher hyphen in front of >, so that `->` makes a straight arrow

## License

Proprietary, all rights reserved. Copyright 2026 Gor Arakelyan. See [LICENSE](LICENSE).
