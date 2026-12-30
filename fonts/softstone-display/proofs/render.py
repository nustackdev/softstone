"""Pictures to judge the font by.

    uv run python proofs/render.py [sheet ...]                   Bold, into proofs/out
    uv run python proofs/render.py --weight Regular [sheet ...]  another weight, into proofs/out/Regular
    uv run python proofs/render.py family                        all weights under each other, into proofs/out
    uv run python proofs/render.py family --text "Bag 8&"        the same with a text of your own
    uv run python proofs/render.py ... --to /tmp/mine            into another folder; not for the specimen

Without names all sheets of one weight are made, for Bold the specimen too. They are set in Chrome from fonts/woff2, so
they show what a reader gets: build the fonts first. Only the picture of the README is kept in the repo, as
proofs/softstone-display.png."""
import argparse
import html
import sys
from base64 import b64encode
from pathlib import Path

from playwright.sync_api import sync_playwright

from softstone_display.measures import WEIGHTS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'proofs/out'
SMALL = 'abcdefghijklmnopqrstuvwxyz'
CAPITALS = SMALL.upper()
PLAIN, COBALT, VIOLET, PINK, QUIET = '#eef2f7', '#6a9df8', '#a888f3', '#e671a7', '#a9b5c7'

STYLE = f"""
* {{ margin: 0; box-sizing: border-box }}
body {{ background: #0f1826; color: {PLAIN}; font-family: "softstone display"; padding: 48px 56px 64px }}
p {{ line-height: 1.25; white-space: nowrap }}
.light {{ background: #fff; color: #0f1826; margin: 40px -56px -64px; padding: 40px 56px 64px }}
"""


def line(text, size, colour='inherit'):
    return f'<p style="font-size:{size}px;color:{colour}">{html.escape(text)}</p>'


def between(letters, neighbour):
    """every letter between two neighbours that set the rhythm: nanbncn"""
    return neighbour + ''.join(letter + neighbour for letter in letters)


# ---------- the sheets
def letters():
    """Is every letter of one family, and is any of them darker than the others?"""
    small = ['abcdefghi', 'jklmnopqr', 'stuvwxyz']
    capitals = ['ABCDEFGHI', 'JKLMNOPQR', 'STUVWXYZ']
    groups = ['nhmuy abdpqg oces', 'ijltfr kvwxz', 'HILTEF OCDGQSJUBPR', 'AVWXYZKMN 0O l1I']
    return ''.join(line(t, 232) for t in small + capitals) + ''.join(line(t, 120, QUIET) for t in groups)


def words():
    """Do the letters hold together, and does a word stand on its line?"""
    return (line('softstone display', 170) + line('limestone pebble river', 130)
            + line('hamburgevons minimum', 104) + line('human number many happy', 84)
            + line('Make New Waves, York', 104) + line('Quick Docs Bridge, Hill Title', 84)
            + line('The quick brown fox jumps over the lazy dog', 56)
            + line('Sphinx of black quartz, judge my vow', 56)
            + line('A calm place to work. Warm and reliable, every day.', 48)
            + line('STILL FILLING MY JAZZ KIT WITH AVOCADO TOAST', 48))


def spacing():
    """Is the white even? First each letter among n and o, then the pairs that lean on kerning."""
    halves = SMALL[:13], SMALL[13:]
    thirds = CAPITALS[:9], CAPITALS[9:18], CAPITALS[18:]
    return (line('nnnooonon HHHOOOHOH', 100)
            + ''.join(line(between(half, side), 62) for side in 'no' for half in halves)
            + ''.join(line(between(third, side), 58, QUIET) for side in 'HO' for third in thirds)
            + line('ke ka kv ra ro ry rt tt ff ll li ly gj yj', 72)
            + line('To Ta Ty Va We Yo Fa Po AV AT AY LT LY KO', 66)
            + line('“A” L’ T. y, r. f) (j 11 74 $4 /a 7/7 - T – Y', 66))


def figures_and_signs():
    """Do figures and signs stay quiet next to letters, and is every dot the same?"""
    rows = [
        (170, PLAIN, ['0123456789']),
        (104, COBALT, ['. , : ; … · • ! ? ¡ ¿ & @', '( ) [ ] { } / \\ | - – — _ *',
                     '“ ” ‘ ’ " \' „ ‚ « » ‹ › # %']),
        (104, VIOLET, ['+ − × ÷ = ± ≠ ≈ < > ≤ ≥', '√ ∑ ∞ π µ ¬ ‰ ¹ ² ³ ½ ¼ ¾',
                       '$ € £ ¥ ¢ ₹ ₿ ^ ~ ` ° ′ ″', '§ ¶ † ‡ © ® ™ № ª º']),
        (104, PINK, ['← ↑ → ↓ ↔ ↖ ↗ ↘ ↙ ↵ ✓ ✕', '● ○ ■ □ ▲ ▼ ◀ ▶ ★ ⌘ ⌥ ⇧']),
        (76, PLAIN, ['Why not? Q&A, (yes!) “It’s softstone”', 'v0.1.14 → $49.99, 24 of 100, 99%',
                     'a | b || c, ~/src <T> `npm run` C:\\src',
                     'x² + y² = r², 24° ± 1, £49 ¥1,048 ½', 'Docs ↗ ★ 4.9 ● Live ✓ Done ⌘K', 'O0 l1I S5 B8 Z2 G6']),
    ]
    return ''.join(line(text, size, colour) for size, colour, texts in rows for text in texts)


