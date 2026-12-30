"""Pictures to judge icons by.

    uv run python proofs/render.py show bell mail         large next to lucide, and real pixels at 16 px
    uv run python proofs/render.py triple [names]         lucide, outlined, filled in a row; without names all icons
    uv run python proofs/render.py pick key search        the variations in variants/, marked with their numbers only
    uv run python proofs/render.py blind 7 [names]        numbered and shuffled, no names; 7 is any number, it sets the order
    uv run python proofs/render.py all [names]            all in one view, 24 and 16 px, light and dark
    uv run python proofs/render.py ... --to /tmp/mine     into another folder

Everything lands in proofs/out. The key of a blind sheet goes to proofs/out/keys, away from the sheet, so that a reader
who gets the folder of the sheet cannot see it. Needs Chrome. Only the picture of the README is kept in the repo, as
proofs/icons.png: uv run python proofs/render.py readme."""
import argparse
import json
import random
import sys
from base64 import b64encode
from pathlib import Path

from playwright.sync_api import sync_playwright

from softstone_icons.build import every_path, paths
from softstone_icons.library import ROOT, STATES, load, names, variants

HERE = ROOT / 'proofs'
LUCIDE = json.loads((ROOT / 'reference/lucide.json').read_text())['icons']
INK, QUIET, HAIR = '#151a26', '#5b6272', '#dfe3ea'
LIGHT, DARK = ('#ffffff', INK), ('#15181f', '#eceef4')
STYLE = f'''<style>*{{box-sizing:border-box;margin:0}}body{{font:600 15px Inter,system-ui,sans-serif;color:{INK};background:#fff}}
svg,img{{display:block;flex:none}}p{{color:{QUIET};font-weight:500}}.r{{display:flex;align-items:center}}</style>'''


def ours(name, state, size):
    data = paths(name)[STATES.index(state)]
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="currentColor"><path d="{data}"/></svg>'


def lucide(name, size):
    """the lucide icon that ours stands for"""
    if name in names():
        name = load(name).lucide
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{LUCIDE.get(name, "")}</svg>')


def both(name, size, gap):
    return f'<div class=r style="gap:{gap}px">{"".join(ours(name, state, size) for state in STATES)}</div>'


class Studio:
    """one Chrome for all pictures of a run"""

    def __enter__(self):
        self.play = sync_playwright().start()
        self.chrome = self.play.chromium.launch(channel='chrome')
        return self

    def __exit__(self, *_):
        self.chrome.close()
        self.play.stop()

    def shoot(self, body, file, width, scale):
        page = self.chrome.new_page(viewport={'width': width, 'height': 60}, device_scale_factor=scale)
        page.set_content(STYLE + body)
        data = page.screenshot(full_page=True)
        page.close()
        if file:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)
            print(file)
        return data

    def pixels(self, body, width, scale, zoom):
        """a picture whose real pixels are enlarged"""
        data = b64encode(self.shoot(body, None, width, scale)).decode()
        return f'<img src="data:image/png;base64,{data}" style="width:{width * zoom}px;image-rendering:pixelated">'


# ---------- the sheets
def triple(studio, some, to):
    """Is it as clear, as large and as even as lucide, and does filled look like outlined filled in?"""
    for k in range(0, len(some), 5):
        rows = ''
        for name in some[k:k + 5]:
            small = ''.join(f'<div class=r style="gap:18px">{lucide(name, s)}{both(name, s, 18)}</div>' for s in (16, 24))
            large = f'{lucide(name, 200)}{both(name, 200, 44)}<div style="display:grid;gap:14px">{small}</div>'
            rows += (f'<div style="padding:18px 30px;border-bottom:1px solid {HAIR}">{name}'
                     f'<div class=r style="gap:44px;margin-top:12px">{large}</div></div>')
        head = ''.join(f'<p style="width:244px">{t}</p>' for t in ('lucide', 'outlined', 'filled'))
        studio.shoot(f'<div class=r style="padding:18px 30px 0">{head}</div>{rows}', to / f'triple-{k // 5 + 1}.png', 960, 1.6)


def pick(studio, some, to):
    """Which of the variations is best? The numbers are all the sheet says."""
    for name in some:
        found = variants(name)
        if not found:
            sys.exit(f'there is no variants/{name}-1.py')
        small = f'<div class=r style="gap:16px;margin-top:14px">{lucide(name, 24)}{lucide(name, 16)}</div>'
        cells = f'<div style="width:250px"><p>lucide</p>{lucide(name, 200)}{small}</div>'
        for variation in found:
            small = both(variation, 24, 16) + both(variation, 16, 16)
            cells += (f'<div><p>{variation.rsplit("-", 1)[1]}</p>{both(variation, 200, 26)}'
                      f'<div class=r style="gap:30px;margin-top:14px">{small}</div></div>')
        studio.shoot(f'<div style="display:flex;gap:44px;padding:20px 26px">{cells}</div>', to / f'pick-{name}.png',
                     350 + 470 * len(found), 1.4)


