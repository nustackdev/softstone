"""Writes the specimen: uv run python specimen/build.py

page.html is the page, the words with pictures live here, drawing.py draws. The result is specimen/index.html, one file
with everything inside, made from the fonts in fonts/. The pictures of the docs come from the same drawings, so they
are written here too. Build the fonts first."""
import html
import unicodedata
from base64 import b64encode

from drawing import (
    BEND,
    CHARACTERS,
    COUNTEREXAMPLES,
    DIM,
    DISPLAY,
    DOT,
    FONT,
    GROUND,
    HERE,
    INK,
    SLANT,
    STEM,
    TAIL,
    UNIT,
    WORDS,
    gap,
    letters,
    only,
    outline,
    pieces,
    save,
    sides,
    view_box,
    white,
)

from softstone_display import spacing
from softstone_display.measures import BOLD, WEIGHTS, X_HEIGHT

SMALL = 'abcdefghijklmnopqrstuvwxyz'
CAPITALS = SMALL.upper()


# ---------- pictures
def plain(text, font=DISPLAY):
    return letters([(c, [], INK, font) for c in text])


def coloured(text, **options):
    return letters([(c, pieces(c), INK) for c in text], **options)


def lit(text, *colours):
    """dark letters with only these pieces in colour"""
    return letters([(c, only(c, *colours), DIM) for c in text], full_height=True)


def shared_bend(text):
    """letters with the one bend in colour: a quarter of each, lower left, upper right or lower right"""
    width, middle = BOLD.bowl_width, X_HEIGHT / 2
    bend = .62 * width
    quarter = {'left': (0, 0, bend, middle, BEND), 'right': (width - bend, middle, width, X_HEIGHT, BEND)}
    items = []
    for c in text:
        shift = outline(c)[1] - width if c == 'm' else 0
        left, bottom, right, top, colour = quarter['left' if c in 'audqgy' else 'right']
        items.append((c, [(left + shift, bottom, right + shift, top, colour)], INK))
    return letters(items)


def corners():
    """n with a ring round each of its small corners"""
    width, stem, roof = BOLD.bowl_width, BOLD.stem, X_HEIGHT - BOLD.bar
    places = (3, 3), (stem - 3, 3), (3, X_HEIGHT - 3), (stem + 1, roof - 1), (width - 3, 3), (width - stem + 3, 3)
    rings = ''.join(f'<circle cx="{x:.1f}" cy="{-y:.1f}" r="6" fill="none" stroke="{INK}" stroke-width="1.6"/>'
                    for x, y in places)
    return letters([('n', [], DIM)], extra=rings, full_height=True)


def to_scale(*svgs):
    """the pictures at one scale, the widest one filling its place: the page would stretch each to the same width"""
    widest = max(view_box(svg)[2] for svg in svgs)
    return [svg.replace('<svg ', f'<svg style="width:{view_box(svg)[2] / widest:.1%}" ', 1) for svg in svgs]


def figure(picture, caption='', kind=''):
    return f'<figure class="{kind}">{picture}<figcaption>{caption}</figcaption></figure>'


def pair(no, yes, no_text='No', yes_text='Yes'):
    return f'<div class="pair">{figure(no, no_text, "no")}{figure(yes, yes_text, "yes")}</div>'


def single(picture):
    return f'<div class="pair one"><figure>{picture}</figure></div>'


def circle(x, y, radius):
    return f'<circle cx="{x}" cy="{-y}" r="{radius}" fill="{TAIL}"/>'


def lines(width):
    """the baseline and the x-height"""
    return ''.join(f'<path d="M-6 {-y}H{width}" stroke="{TAIL}" stroke-width=".7"/>' for y in (0, X_HEIGHT))


# ---------- the pieces
PIECES = [
    ('Stem', STEM, 'Stands straight on a flat foot. 18.6 wide where small letters are 72 high.',
     'n h m u y a b d p q g i j l r t f k', lit('nd', STEM)),
    ('Bend', BEND, 'A quarter of one curve, x³ + y³ = 1, stretched. It takes 62% of the width and half the height.',
     'a b d p q g n h m u y, and in their own size o c e s', lit('ae', BEND)),
    ('Tail', TAIL, 'A stroke that leaves its stem and ends flat. r t f j reach equally far, l a little less, '
     'g and y back under the whole letter.', 'r t f l j g y', lit('ly', TAIL)),
    ('Slant', SLANT, 'The straight leaning stroke, a little lighter than a stem. It borrows its ends and corners from '
     'the stem.', 'k v w x z', lit('kv', SLANT)),
    ('Dot', DOT, 'Four bends and nothing else. The points of . : ! ? are the same dot, a touch larger.', 'i j',
     letters([(c, [part for part in pieces(c) if part[1] == 76], DIM) for c in 'ij'], full_height=True)),
    ('Small corner', INK, 'Rounds every end and every inside angle. Small enough to stay firm.', 'every letter',
     corners()),
]


