"""Draws the pictures of docs/guide.md into docs/guide: uv run python specimen/guide.py. Needs Chrome.

mistakes.json holds forms that were drawn on the way and dropped. They are kept as paths, to show what a rule prevents."""
import json
import sys
from pathlib import Path

from softstone_icons.icon import Icon, body, hole, line
from softstone_icons.library import ROOT
from softstone_icons.parts import badge, bell, eye, person, slash
from softstone_icons.pen import BIG, FIRM, box, outline, path_data, round_form, turn

sys.path.insert(0, str(ROOT / 'proofs'))
from render import INK, Studio, ours  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = ROOT / 'docs/guide'
VIOLET, PINK, GREY = '#893dde', '#e0357f', '#6a6d74'
STYLE = f'''<style>body{{font:400 15px/1.35 Inter,system-ui,sans-serif;color:{INK}}}.g{{display:grid;gap:26px 18px;padding:26px}}
.c{{display:grid;justify-items:center;align-content:start;gap:10px;text-align:center}}.c small{{font-size:14px;color:{GREY}}}
.r{{gap:16px}}h2{{font-size:20px;font-weight:600;padding:22px 26px 0}}</style>'''


def drawn(icon, filled, size, extra='', frame=True):
    """an icon that is not in the set"""
    border = '<rect width="24" height="24" fill="none" stroke="#d9dadc" stroke-width=".08"/>' if frame else ''
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" style="overflow:visible">{border}'
            f'<path fill="currentColor" d="{path_data(icon.draw(filled))}"/>{extra}</svg>')


def cell(picture, name, text=''):
    return f'<div class=c>{picture}<b style="font-weight:600">{name}</b>' + (f'<small>{text}</small>' if text else '') + '</div>'


def grid(columns, cells):
    return f'<div class=g style="grid-template-columns:repeat({columns},1fr)">{"".join(cells)}</div>'


def states(name, size):
    return f'<div class=r>{ours(name, "outlined", size)}{ours(name, "filled", size)}</div>'


def groups(rows):
    """a title and up to six icons in both states, over and over"""
    return ''.join(f'<h2>{title}</h2>' + grid(6, [cell(states(n, 76), n) for n in some.split()]) for title, some in rows)


def keylines():
    def key(points, name, text):
        edge = f'<rect x="1" y="1" width="22" height="22" fill="none" stroke="{PINK}" stroke-width=".08" stroke-dasharray=".4 .3"/>'
        form = f'<path d="{path_data(outline(points))}" fill="{VIOLET}" fill-opacity=".13" stroke="{VIOLET}" stroke-width=".12"/>'
        return cell(drawn(Icon(), False, 190, edge + form), name, text)
    return grid(5, [
        key(round_form(12, 12, 10.5), 'round', '21 x 21'),
        key(box(1.5, 1.5, 22.5, 22.5, FIRM, FIRM, BIG, FIRM), 'square', '21 x 21'),
        key(box(1.5, 3, 22.5, 21, FIRM, FIRM, BIG, FIRM), 'wide', '21 x 18'),
        key(box(3, 1.3, 21, 22.7, FIRM, FIRM, BIG, FIRM), 'tall', '15 to 18 x 21.4'),
        key(turn(box(-2, 8, 26, 16, 1.5, 3, 3, 1.5), -45), 'diagonal', 'corner to corner')])


def numbers():
    def note(x, y, to_x, to_y, text, anchor='start'):
        aside = .3 if anchor == 'start' else -.3
        return (f'<line x1="{x}" y1="{y}" x2="{to_x}" y2="{to_y}" stroke="{PINK}" stroke-width=".1"/><circle cx="{x}" cy="{y}" r=".22" fill="{PINK}"/>'
                f'<text x="{to_x + aside}" y="{to_y + .3}" font-size=".95" font-weight="500" text-anchor="{anchor}" fill="{INK}">{text}</text>')
    icon = Icon(body(box(5.5, 5.5, 22.5, 22.5, FIRM, FIRM, BIG, FIRM)), line((2.5, 17), (2.5, 2.5, 5.6), (17, 2.5)), line((10, 14), (17.6, 14)))
    notes = (note(21.5, 10, 26, 9, 'line 2') + note(20.6, 20.6, 26, 20, 'big bend 7') + note(22, 6, 26, 5, 'firm corner 4')
             + note(17.6, 14, 26, 14, 'text line 2, flat ends') + note(4.5, 12, -2, 12, 'gap 2', 'end')
             + note(2.5, 17, -2, 18, 'flat end, corner .85', 'end') + note(4, 4, -2, 4, 'same bend, turned', 'end')
             + note(8, 8, -2, 7.6, 'inside corner .7', 'end'))
    return f'<div style="padding:40px 330px">{drawn(icon, False, 540, notes)}</div>'


