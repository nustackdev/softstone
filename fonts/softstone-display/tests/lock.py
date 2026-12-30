"""What is locked: outline, width and kerning of every approved glyph, in a file for each approved weight.

uv run python tests/lock.py fonts/otf/softstone-display-Bold.otf writes tests/locked.json from the font and prints what
changed. Another weight gets a file of its own, tests/locked-Regular.json, and is held by the tests from then on. Lock
only after the weight or the change was approved. Anything but an otf of softstone display is refused."""
import hashlib
import json
import sys
from pathlib import Path

from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont

from softstone_display.measures import WEIGHTS


def lock_file(weight):
    """where the lock of a weight lies, by its name. A weight without this file is not approved yet"""
    return Path(__file__).with_name('locked.json' if weight == 'Bold' else f'locked-{weight}.json')


def locked_weights():
    return [w for w in WEIGHTS if lock_file(w.name).exists()]


def pair_value(tables, left, right):
    """the kerning of two glyphs: as in a real program, the first table that knows the pair decides"""
    for table in tables:
        if left not in table.Coverage.glyphs:
            continue
        if table.Format == 1:  # single pairs
            records = table.PairSet[table.Coverage.glyphs.index(left)].PairValueRecord
            value = next((r.Value1 for r in records if r.SecondGlyph == right), None)
            if value is None:
                continue
        else:  # classes; a glyph that is in none belongs to class 0
            row = table.Class1Record[table.ClassDef1.classDefs.get(left, 0)]
            value = row.Class2Record[table.ClassDef2.classDefs.get(right, 0)].Value1
        return getattr(value, 'XAdvance', 0)
    return 0


def kerning(font):
    """{two characters: font units} for every pair that is kerned"""
    names = {name: chr(u) for u, name in sorted(font.getBestCmap().items(), reverse=True)}
    out = {}
    for lookup in font['GPOS'].table.LookupList.Lookup:
        tables = [getattr(t, 'ExtSubTable', t) for t in lookup.SubTable]
        for left in {name for t in tables for name in t.Coverage.glyphs}:
            for right in names:
                value = pair_value(tables, left, right)
                if value:
                    pair = names[left] + names[right]
                    out[pair] = out.get(pair, 0) + value
    return dict(sorted(out.items()))


def state(path):
    """what locked.json holds, read from a font"""
    font = TTFont(path)
    drawings = font.getGlyphSet()
    glyphs = {}
    for u, name in sorted(font.getBestCmap().items()):
        pen = RecordingPen()
        drawings[name].draw(pen)
        glyphs[chr(u)] = [font['hmtx'][name][0], hashlib.sha256(repr(pen.value).encode()).hexdigest()[:16]]
    return {'glyphs': glyphs, 'kerning': kerning(font)}


def changes(old, new):
    """what differs between two states, a line for each glyph and pair"""
    out = []
    for kind, what in (('glyphs', 'glyph'), ('kerning', 'kerning')):
        for key in sorted(old[kind].keys() | new[kind].keys()):
            before, after = old[kind].get(key), new[kind].get(key)
            if before != after:
                out.append(f'{what} {key}: {"new" if before is None else "gone" if after is None else "changed"}')
    return out


def weight_of(font):
    """the name of the weight, as in softstone-display-Bold; None if this is another font"""
    return next((w.name for w in WEIGHTS if font['name'].getDebugName(6) == f'softstone-display-{w.name}'), None)


def refusal(arguments):
    """why these arguments must not be locked, or None"""
    if len(arguments) != 1 or not Path(arguments[0]).is_file():
        return 'name one font: uv run python tests/lock.py fonts/otf/softstone-display-Bold.otf'
    font = TTFont(arguments[0])
    if not weight_of(font) or 'CFF ' not in font:
        kind = 'otf' if 'CFF ' in font else 'ttf or woff2'
        return f'only an otf of softstone display is locked, this is {font["name"].getDebugName(6)}, {kind}'


def main(arguments):
    reason = refusal(arguments)
    if reason:
        sys.exit(reason)
    file, new = lock_file(weight_of(TTFont(arguments[0]))), state(arguments[0])
    if file.exists():
        print('\n'.join(changes(json.loads(file.read_text()), new)) or 'nothing changed')
    else:
        print(f'{file.name} is new: {len(new["glyphs"])} glyphs, {len(new["kerning"])} pairs')
    file.write_text(json.dumps(new, ensure_ascii=False, indent=0))


if __name__ == '__main__':
    main(sys.argv[1:])
