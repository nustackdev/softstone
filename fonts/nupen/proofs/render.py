"""Pictures to judge the font by: uv run python proofs/render.py [sheet ...]

Without names all sheets are made. They are set in Chrome from fonts/woff2, so they show what a reader gets, and land in
proofs/out. Only the picture of the README is kept in the repo, as proofs/nupen.png. Build the fonts first."""
import html
import sys
from base64 import b64encode
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'proofs/out'
FONT = b64encode((ROOT / 'fonts/woff2/nupen-Bold.woff2').read_bytes()).decode()
SMALL = 'abcdefghijklmnopqrstuvwxyz'
CAPITALS = SMALL.upper()
PLAIN, BLUE, VIOLET, PINK, QUIET = '#eef2f7', '#4b8eff', '#b65fff', '#f63fc2', '#a9b5c7'

STYLE = f"""
@font-face {{ font-family: nupen; src: url(data:font/woff2;base64,{FONT}) }}
* {{ margin: 0; box-sizing: border-box }}
body {{ background: #0f1826; color: {PLAIN}; font-family: nupen; padding: 48px 56px 64px }}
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
    return (line('nuspace nustack', 170) + line('nudle nuverse nupen', 130)
            + line('hamburgevons minimum', 104) + line('human number many happy', 84)
            + line('Make New Waves, York', 104) + line('Quick Docs Bridge, Hill Title', 84)
            + line('The quick brown fox jumps over the lazy dog', 56)
            + line('Sphinx of black quartz, judge my vow', 56)
            + line('Your computational space. Human-first. Agent-native.', 48)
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
        (104, BLUE, ['. , : ; … · • ! ? ¡ ¿ & @', '( ) [ ] { } / \\ | - – — _ *',
                     '“ ” ‘ ’ " \' „ ‚ « » ‹ › # %']),
        (104, VIOLET, ['+ − × ÷ = ± ≠ ≈ < > ≤ ≥', '√ ∑ ∞ π µ ¬ ‰ ¹ ² ³ ½ ¼ ¾',
                       '$ € £ ¥ ¢ ₹ ₿ ^ ~ ` ° ′ ″', '§ ¶ † ‡ © ® ™ № ª º']),
        (104, PINK, ['← ↑ → ↓ ↔ ↖ ↗ ↘ ↙ ↵ ✓ ✕', '● ○ ■ □ ▲ ▼ ◀ ▶ ★ ⌘ ⌥ ⇧']),
        (76, PLAIN, ['Why not? Q&A, (yes!) “It’s nuspace”', 'v0.1.14 → $49.99, 24 of 100, 99%',
                     'a | b || c, ~/nu <T> `nu run` C:\\nu',
                     'x² + y² = r², 24° ± 1, £49 ¥1,048 ½', 'Docs ↗ ★ 4.9 ● Live ✓ Done ⌘K', 'O0 l1I S5 B8 Z2 G6']),
    ]
    return ''.join(line(text, size, colour) for size, colour, texts in rows for text in texts)


def small_sizes():
    """Where does it stop being comfortable? nupen is a face for headlines, so the smallest lines are a limit test."""
    text = 'Humans and agents work in one place: 24 rooms, v0.1.14, $49.99 (yes!) @nustack'
    sizes = ''.join(line(f'{size}  {text}', size) for size in (32, 24, 20, 18, 16, 14, 12))
    return sizes + f'<div class="light">{sizes}</div>'


README = """
<style>
body { padding: 0 0 54px }
p:first-of-type { line-height: 1.16; margin-top: -62px }
</style>
<script>
// Every line gets the size at which its black, without the white on both sides, is 1240 wide.
document.fonts.load('100px nupen').then(() => {
  const pen = document.createElement('canvas').getContext('2d')
  pen.font = '100px nupen'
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
    lines = 'nupen', 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', '0123456789 &@#%?! “”() →✓★⌘'
    return ''.join(f'<p>{html.escape(text)}</p>' for text in lines) + README


SHEETS = {f.__name__: f for f in (letters, words, spacing, figures_and_signs, small_sizes, readme)}


# ---------- rendering
def overflow(page):
    """how far the content runs over the right side: a sheet that cuts letters off proves nothing"""
    return page.evaluate('document.documentElement.scrollWidth - innerWidth')


def render(browser, name):
    # Small sizes at one pixel to a point, as on a plain screen. The rest twice as fine.
    page = browser.new_page(viewport={'width': 1440, 'height': 400},
                            device_scale_factor=1 if name == 'small_sizes' else 2)
    page.set_content(f'<style>{STYLE}</style>{SHEETS[name]()}')
    page.evaluate('document.fonts.ready')
    path = ROOT / 'proofs/nupen.png' if name == 'readme' else OUT / f'{name}.png'
    page.screenshot(path=path, full_page=True)
    print(path.relative_to(ROOT), f'runs over by {overflow(page)} px' if overflow(page) > 0 else '')
    page.close()


def render_specimen(browser):
    """the specimen on a wide screen and on a phone, section by section"""
    for name, width in (('wide', 1440), ('phone', 390)):
        page = browser.new_page(viewport={'width': width, 'height': 900})
        page.on('pageerror', lambda error: print('error in the page:', error))
        page.goto(f'file://{ROOT}/specimen/index.html')
        page.evaluate('document.fonts.ready')
        page.add_style_tag(content='nav, .shown { position: static !important }')
        for section in page.query_selector_all('header, section'):
            section.screenshot(path=OUT / f'specimen-{name}-{section.get_attribute("id")}.png')
        print(f'proofs/out/specimen-{name}-*.png', f'runs over by {overflow(page)} px' if overflow(page) > 0 else '')
        page.close()


def main(names):
    unknown = set(names) - {*SHEETS, 'specimen'}
    if unknown:
        sys.exit(f'no sheet {", ".join(unknown)}. There are: {", ".join([*SHEETS, "specimen"])}')
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel='chrome')
        for name in names or SHEETS:
            if name in SHEETS:
                render(browser, name)
        if not names or 'specimen' in names:
            render_specimen(browser)
        browser.close()


if __name__ == '__main__':
    main(sys.argv[1:])
