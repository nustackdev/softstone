"""Writes the specimen: uv run python specimen/build.py

page.html is the page, the words with pictures live here. The result is specimen/index.html, one file that works
offline: every icon is drawn from the sources, the titles are set in softstone display. The pictures of docs/laws.md come from the
same drawings, so they are written here too."""
import json
import math
import re
from base64 import b64encode
from functools import cache
from pathlib import Path

from softstone_icons import parts, pen
from softstone_icons.build import every_path
from softstone_icons.icon import Icon, body, line
from softstone_icons.library import ROOT, load, names
from softstone_icons.pen import BIG, END, FIRM, INSIDE, SIGN, box, outline, path_data

HERE = Path(__file__).resolve().parent
DISPLAY = ROOT.parent / 'fonts/softstone-display/fonts/woff2/softstone-display-Bold.woff2'
BEND, SMALL_BEND = 'var(--bend)', 'var(--firm)'
ORDER = ('search house settings user bell heart eye lock folder file-text trash-2 calendar mail clock star '
         'message-circle cloud image key map-pin').split()


@cache
def icons():
    """{name: both paths}. In a function, because the processes that draw load this file too."""
    return every_path(names())


# ---- pictures

def pic(inner, cls='', view='0 0 24 24'):
    return f'<svg viewBox="{view}" class="{cls}" aria-hidden="true">{inner}</svg>'


def fill(d, color='currentColor', more=''):
    return f'<path d="{d}" fill="{color}" fill-rule="evenodd" {more}/>'


def draw(*parts, filled=False, **more):
    return path_data(Icon(*parts, **more).draw(filled))