def filling():
    return grid(4, [cell(states(name, 118), name, text) for name, text in (
        ('mail', 'the line inside turns white and runs out at the edge'),
        ('eye', 'the iris stays a ring: what names the icon survives'),
        ('settings', 'a hole turns into a white disc'),
        ('calendar', 'a ring goes on as a white slot'),
        ('file-text', 'the white stops before the edge, so the fold stays on the page'),
        ('folder', 'one plain body: a white line shows its second part'),
        ('lock', 'a line outside the body stays a line'),
        ('search', 'nothing to fill: a sign, the same drawing at 2.8'))])


def bends():
    return groups((
        ('Sheets and plain containers: one big bend, lower right', 'file-text folder calendar image copy square-plus'),
        ('Things that hold: both lower corners', 'mail trash-2 lock monitor smartphone download'),
        ('Things that stand or hang: both upper corners. Signs: the elbow', 'bell user house chevron-right check corner-down-right'),
        ('No firm corner: round things, pointed things, forms without straight sides', 'clock search eye heart star cloud')))


def modifiers():
    return groups((
        ('Badge: a mark in the lower right corner', 'user-plus bell-minus calendar-x mail-check'),
        ('Mark in the middle, where the body has room', 'folder-plus file-plus square-plus circle-check circle-alert file-code'),
        ('Off', 'bell-off eye-off')))


def families():
    return groups((
        ('Arrows', 'arrow-right arrow-up arrow-up-right corner-down-right refresh-cw download'),
        ('Chevrons, lists, dots', 'chevron-right chevron-down chevrons-up-down list menu ellipsis'),
        ('Files and folders, people', 'file-text file-plus folder folder-open user users'),
        ('Media, charts, devices', 'play skip-forward chart-column chart-line monitor smartphone')))


def mistakes():
    old = json.loads((HERE / 'mistakes.json').read_text())

    def pair(wrong, right, text):
        return (f'<div class=c><div class=r style="gap:30px"><div style="color:{PINK}">{wrong}</div>{right}</div><small>{text}</small></div>')

    def dropped(name):
        return f'<svg width="104" height="104" viewBox="0 0 24 24" fill="currentColor"><path d="{old[name]}"/></svg>'

    def raw(*parts):
        return drawn(Icon(*parts), False, 104, frame=False)
    slants = [(.4, 12, 1.8), (6.6, 4, (4.6, 4)), (17.4, 4, (4, 4.6)), (23.6, 12, 1.8), (17.4, 20, (4.6, 4)), (6.6, 20, (4, 4.6))]
    return f'<h2><span style="color:{PINK}">Not so</span>, but so</h2>' + grid(4, [
        pair(dropped('search'), ours('search', 'filled', 104), 'a loose handle and a small lens read as a Q'),
        pair(dropped('lock'), ours('lock', 'outlined', 104), 'a gap at the shackle reads as open. Shut things are one shape'),
        pair(dropped('heart'), ours('heart', 'filled', 104), 'built from box corners it turns flat and square. Lay the bends into a slant'),
        pair(dropped('user'), ours('user', 'filled', 104), 'a wide head on a slab is a rubber stamp'),
        pair(dropped('mail'), ours('mail', 'outlined', 104), 'half line, half solid. Outlined means all line'),
        pair(dropped('file-text'), ours('file-text', 'outlined', 104), 'a page with a cut corner is a SIM card. Draw the fold'),
        pair(drawn(Icon(eye(pupil=False), hole(round_form(12, 12, 3.8))), True, 104, frame=False), ours('eye', 'filled', 104), 'without its pupil the eye is a nut'),
        pair(raw(body(slants), hole(round_form(12, 12, 3.2))), ours('eye', 'outlined', 104), 'long straight slants make a road sign. Lids are bends'),
        pair(raw(person(), badge('plus', top=14.2)), ours('user-plus', 'outlined', 104), 'the clear corner runs along a line and leaves a sliver. Move its edge'),
        pair(raw(eye(pupil=False), hole(round_form(12, 12, 4.2)), slash()), ours('eye-off', 'outlined', 104), 'crumbs beside the slash. Leave the small part out'),
        pair(raw(bell(), slash()), ours('bell-off', 'outlined', 104), 'a line that runs along the slash gets thin. Clear that end first'),
        pair(raw(body(box(8, 8, 22, 22)), line((2.5, 14), (2.5, 2.5, 2.5), (14, 2.5))), ours('copy', 'outlined', 104), 'lucide with other corners: no big bend, loose gap')])


PICTURES = {'keylines': keylines, 'numbers': numbers, 'filling': filling, 'bends': bends, 'modifiers': modifiers,
            'families': families, 'mistakes': mistakes}

if __name__ == '__main__':
    with Studio() as studio:
        for name, picture in PICTURES.items():
            studio.shoot(STYLE + picture(), OUT / f'{name}.png', 1200, 1.6)
