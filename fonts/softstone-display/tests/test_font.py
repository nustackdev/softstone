"""The font as a product: nothing approved has moved, and the three files say the same to every program."""
import json

import pytest
import uharfbuzz as hb

from lock import kerning, lock_file, locked_weights, refusal, state
from softstone_display import VERSION, build
from softstone_display.measures import BOLD, WEIGHTS

LETTERS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
SIGNS = '''.,:;!?'"()[]{}/\\|-_+=<>^~`&@#$%*‘’“”‚„‹›«»–—…•·¡¿§¶†‡′″©®™°ªº№''' \
    '''−±×÷≠≈≤≥∞√∑πµμ¬‰£¥¢€₹₿¹²³½¼¾←↑→↓↔↗↘↙↖↵✓✕●○■□▲▼▶◀★⌘⌥⇧'''


def test_nothing_locked_moves(tmp_path):
    """Holds every weight that has a lock, always Bold."""
    assert BOLD in locked_weights()
    for w in locked_weights():
        want, have = json.loads(lock_file(w.name).read_text()), state(build.write(w, tmp_path)[0])
        assert [c for c, glyph in want['glyphs'].items() if have['glyphs'].get(c) != glyph] == [], w.name
        pairs = want['kerning'].keys() | have['kerning'].keys()
        moved = {p: (want['kerning'].get(p, 0), have['kerning'].get(p, 0)) for p in pairs}
        assert {p: both for p, both in moved.items() if both[0] != both[1]} == {}, w.name


def test_only_an_otf_of_softstone_display_can_be_locked(fresh, weight):
    assert refusal([fresh['otf']]) is None
    assert 'ttf' in refusal([fresh['ttf']]) and refusal([]) and refusal([fresh['otf'], fresh['otf']])
    assert lock_file(weight.name).name == ('locked.json' if weight is BOLD else f'locked-{weight.name}.json')


def test_the_files_are_current(fresh):
    kept = {kind: build.OUT / kind / file.name for kind, file in fresh.items()}
    old = [kind for kind, file in fresh.items()
           if not kept[kind].exists() or kept[kind].read_bytes() != file.read_bytes()]
    assert old == [], 'run python -m softstone_display.build'


def test_fonts_holds_the_weights_and_nothing_else():
    have = {str(file.relative_to(build.OUT)) for file in build.OUT.rglob('*.*')}
    assert have == {f'{kind}/softstone-display-{w.name}.{kind}' for w in WEIGHTS for kind in ('otf', 'ttf', 'woff2')}


def test_every_character_is_there(fonts):
    for kind, font in fonts.items():
        assert {chr(u) for u in font.getBestCmap()} == set(LETTERS + SIGNS + ' \u00a0'), kind


def test_the_formats_are_equal(fonts):
    """The curves are compared in test_outlines."""
    otf, ttf, woff2 = fonts['otf'], fonts['ttf'], fonts['woff2']
    assert otf.getGlyphOrder() == ttf.getGlyphOrder()
    assert otf.getBestCmap() == ttf.getBestCmap()
    assert kerning(otf) == kerning(ttf)
    for name in otf.getGlyphOrder():
        assert otf['hmtx'][name][0] == ttf['hmtx'][name][0], name
        assert ttf['glyf'][name] == woff2['glyf'][name], name
    for table in ('name', 'cmap', 'hmtx', 'hhea', 'OS/2', 'post', 'GPOS', 'gasp', 'prep', 'meta'):
        assert ttf[table].compile(ttf) == woff2[table].compile(woff2), table


@pytest.mark.parametrize('kind', ['otf', 'ttf', 'woff2'])
def test_metrics(fonts, kind):
    font = fonts[kind]
    head, hhea, os2, post = font['head'], font['hhea'], font['OS/2'], font['post']
    assert (hhea.ascent, hhea.descent, hhea.lineGap) == (930, -250, 0)  # approved: another line moves every text
    assert (hhea.ascent, hhea.descent, hhea.lineGap) == (os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap)
    assert (os2.usWinAscent, -os2.usWinDescent) == (hhea.ascent, hhea.descent)
    assert head.yMax <= os2.usWinAscent and -head.yMin <= os2.usWinDescent  # else windows cuts it off
    assert post.underlineThickness == os2.yStrikeoutSize
    assert post.underlinePosition - post.underlineThickness > os2.sTypoDescender