def blind(studio, order, some, to):
    """What is it? For a reader who never saw the icons: only the first answer counts."""
    some = list(some)
    random.Random(order).shuffle(some)
    sheets, keys = to / f'blind-{order}', to / 'keys'
    keys.mkdir(parents=True, exist_ok=True)
    (keys / f'blind-{order}.json').write_text(json.dumps(dict(enumerate(some, 1)), indent=1) + '\n')
    for state in STATES:
        cells = ''
        for number, name in enumerate(some, 1):
            picture = studio.pixels(f'<body style="width:16px">{ours(name, state, 16)}', 16, 2, 8)
            cells += f'<div style="padding:16px;border:1px solid {HAIR}">{number}{picture}</div>'
        studio.shoot(f'<div style="display:grid;grid-template-columns:repeat(6,1fr)">{cells}</div>', sheets / f'{state}.png', 980, 1)


def one_view(studio, some, to):
    """Is any of them larger, darker or stranger than the others?"""
    def band(colours):
        rows = ''
        for size, gap in ((24, 14), (16, 22)):
            for k in range(0, len(some), 10):
                rows += ''.join(f'<div class=r style="gap:{gap}px;margin-bottom:12px;padding-left:{12 - size / 2}px">'
                                + ''.join(ours(n, state, size) for n in some[k:k + 10]) + '</div>' for state in STATES)
        return f'<div style="background:{colours[0]};color:{colours[1]};padding:14px 16px 6px">{rows}</div>'
    studio.shoot(band(LIGHT) + band(DARK), to / 'all.png', 400, 5)


def show(studio, some, to):
    """For the one who draws: large next to lucide, then the real pixels at 16, on a plain and on a dense screen."""
    def rows(size, style):
        kinds = lucide, *(lambda n, s, state=state: ours(n, state, s) for state in STATES)
        return ''.join(f'<div class=r style="{style}">{"".join(kind(n, size) for n in some)}</div>' for kind in kinds)
    large = rows(200, 'gap:40px;margin-bottom:28px')
    studio.shoot(f'<div style="padding:20px">{large}</div>', to / 'show.png', 40 + 240 * len(some), 1)
    bands = ''.join(f'<div style="background:{ground};color:{ink};padding:5px 6px">{rows(16, "gap:9px;margin:5px 0")}</div>'
                    for ground, ink in (('#f9fafc', '#4e5158'), ('#15181f', '#bcc1cc')))
    width = max(160, 25 * len(some) + 3)
    pixels = studio.pixels(bands, width, 1, 4) + studio.pixels(bands, width, 2, 4)
    studio.shoot(pixels, to / 'show-16.png', width * 4, 1)


README = '''
house bell mail search settings user heart star trash-2 calendar
folder file-text image camera mic play cloud sun moon flame
terminal code git-branch database cpu bot rocket palette key lock
message-circle send phone map-pin compass plane car bike gift coffee
cat dog bird fish leaf flower tree-pine apple cake pizza
chart-pie layers wrench shield eye smile lightbulb book-open bookmark flag
'''.split()


def readme(studio):
    """a few icons from every corner of the set, in the colours of the brand. The specimen has them all"""
    cells = ''.join(f'<div class=r style="gap:8px;justify-content:center">{both(n, 30, 8)}</div>' for n in README)
    studio.shoot(f'<div style="background:#0f1826;color:#eef2f7;display:grid;grid-template-columns:repeat(10,1fr);gap:28px 0;'
                 f'padding:44px 24px">{cells}</div>', HERE / 'icons.png', 960, 2)


def main():
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    options.add_argument('sheet', choices=('show', 'triple', 'pick', 'blind', 'all', 'readme'))
    options.add_argument('names', nargs='*')
    options.add_argument('--to', type=Path, default=HERE / 'out')
    given = options.parse_args()
    order, some = None, given.names
    if given.sheet == 'blind':
        if not some or not some[0].isdigit():
            options.error('blind needs a number first: blind 7 bell mail')
        order, some = int(some[0]), some[1:]
    if given.sheet in ('show', 'pick') and not some:
        options.error(f'{given.sheet} needs names')
    some = some or names()
    if given.sheet != 'pick':
        every_path(some)
    with Studio() as studio:
        match given.sheet:
            case 'show':
                show(studio, some, given.to)
            case 'triple':
                triple(studio, some, given.to)
            case 'pick':
                pick(studio, some, given.to)
            case 'blind':
                blind(studio, order, some, given.to)
            case 'all':
                one_view(studio, some, given.to)
            case 'readme':
                readme(studio)


if __name__ == '__main__':
    main()