def sum_of(*parts):
    """a row of letters with signs between them, as in n → u"""
    return '<div class="sum">' + ''.join(
        f'<span>{part}</span>' if part in '+→' else coloured(part, full_height=True) for part in parts) + '</div>'


SUMS = [
    (sum_of('n', '→', 'u'), 'Turn n around and it is u'),
    (sum_of('n', '→', 'h'), 'Give n a taller stem: h'),
    (sum_of('n', '→', 'm'), 'One more leg: m'),
    (sum_of('u', '→', 'y'), 'u with the long tail: y'),
    (sum_of('a', '→', 'g'), 'a with the same tail: g'),
    (sum_of('d', '→', 'b', 'p', 'q'), 'One bowl, four letters'),
]

# ---------- the laws: name, what, why, picture
LAWS = [
    ('One bend, used again',
     'The lower left of a is the lower left of u. Turned, it is the shoulder of n, h and m. Mirrored, the bowl of p '
     'and b. The same piece, outside and inside.',
     'One form, composed into everything, makes the letters a family.',
     single(shared_bend('aunp'))),
    ('Full shoulders',
     'A bend stays wide, then turns. If it starts early, the shoulder slopes away.',
     'A sloping shoulder looks sharp, even with a rounder curve.',
     pair(plain('n', 'pointed'), plain('n'))),
    ('A bend stands against a firm side',
     'One wide bend on one side, a straight stem with small corners on the other.',
     'The bend makes it warm, the stem makes it reliable. Each needs the other.',
     single(coloured('ad'))),
    ('Flat ends, small corners',
     'Strokes end flat, with softened corners. Never a full round end.',
     'A flat end stands. A round one rolls.',
     pair(plain('un', 'soft'), plain('un'))),
    ('No knots',
     'Where strokes meet, ink piles up. They get lighter just before they meet, and open up inside.',
     'A fat spot is what the eye calls wrong. No spot should be much thicker than a stem.',
     pair(letters([('A', [], INK, 'knotted')], extra=circle(38, 72.5, 15.4)),
          letters([('A', [], INK)], extra=circle(38.4, 72, 12.8)))),
    ('Thin only at the joint',
     'A stroke gets lighter just before it meets another, down to about 80%. Along the rest it keeps its weight.',
     'Thin all the way, a letter looks starved.',
     pair(plain('m', 'starved'), plain('m'))),
    ('Rounds go over the line',
     'o, c, e and s are a little taller than n and sit a little lower.',
     'Drawn equal, they would look small. The eye is not a ruler.',
     single(letters([(c, [], INK) for c in 'nono'], extra=lines(325)))),
    ('The eye has the last word',
     'A letter starts as an exact construction. Then it is corrected until it looks right.',
     'As a perfect half turn, the top of s seems to fly. So its lower half is a little larger.',
     pair(plain('s', 'flying'), plain('s'), 'Exact', 'Corrected')),
    ('No twins',
     'l, I and 1, or O and 0, must never be confused.',
     'Names, ids and versions live next to our headlines.',
     single('<p class="twins">l I 1 &nbsp; O 0</p>')),
]

# ---------- the space between
SIDES = [
    ('Stem', spacing.STEM, 'n h i l on their left. A straight side has no white of its own, so it gets the most.'),
    ('Shoulder', spacing.SHOULDER, 'n h m on their right. Almost a stem, a little open at the top.'),
    ('Bend', spacing.BEND, 'o, and a d on their left. Rounds away above and below, so it gets less.'),
    ('Open side', spacing.OPEN, 'e and s on their right. White flows out of the letter.'),
    ('Arm', spacing.ARM, 'r on its right, t and f on their left. Mostly white on that side already.'),
    ('Slant', spacing.SLANT.bold, 'v w x. The most white of all, above or below.'),
]
GAPS = [('nn', 'shoulder next to stem'), ('no', 'shoulder next to bend'), ('oo', 'bend next to bend')]