def test_the_line_under_a_text_has_the_place_of_the_underscore(fonts):
    glyph, post = fonts['ttf']['glyf']['underscore'], fonts['ttf']['post']
    assert (glyph.yMax, glyph.yMax - glyph.yMin) == (post.underlinePosition, post.underlineThickness)


def test_glyphs_state_their_real_left_side(fonts):
    """Freetype moves a glyph by the difference, on linux and android."""
    ttf = fonts['ttf']
    assert [n for n in ttf.getGlyphOrder() if ttf['hmtx'][n][1] != getattr(ttf['glyf'][n], 'xMin', 0)] == []


# family, style, family and style again for programs that know more than four styles, weight class, panose weight, bold
STYLES = {
    'Regular': ('softstone display', 'Regular', None, None, 400, 5, False),
    'Medium': ('softstone display Medium', 'Regular', 'softstone display', 'Medium', 500, 6, False),
    'SemiBold': ('softstone display SemiBold', 'Regular', 'softstone display', 'SemiBold', 600, 7, False),
    'Bold': ('softstone display', 'Bold', None, None, 700, 8, True),
    'Black': ('softstone display Black', 'Regular', 'softstone display', 'Black', 900, 10, False),
}


def test_names_and_style(fonts, weight):
    """Regular and Bold are linked: a program that makes the family bold finds Bold. The others stand for themselves."""
    *family, number, panose, bold = STYLES[weight.name]
    for font in fonts.values():
        names, os2 = {record.nameID: str(record) for record in font['name'].names}, font['OS/2']
        assert [names.get(i) for i in (1, 2, 16, 17)] == family
        assert (names[4], names[6]) == (f'softstone display {weight.name}', f'softstone-display-{weight.name}')
        assert names[3] == f'{VERSION};softstone-display-{weight.name}'
        assert names[0] == build.COPYRIGHT and names[13] == build.LICENSE
        assert os2.fsType == 0, 'an open font may be embedded without a limit'
        assert names[5] == f'Version {VERSION}' and round(font['head'].fontRevision, 3) == float(VERSION)
        assert (os2.usWeightClass, os2.panose.bWeight) == (number, panose)
        assert os2.fsSelection == (1 << 5 if bold else 1 << 6) | 1 << 7 and font['head'].macStyle == int(bold)
    cff = fonts['otf']['CFF '].cff
    top = cff.topDictIndex[0]
    assert (cff.fontNames[0], top.FamilyName) == (names[6], 'softstone display')
    assert (top.FullName, top.Weight) == (names[4], weight.name)


def shaped(file, text, script):
    """the advances as harfbuzz sets the text, the shaper in browsers, android and linux"""
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.direction, buffer.script, buffer.language = 'ltr', script, 'en'
    hb.shape(hb.Font(hb.Face(hb.Blob.from_file_path(str(file)))), buffer)
    assert all(info.codepoint for info in buffer.glyph_infos), f'{text} has a glyph that is missing'
    return [position.x_advance for position in buffer.glyph_positions]


@pytest.mark.parametrize('kind', ['otf', 'ttf'])
@pytest.mark.parametrize('script', ['Latn', 'Zyyy'])  # words, and signs that stand alone
def test_shaping(fresh, weight, kind, script):
    kerns = build.pairs(weight)
    for text in 'Yo', 'AV', 'To', 'ke', '->', 'nn', 'n ':
        kern = kerns.get(tuple(map(build.glyph_name, text)), 0)
        assert (kern < 0) == (text not in ('nn', 'n ')), text
        alone = [shaped(fresh[kind], c, script)[0] for c in text]
        assert shaped(fresh[kind], text, script) == [alone[0] + kern, alone[1]], text