def small_sizes():
    """Where does it stop being comfortable? This is a face for headlines, so the smallest lines are a limit test."""
    text = 'People and tools work in one place: 24 rooms, v0.1.14, $49.99 (yes!) @softstone'
    sizes = ''.join(line(f'{size}  {text}', size) for size in (32, 24, 20, 18, 16, 14, 12))
    return sizes + f'<div class="light">{sizes}</div>'


README = """
<style>
body { padding: 28px 0 12px }
p:first-of-type { line-height: 1.16 }
</style>
<script>
// Every line gets the size at which its black, without the white on both sides, is 1240 wide.
document.fonts.load('100px "softstone display"').then(() => {
  const pen = document.createElement('canvas').getContext('2d')
  pen.font = '100px "softstone display"'
  for (const line of document.querySelectorAll('p')) {
    const { actualBoundingBoxLeft: left, actualBoundingBoxRight: right } = pen.measureText(line.textContent)
    const scale = 1240 / (left + right)
    line.style.fontSize = 100 * scale + 'px'
    line.style.marginLeft = 100 + left * scale + 'px'
  }
})
</script>"""


def readme():
    """The picture of the README: the name, and under it lines that end where it ends."""
    lines = 'softstone display', 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', '0123456789 &@#%?! “”() →✓★⌘'
    return ''.join(f'<p>{html.escape(text)}</p>' for text in lines) + README


SHEETS = {f.__name__: f for f in (letters, words, spacing, figures_and_signs, small_sizes, readme)}


def family(text=None):
    """Do the weights speak with one voice, and are the steps between them even? Large, in words and small, on dark and
    on light."""
    def weights(text, size):
        return ''.join(f'<div style="font-family:softstone-display-{w.name}">{line(text, size)}</div>' for w in WEIGHTS)

    if text:
        large, middle, small = [text], text, text
    else:
        large = ['noaesgkm', 'HOSR028&']
        middle, small = 'Make some games & 280 names', 'Some human makes games on a smoke machine & 280 HORSES'
    sizes = weights(middle, 64) + weights(small, 20)
    return ''.join(weights(t, 200) for t in large) + sizes + f'<div class="light">{sizes}</div>'


# ---------- rendering
def overflow(page):
    """how far the content runs over the right side: a sheet that cuts letters off proves nothing"""
    return page.evaluate('document.documentElement.scrollWidth - innerWidth')


def face(name, weight):
    """the woff2 of a weight as css, under this name"""
    data = b64encode((ROOT / f'fonts/woff2/softstone-display-{weight}.woff2').read_bytes()).decode()
    return f'@font-face {{ font-family: {name}; src: url(data:font/woff2;base64,{data}) }}'


def render(browser, name, fonts, content, path):
    # Small sizes at one pixel to a point, as on a plain screen. The rest twice as fine.
    page = browser.new_page(viewport={'width': 1440, 'height': 400},
                            device_scale_factor=1 if name == 'small_sizes' else 2)
    page.set_content(f'<style>{fonts}{STYLE}</style>{content}')
    page.evaluate('document.fonts.ready')
    if overflow(page) > 0:  # a heavy weight needs a wider sheet
        page.set_viewport_size({'width': 1440 + overflow(page) + 56, 'height': 400})
    page.screenshot(path=path, full_page=True)
    print(path)
    page.close()


def render_specimen(browser):
    """the specimen on a wide screen and on a phone, section by section"""
    for name, width in (('wide', 1440), ('phone', 390)):
        page = browser.new_page(viewport={'width': width, 'height': 900})
        page.on('pageerror', lambda error: print('error in the page:', error))
        page.goto(f'file://{ROOT}/specimen/index.html')
        page.evaluate('document.fonts.ready')
        page.add_style_tag(content='nav, .shown, .switch { position: static !important }')
        for section in page.query_selector_all('header, section'):
            section.screenshot(path=OUT / f'specimen-{name}-{section.get_attribute("id")}.png')
        print(f'proofs/out/specimen-{name}-*.png', f'runs over by {overflow(page)} px' if overflow(page) > 0 else '')
        page.close()


def main():
    parser = argparse.ArgumentParser(description='Pictures to judge the font by.')
    parser.add_argument('sheets', nargs='*', metavar='sheet', help=' '.join([*SHEETS, 'specimen', 'family']))
    parser.add_argument('--weight', default='Bold', choices=[w.name for w in WEIGHTS])
    parser.add_argument('--text', help='what the sheet family shows')
    parser.add_argument('--to', type=Path, metavar='folder', help='where the pictures go instead of proofs/out')
    chosen = parser.parse_args()
    names, bold = chosen.sheets, chosen.weight == 'Bold'
    unknown = set(names) - {*SHEETS, 'specimen', 'family'}
    if unknown:
        sys.exit(f'no sheet {", ".join(unknown)}. There are: {", ".join([*SHEETS, "specimen", "family"])}')
    out = chosen.to or (OUT if bold else OUT / chosen.weight)
    out.mkdir(parents=True, exist_ok=True)
    fonts = face('"softstone display"', chosen.weight)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel='chrome')
        for name in names or SHEETS:
            if name in SHEETS:
                kept = name == 'readme' and bold and not chosen.to
                path = ROOT / 'proofs/softstone-display.png' if kept else out / f'{name}.png'
                render(browser, name, fonts, SHEETS[name](), path)
        if 'family' in names:
            render(browser, 'family', ''.join(face(f'softstone-display-{w.name}', w.name) for w in WEIGHTS),
                   family(chosen.text), (chosen.to or OUT) / 'family.png')
        if bold and not names and not chosen.to or 'specimen' in names:
            render_specimen(browser)
        browser.close()


if __name__ == '__main__':
    main()