# ---------- the letters in groups: name, letters, what it was about, words
GROUPS = [
    ('Arches', 'n h m u y', 'A full shoulder, the bend of a, on straight legs.', 'human hum'),
    ('Bowls', 'a b d p q g', 'a and p set the standard for everything else.', 'happy body'),
    ('Rounds', 'o c e s', 's stands upright, and its lower half carries the upper one.', 'success codes'),
    ('Stems and tails', 'i j l t f r',
     'Every arm and tail ends the same way. The foot of l is a touch shorter, so that ll does not fall apart.',
     'first light, jar'),
    ('Slants', 'k v w x z', 'Straight strokes with the ends of the stems. The top of z is smaller, like that of s.',
     'work wave zero box'),
    ('Capitals, straight', 'H I L T E F',
     'A touch heavier than the small letters, so that both look equal side by side. The upper arms of E step back.',
     'Hill Title Effect'),
    ('Capitals, round', 'O C D G Q S J U B P R', 'S follows s, U has the full bend, and Q stands on a real tail.',
     'Quick Docs Bridge'),
    ('Capitals, slanted', 'A V W X Y Z K M N', 'No knots where strokes meet. The top of Z is smaller, as in z.',
     'Make New Waves, York'),
    ('Figures', '0 1 2 3 4 5 6 7 8 9',
     '0 is narrow with straight sides, so it is never an O. 9 is 6 turned, then corrected by eye.',
     '24 of 100, v0.1.14, $49.99'),
    ('Signs', '. , : ; ! ? & @ # %',
     'Quiet helpers from the same pieces. Every dot has the form of the dot of i, and @ holds a real a.',
     'Why not? “Q&A” → (yes!)'),
    ('Code and text', '< > \\ ^ ` ~ | « » § ¶ © ® ™ °',
     'The angles share weight and centre with + and =. © holds a C, ® an R.', 'a | b, ~/src, <T>, `run`'),
    ('Maths and money', '− ± ÷ ≠ ≈ ≤ ≥ ∞ √ ∑ π µ £ ¥ ¢ ₹ ₿ ½',
     'Small figures are drawn again, not shrunk, so they stay as heavy as the text around them.',
     'x² + y² = r², £49, ¥1,048'),
    ('Arrows and marks', '← ↑ → ↓ ↗ ↵ ✓ ✕ ● ○ ■ □ ▲ ▶ ★ ⌘ ⌥ ⇧',
     'For buttons and interfaces, so no other font has to step in.', 'Docs ↗ ★ 4.9 ✓ Done ⌘K'),
]

# ---------- every character
SET = [
    ('Small letters', SMALL),
    ('Capitals', CAPITALS),
    ('Figures', '0123456789'),
    ('Points and quotes', '.,:;…·•!?¡¿\'"‘’“”‚„‹›«»'),
    ('Brackets and lines', '()[]{}/\\|-–—_'),
    ('Text signs', '&@#%‰*§¶†‡′″°©®™ªº№`^~'),
    ('Maths', '+−×÷=±≠≈<>≤≥¬∞√∑πµμ'),
    ('Money', '$€£¥¢₹₿'),
    ('Small figures', '¹²³¼½¾'),
    ('Arrows', '←→↑↓↔↖↗↘↙↵'),
    ('Marks and keys', '✓✕●○■□▲▼◀▶★⌘⌥⇧'),
]


def character_set():
    """One group of radio buttons: a click or the arrow keys pick the character that is shown large."""
    listed = ''.join(characters for _, characters in SET)
    wrong = set(listed) ^ {chr(c) for c in CHARACTERS} - set(' \u00a0')
    if wrong or len(listed) != len(set(listed)):
        raise ValueError(f'SET and the font differ, or a character stands twice: {"".join(sorted(wrong))}')
    out = ''
    for name, characters in SET:
        out += f'<h3>{name}</h3><div class="cells">'
        for c in characters:
            numbers = ';'.join(' '.join(f'{v * UNIT:.0f}' for v in sides(c, f'softstone-display-{w.name}'))
                               for w in WEIGHTS)
            title = unicodedata.name(c).capitalize()
            if c in SMALL + CAPITALS:
                title = title[:-1] + c
            out += (f'<label><input type="radio" name="character" value="{html.escape(c)}" aria-label="{title}" '
                    f'data-code="U+{ord(c):04X}" data-numbers="{numbers}"'
                    f'{" checked" if c == "a" else ""}><span aria-hidden="true">{html.escape(c)}</span></label>')
        out += '</div>'
    return out


# ---------- the page
def data(path):
    return b64encode(path.read_bytes()).decode()