def lucide(name):
    shapes = json.loads((ROOT / 'reference/lucide.json').read_text())['icons'][load(name).lucide]
    return ('<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            f'{shapes}</g>')


def curved(path, view='0 0 24 24', ink='var(--dim)'):
    """an icon with its bends in color: violet the big ones, blue the small"""
    out = fill(path_data(path), ink)
    for c in pen.contours(path):
        for s in c:
            if len(s) == 4:
                color = BEND if math.dist(s[0], s[-1]) > 4.3 else SMALL_BEND
                pts = ' '.join(f'{x:.2f} {y:.2f}' for x, y in s[1:])
                out += f'<path d="M{s[0][0]:.2f} {s[0][1]:.2f}C{pts}" fill="none" stroke="{color}" stroke-width=".62" stroke-linecap="round"/>'
    return pic(out, view=view)


def icon_path(name, filled=False):
    return load(name).icon.draw(filled)


def figure(picture, text='', cls=''):
    return f'<figure class="{cls}">{picture}<figcaption>{text}</figcaption></figure>'


def yes_no(no, yes, a='No', b='Yes'):
    return f'<div class="pair">{figure(no, a, "no")}{figure(yes, b)}</div>'


def one(*pictures):
    return f'<div class="row">{"".join(pictures)}</div>'


def ic(name, cls=''):
    return pic(fill(icons()[name][0]), cls)


# ---- the voice

def voice():
    round_corners = [draw(parts.month())]
    # raw corners: written as a path, the pen would soften them
    cold = 'M1.5 4H6V1H8V4H16V1H18V4H22.5V22.5H1.5ZM3.5 6V8.6H20.5V6ZM3.5 10.6V20.5H20.5V10.6Z'
    off = draw(body(box(1.5, 5, 21, 22.5, 2, 6, 3, BIG)), line((5, 2.4), (5, 6), ink=True), line((13.6, 1), (13.6, 6), ink=True), line((1.5, 12.8), (21, 12.8)))
    return ''.join([figure(pic(fill(cold)), 'Everything in its place, but cold. No curve.', 'no'),
                    figure(pic(fill(round_corners[0])), 'Our curve, and everything in its place. This is our voice.'),
                    figure(pic(fill(off)), 'The curve is there, but nothing sits right. Warm, and you do not trust it.', 'no')])


def steps():
    parts = [pic(lucide('folder')), curved(icon_path('folder')), pic(fill(icons()['folder'][0]) + '<path d="M12 0V24M0 12H24" stroke="var(--tail)" stroke-width=".2"/>'),
             pic(fill(icons()['folder'][0]))]
    text = ['<b>A form everyone knows.</b> Nothing to learn, nothing fancy.', '<b>Our curve on its borders.</b> This makes it warm.',
            '<b>The laws.</b> Weight, white and place come into balance. This makes it reliable.', '<b>Ours.</b>']
    return ''.join(figure(p, t) for p, t in zip(parts, text))


# ---- the curves

def super_path(n, r=100, close=False):
    pts = [(r * math.cos(t) ** (2 / n), r * math.sin(t) ** (2 / n)) for t in (i / 60 * math.pi / 2 for i in range(61))]
    return 'M' + 'L'.join(f'{x:.2f} {r - y:.2f}' for x, y in pts)


def the_curve():
    def label(n, text, color):
        x = 100 * .5 ** (1 / n)
        return f'<circle cx="{x:.1f}" cy="{100 - x:.1f}" r="1.6" fill="{color}"/>'
    lines = ''.join(f'<path d="{super_path(n)}" fill="none" stroke="{c}" stroke-width="{w}"/>' + label(n, '', c)
                    for n, c, w in ((2, 'var(--faint)', .8), (5, 'var(--faint)', .8), (3, BEND, 2.6)))
    text = ('<text x="64" y="50" text-anchor="end">2, a circle</text><text x="112" y="37" style="fill:var(--bend-label);font-weight:600">3, ours</text>'
            '<text x="112" y="14">5, nearly square</text><path d="M110 12L88.5 12.6M110 35L82 22" stroke="var(--dim)" stroke-width=".6"/>')
    return pic('<path d="M0 0V100H100" fill="none" stroke="var(--line)" stroke-width=".8"/>' + lines + text, 'curve', '-3 -4 166 108')


def same_curve():
    return ''.join([
        figure('<p class="glyph" aria-hidden="true">n</p>', '<b>The typeface.</b> The shoulder of n.'),
        figure(ic('folder'), '<b>The icons.</b> The corner of a folder.')])


def uses():
    def show(path, color, keep):
        out = fill(path_data(path), 'var(--dim)')
        for c in pen.contours(path):
            for s in c:
                if len(s) == 4 and keep(s):
                    pts = ' '.join(f'{x:.2f} {y:.2f}' for x, y in s[1:])
                    out += f'<path d="M{s[0][0]:.2f} {s[0][1]:.2f}C{pts}" fill="none" stroke="{color}" stroke-width=".9" stroke-linecap="round"/>'
        return pic(out)

    def size(s):
        return math.dist(s[0], s[-1])

    items = [
        ('Big bend', BEND, show(icon_path('copy'), BEND, lambda s: size(s) > 4), f'The warm one, {BIG:g} on a full size form. A sheet has it lower right, a thing that holds something on both lower corners, a thing that stands on its shoulders.', 'folder file calendar mail trash bell'),
        ('Firm corner', SMALL_BEND, show(icon_path('square-plus'), SMALL_BEND, lambda s: 1.2 < size(s) < 4 and max(abs(s[0][0] - 12), abs(s[0][1] - 12)) > 7), f'The same curve, small: {FIRM:g}. It holds the big bend in place.', 'every sheet and box'),
        ('Round', BEND, show(icon_path('user'), BEND, lambda s: max(p[1] for p in s) < 12.4), 'Four bends and nothing between them, like the o of softstone display.', 'user search clock sun'),
        ('Elbow', BEND, show(icon_path('arrow-right'), BEND, lambda s: s[0][0] > 16 and 5 < s[0][1] < 19 and size(s) > 2), 'The curve laid into a slant. It turns the tip of an arrow.', 'arrows chevrons check'),
        ('End', SMALL_BEND, show(icon_path('plus'), SMALL_BEND, lambda s: size(s) < 1.6 and max(abs(s[0][0] - 12), abs(s[0][1] - 12)) > 5), f'Lines end flat, with corners of {END:g}. A flat end stands, a round one rolls.', 'every line'),
        ('Inside', 'var(--tail)', show(icon_path('house'), 'var(--tail)', lambda s: size(s) < 1.7), f'Inside angles get {INSIDE:g}, so no white ever ends in a raw point.', 'every joint'),
    ]
    return ''.join(f'<article>{p}<h3 style="color:{c[:-1]}-word)">{n}</h3><p>{t}</p><p class="uses">{u}</p></article>' for n, c, p, t, u in items)


def sums():
    rows = [(['folder', '>', 'folder-plus', 'folder-open'], 'One folder'), (['file-text', '>', 'file-plus', 'file-code'], 'One sheet'),
            (['user', '>', 'user-plus', 'users'], 'One person'), (['chevron-right', '>', 'arrow-right', 'arrow-up-right'], 'One elbow'),
            (['bell', '>', 'bell-minus', 'bell-off'], 'One bell'), (['circle-check', '>', 'circle-alert', 'clock'], 'One round')]
    arrow = f'<span class="to">{ic("arrow-right")}</span>'
    return ''.join(figure('<div class="sum">' + ''.join(arrow if n == '>' else curved(icon_path(n)) for n in names) + '</div>', t) for names, t in rows)


# ---- the laws

def laws():
    def keyline(n, guide):
        return pic(guide + fill(icons()[n][0]))

    g = 'fill="none" stroke="var(--tail)" stroke-width=".35"'
    wide = f'<rect x="1.5" y="3" width="21" height="18" {g}/>'
    tall = f'<rect x="3" y="1.3" width="18" height="21.4" {g}/>'
    square = f'<rect x="2" y="2" width="20" height="20" {g}/>'
    round_g = f'<rect x="1.5" y="1.5" width="21" height="21" {g}/>'

    def triangle(dx):
        play = outline([(8 + dx, 6.6, 1.4), (16.6 + dx, 12, 1.6), (8 + dx, 17.4, 1.4)])
        return path_data(pen.cut(outline(pen.round_form(12, 12, 11)), play))

    thick = path_data(pen.soften(pen.add(pen.stroke([(12, 3), (12, 21)], 4.4), pen.stroke([(3, 12), (21, 12)], 1.2))))
    fussy = draw(body([(12, 3.4, 1.6), (22.5, 12, 1.6), (22.5, 22.5, FIRM), (1.5, 22.5, FIRM), (1.5, 12, 1.6)]), line((17.6, 8), (17.6, 2)), line((12, 22.5), (12, 15), (17, 15), (17, 22.5)),
                 line((5, 14), (9, 14), (9, 18), (5, 18), closed=True), line((12, 9), (12, 11)))
    tight = draw(parts.page(), *(line((7.2, y), (16.8, y)) for y in (11.7, 14.3, 16.9, 19.5)))
    rows16 = '<div class="small">' + ''.join(ic(n) for n in ('search', 'house', 'folder', 'file-text', 'calendar', 'bell', 'users', 'lock')) + '</div>'
    r = [
        ('Our curve, unless the icon breaks with it', 'Corners, ends, containers and bodies bend with it, a sun and a lens too. Only a few icons fall apart, like an arrow that turns all the way. They get a natural curve.', 'Our curve makes the family. Each circle takes a little of it away.', 'review',
         yes_no(pic('<circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="2"/>'), pic(fill(draw(parts.circle())))), ),
        ('A bend needs firm corners', 'A form gets its big bend in one place, or in a matching pair. The other corners stay firm. Only round things, like a head or a clock, bend all the way round.', 'Bend all four and the form rolls away. The firm ones keep it in place.', 'review',
         yes_no(pic(fill(draw(body(box(1.5, 4, 22.5, 22.5, 8)), line((7, 2), (7, 5), ink=True), line((17, 2), (17, 5), ink=True), line((1.5, 9.6), (22.5, 9.6))))), ic('calendar'))),
        ('One line', f'Every line is 2 thick, in every outlined icon. In the filled set, signs like plus and arrow are {SIGN:g}, because nothing in them can fill.', 'Even weight is the first half of balance.', 'code',
         yes_no(pic(fill(thick)), ic('plus'))),
        ('White is drawn too', 'Parts stand 2 apart. No white is ever thinner than 1.5, which is one full pixel at 16.', 'Even white is the other half. Too tight, and an icon turns into a stain.', 'code',
         yes_no(pic(fill(tight)), ic('file-text'))),
        ('Everything looks equally large', 'Round, square, wide and tall forms each have their own size in the box of 24. At least 1 stays free around them.', 'Drawn to the same ruler, a round form looks small. In a list, no icon may stick out.', 'review',
         one(keyline('clock', round_g), keyline('square-plus', square), keyline('folder', wide), keyline('file-text', tall))),
        ('Centred by eye', 'A form sits where it looks centred, not where the ruler says.', 'A triangle in the exact middle seems to slip to the left.', 'review',
         yes_no(pic(fill(triangle(-.3))), pic(fill(triangle(1.1))), 'Ruler', 'Eye')),
        ('One idea, few parts', 'The form everyone knows, in as few parts as it needs. The rest goes.', 'Nothing fancy. Extra detail is the first thing to turn into noise at 16 px.', 'review',
         yes_no(pic(fill(fussy)), ic('house'))),
        ('One base, many icons', 'A folder is always the same folder. A plus or a check stands in the middle, or in the lower right corner, always the same size.', 'What you learned once, you know everywhere.', 'shared',
         one(ic('folder-plus'), ic('file-plus'), ic('user-plus'), ic('calendar-x'), ic('mail-check'))),
        ('Filling in moves nothing', 'Outlined and filled share one outer shape. Outlined is the default, filled means selected or on.', 'It has to feel like the same icon, now on.', 'code',
         one(*(pic(fill(icons()[n][f])) for n in ('folder', 'star', 'bell') for f in (0, 1)))),
        ('What names it survives filling', 'The pupil of an eye, the rings of a calendar, the clapper of a bell: whatever tells you what it is stays visible in the solid.', 'Fill the pupil, and the eye becomes a nut.', 'reader',
         one(*(pic(fill(icons()[n][f])) for n in ('eye', 'calendar', 'bell') for f in (0, 1)))),
        ('Round things need proportion', 'What turns or looks, like a lens or a clock, has equal sides. What stands, like a head, is a little taller. And something always holds it: a handle, shoulders, hands.', 'Alone in a square, our curve looks like a tile. the typeface gives its o and a the same help.', 'review',
         one(ic('search'), ic('clock'), ic('user'), ic('key'))),
        ('It reads at 16', 'Someone who has never seen the icon names it at 16 px, without a label.', 'A beautiful icon that nobody understands has failed.', 'reader', rows16),
        ('The eye has the last word', 'The laws bring an icon close. Then it is corrected until it looks right. If laws pull against each other: first that it is understood, then that it matches its family, then the pixels.', 'Balance is something you see, not something you calculate.', 'you', None),
    ]
    who = {'code': 'Checked by code', 'shared': 'Built in: all of them use the same drawing', 'review': 'Checked by a reviewer', 'reader': 'Checked by a blind reader', 'you': 'Decided at the end, before an icon is approved'}
    return ''.join(f'<article{"" if p else " class=last"}><div><h3>{i}. {n}</h3><p>{t}</p><p class="why">{w}</p><p class="who">{who[k]}</p></div>{p or ""}</article>' for i, (n, t, w, k, p) in enumerate(r, 1))


# ---- the seed

def seed_row(name):
    trio = lucide(name), fill(icons()[name][0]), fill(icons()[name][1])
    large = ''.join(pic(p, '' if i else 'ref') for i, p in enumerate(trio))
    return f'<article><h3>{name}</h3><div class="trio">{large}</div><div class="mini">{"".join(map(pic, trio))}</div></article>'


def cell(name):
    forms = ''.join(f'<path class="{state}" d="{icons()[name][i]}"/>' for i, state in enumerate(('out', 'fil')))
    return f'<li>{pic(forms)}<span>{name}</span></li>'


def menu(dark):
    rows = [('search', 'Search'), ('house', 'Home'), ('mail', 'Inbox'), ('folder', 'Projects'), ('calendar', 'Calendar'), ('file-text', 'Notes'), ('image', 'Pictures'), ('user', 'Account'), ('settings', 'Settings'), ('trash-2', 'Trash')]
    return f'<ul class="menu{" dark" if dark else ""}">' + ''.join(f'<li{" class=on" if i == 3 else ""}>{pic(fill(icons()[n][i == 3]))}{t}</li>' for i, (n, t) in enumerate(rows)) + '</ul>'


def face():
    data = b64encode(DISPLAY.read_bytes()).decode()
    return (f"@font-face{{font-family:'softstone display';font-weight:700;"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")


# ---- pictures for the docs

COLOURS = {'bend': '#9464ee', 'firm': '#4680f1', 'tail': '#da4391', 'dim': '#33415a', 'faint': '#8b99b0', 'line': '#25324a'}
GROUND, PALE, QUIET = '#0f1826', '#eef2f7', '#a9b5c7'


def still(picture, x, y, size, colour=PALE):
    """a picture of the page as a part of a file of its own"""
    for name, value in COLOURS.items():
        picture = picture.replace(f'var(--{name})', value)
    return picture.replace('<svg ', f'<svg x="{x}" y="{y}" width="{size}" height="{size}" color="{colour}" ', 1)


def strip(pictures, file, size=150, gap=50):
    """pictures side by side on the ground of the brand: (picture, words below it, is it a no)"""
    wide, high = gap + len(pictures) * (size + gap), size + 2 * gap + 30
    out = f'<rect width="{wide}" height="{high}" rx="16" fill="{GROUND}"/>'
    for i, (picture, words, no) in enumerate(pictures):
        x = gap + i * (size + gap)
        out += still(picture, x, gap, size, COLOURS['faint'] if no else PALE)
        out += f'<text x="{x + size / 2}" y="{gap + size + 34}" text-anchor="middle" fill="{QUIET}" font-size="16" font-family="system-ui,sans-serif">{words}</text>'
    file.parent.mkdir(exist_ok=True)
    file.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{wide}" height="{high}" viewBox="0 0 {wide} {high}">{out}</svg>\n')


def docs(to):
    pairs = {number: re.findall(r'<svg.*?</svg>', article, re.S)
             for number, article in enumerate(re.findall(r'<article.*?</article>', laws(), re.S), 1)}
    for number, name in ((1, 'curve'), (2, 'firm-corners'), (3, 'line'), (4, 'white'), (6, 'centre'), (7, 'few-parts')):
        no, yes = pairs[number]
        words = ('ruler', 'eye') if number == 6 else ('no', 'yes')
        strip([(no, words[0], number != 6), (yes, words[1], False)], to / f'{name}.svg')
    strip([(p, '', False) for p in pairs[8]], to / 'one-base.svg', 100, 40)
    strip([(p, w, False) for p, w in zip(pairs[10], ('outlined', 'filled') * 3)], to / 'survives.svg', 100, 40)
    strip([(p, w, False) for p, w in zip(pairs[11], ('looks', 'turns', 'stands', 'stands'))], to / 'round.svg', 100, 40)
    voices = re.findall(r'<svg.*?</svg>', voice(), re.S)
    strip([(voices[0], 'cold', True), (voices[1], 'ours', False), (voices[2], 'out of balance', True)], to / 'voice.svg')


def page():
    drafts = [n for n in icons() if load(n).status != 'approved']
    approved = [n for n in ORDER if n not in drafts] + sorted(set(icons()) - set(drafts) - set(ORDER))
    rest = (f'<h3 class="sub">Drafts</h3><p class="lead">{len(drafts)} more are drawn and pass the check. They still have to go through the loop.</p>'
            if drafts else '')
    text = (HERE / 'page.html').read_text()
    for key, value in {
        'FACE': face(), 'VOICE': voice(), 'STEPS': steps(), 'CURVE': the_curve(), 'SAME': same_curve(), 'USES': uses(),
        'SUMS': sums(), 'LAWS': laws(), 'MENUS': menu(False) + menu(True), 'COUNT': str(len(approved)),
        'HERO': ''.join(ic(n) for n in ('house', 'folder', 'bell', 'lock', 'key', 'user')),
        'APPROVED': ''.join(map(seed_row, approved)), 'DRAFTS': rest, 'REST': ''.join(map(cell, drafts)),
    }.items():
        text = text.replace('{{' + key + '}}', value)
    left = re.findall(r'\{\{\w+\}\}', text)
    assert not left, left
    return text


if __name__ == '__main__':
    (HERE / 'index.html').write_text(page())
    docs(ROOT / 'docs/laws')
    print(f'specimen/index.html, {len(icons())} icons, and the pictures of docs/laws')
