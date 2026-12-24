# Contributing

nupen is drawn in Python. The approved glyphs are locked: a test fails when a point, a width or a kerning pair moves.

## Files

| File | Holds |
|---|---|
| `sources/nupen/measures.py` | heights and weights |
| `sources/nupen/pen.py` | the curve, the corners, the outline, the register of glyphs |
| `sources/nupen/pieces.py` | stem, bend, bowl, ring, arm end, stroke, dot |
| `sources/nupen/lowercase.py`, `capitals.py`, `figures.py`, `signs.py`, `code.py`, `maths.py`, `marks.py` | the glyphs |
| `sources/nupen/spacing.py` | white and kerning of the letters; figures and signs keep theirs next to the drawings |
| `sources/nupen/build.py` | makes the font files |

`measures`, `pen` and `pieces` do not know any glyph. The glyph files import from them, never the other way round.

## How a glyph is written

A glyph is a function. It takes a weight and returns an outline and its width.

```python
@glyph('r')                                    # the character it draws
def r(w):                                      # its glyph name; w is always the weight
    """An arm, not half an n: it ends flat, so r stays open next to round letters."""
    width = w.stem + reach(w)                  # sizes come from the weight where they can
    outer, inner = arm_end(w.bar)              # a piece: the two corners at the end of an arm
    return Outline([                           # raw corners (x, y, corner), clockwise
        (0, 0, w.corner),                      # y = 0 is the baseline
        (0, X_HEIGHT, w.corner),
        (width, X_HEIGHT, outer),
        (width, X_HEIGHT - w.bar, inner),
        (w.stem, X_HEIGHT - w.bar, w.inner_corner),
        (w.stem, 0, w.corner),
    ]), width
```

- One unit is 1/72 of the x-height, y points up, the outline starts at x = 0
- A corner is a size, a bend `(before, after)`, or `ArmCorner(bar)`. The top of `pen.py` explains them
- `Outline` can `add`, `cut`, `shift`, `mirror`, `flip`, `turn`, `rotate` and `weld`. Weld last: it rounds the raw corners where strokes meet
- The white on both sides is not part of the drawing. Add `left, right` to `SIDES`: for letters in `spacing.py`, for figures and signs in the file that draws them. The build stops with a message if a glyph has none, or two
- Take a piece before you write points, and another glyph before you take a piece: `₿` starts from `B(w)`

## Add a glyph

1. Draw it in the file it belongs to, and give it its white in `SIDES`
2. Kern it if it needs it, in the `KERN` next to that `SIDES`
3. Add the character to `LETTERS` or `SIGNS` in `tests/test_font.py`, and to `SET` in `specimen/build.py`. The test and the specimen stop if one is missing
4. Add it to a sheet in `proofs/render.py`: letters in `letters`, the rest in `figures_and_signs`. Nothing warns if it is missing
5. Add it to its group in `docs/glyphs.md`, and raise the count of characters there and in `README.md`. In `CHANGELOG.md`, name it in the entry of the next version
6. Build the fonts, the specimen and the proofs, and run the tests
7. Lock it once it is approved, as below. Until then `test_nothing_locked_moves` does not protect it: the test only reports its kerning, if it has any

## Style

- Names say what a thing is. Only `w` for the weight, `x` and `y` for places stay short
- One docstring for each glyph that needs one. It says why the form is as it is, not what the code does
- A number found by eye may stand in the code. Give it a name if it is used twice
- No history, names of people or dates in the code. That is what git is for
- Lines up to 120. `uvx ruff check` finds the rest. Do not run a formatter, point lists read better by hand

## Build and test

```sh
uv run python -m nupen.build     # writes fonts/otf, fonts/ttf and fonts/woff2
uv run pytest -q tests
```

Build after every change to the sources, because the font files are kept in the repo and a test compares them.

Only Bold is drawn. `uv run python -m nupen.build Medium` works, but nobody has judged the result.

## How a change gets locked

1. Draw, build, look at the proofs. `test_nothing_locked_moves` now fails and lists what moved. A new glyph without kerning does not show there
2. Check that the list holds only what you wanted to change
3. Show it, before and after, large and in words
4. Only after it is approved: `uv run python tests/lock.py fonts/otf/nupen-Bold.otf`. It prints what it changes in the lock
5. Commit sources, fonts and `tests/locked.json` together

Never lock to make a test pass.

## The specimen

`uv run python specimen/build.py` writes `specimen/index.html` and the pictures in `docs/`. The small text of the page is set in the font of the system.

`specimen/fonts` holds five counterexamples: pointed, soft, knotted, starved and flying. Each has a few letters, drawn wrong on purpose, to show what a law prevents. They are kept as files, have no sources here and cannot be rebuilt.