def face(family, path, kind, weight=''):
    weight = f'font-weight:{weight};' if weight else ''
    return f'@font-face{{font-family:{family};{weight}src:url(data:font/{kind};base64,{data(path)})}}\n'


def family():
    """a word in every weight, and under it letters that show how a form changes from step to step"""
    rows = ''.join(f'<li style="font-weight:{w.number}"><b>softstone</b><span>{w.name} {w.number}</span></li>'
                   for w in WEIGHTS)
    steps = ''.join(f'<span style="font-weight:{w.number}">{html.escape(c)}</span>'
                    for c in 'aegksR8&' for w in WEIGHTS)
    return f'<ul class="family">{rows}</ul><div class="steps" aria-hidden="true">{steps}</div>'


def switch():
    return ''.join(f'<label style="font-weight:{w.number}"><input type="radio" name="weight" value="{w.number}"'
                   f'{" checked" if w is BOLD else ""}><span>{w.name}</span></label>' for w in WEIGHTS)


def article(name, colour, text, uses, picture):
    return (f'<article>{picture}<h3 style="color:{WORDS.get(colour, colour)}">{name}</h3><p>{text}</p>'
            f'<p class="uses">{uses}</p></article>')


def page():
    parts = {
        'FACES': ''.join(face('"softstone display"', HERE.parent / f'fonts/woff2/softstone-display-{w.name}.woff2',
                              'woff2', w.number)
                         for w in WEIGHTS)
        + ''.join(face(name, COUNTEREXAMPLES[name], 'otf') for name in ('pointed', 'soft')),
        'STEM': STEM, 'BEND': BEND, 'TAIL': TAIL, 'SLANT': SLANT,
        'STEM_WORD': WORDS[STEM], 'BEND_WORD': WORDS[BEND], 'TAIL_WORD': WORDS[TAIL], 'SLANT_WORD': WORDS[SLANT],
        'FAMILY': family(), 'SWITCH': switch(),
        'COUNT': str(len(CHARACTERS)),
        'VERSION': FONT['name'].getDebugName(5).removeprefix('Version '),
        'PIECES': ''.join(article(*piece) for piece in PIECES),
        'SUMS': ''.join(figure(*s) for s in SUMS),
        'SHEET': ''.join(coloured(c, full_height=True) for c in SMALL),
        'LAWS': ''.join(f'<article><div><h3>{name}</h3><p>{what}</p><p class="why">{why}</p></div>{picture}</article>'
                        for name, what, why, picture in LAWS),
        'WORD': white('softstone'),
        'GAPS': ''.join(figure(svg, f'<b>{gap(*p):.1f}</b> {text}')
                        for svg, (p, text) in zip(to_scale(*(white(p) for p, _ in GAPS)), GAPS)),
        'SIDES': ''.join(f'<li><b>{name}</b><i style="width:{value / spacing.STEM:.0%}"></i><em>{value}</em>'
                         f'<p>{text}</p></li>' for name, value, text in SIDES),
        'KERNS': ''.join(pair(*to_scale(white(p, kerned=False), white(p)), 'By the rule', 'Corrected')
                         for p in ('ke', 'ra')),
        'INSIDE': f'{BOLD.bowl_width - 2 * BOLD.stem:.0f}',
        'BETWEEN': f'{gap(*"nn"):.0f}',
        'WORDSPACE': f'{gap(*"nn") + spacing.WORD:.0f}',
        'GROUPS': ''.join(f'<article><h3>{name}</h3><p class="letters">{html.escape(shown)}</p>'
                          f'<p class="word">{html.escape(words)}</p><p class="note">{text}</p></article>'
                          for name, shown, text, words in GROUPS),
        'SET': character_set(),
    }
    text = (HERE / 'page.html').read_text()
    for name, value in parts.items():
        text = text.replace('{{' + name + '}}', value)
    return text


def docs():
    folder = HERE.parent / 'docs'
    save([shared_bend('aunhm'), shared_bend('ypbdq')], folder / 'bend.svg')
    save([coloured(row, space=20, full_height=True) for row in ('abcdefghi', 'jklmnopqr', 'stuvwxyz')],
         folder / 'pieces.svg')
    save([white('softstone')], folder / 'white.svg')
    save([white('softstone', font=f'softstone-display-{w.name}', colour=GROUND) for w in WEIGHTS],
         folder / 'family.svg')


if __name__ == '__main__':
    result = HERE / 'index.html'
    result.write_text(page())
    docs()
    print(result, f'{result.stat().st_size / 1000:.0f} KB')
