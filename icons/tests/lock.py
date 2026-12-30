"""What is locked: the drawing of every approved icon, a file for each in tests/locked.

    uv run python tests/lock.py bell mail    locks these as they are now and prints what changed

Lock only after the icon or the change was approved. A draft, or an icon that does not pass the check, is refused. From
then on a test fails when a point of the icon moves."""
import json
import re
import sys
from pathlib import Path

from softstone_icons.build import paths
from softstone_icons.check import faults
from softstone_icons.library import ICONS, STATES, load

LOCKED = Path(__file__).with_name('locked')
ROUNDING = .015  # two computers may round the last digit differently
NUMBER = re.compile(r'-?\d*\.?\d+')


def lock_file(name):
    return LOCKED / f'{name}.json'


def locked():
    return sorted(file.stem for file in LOCKED.glob('*.json'))


def state(name):
    """what a lock holds"""
    return dict(zip(STATES, paths(name)))


def same(a, b):
    """the same drawing, up to rounding"""
    if NUMBER.sub('', a) != NUMBER.sub('', b):
        return False
    return all(abs(float(p) - float(q)) <= ROUNDING for p, q in zip(NUMBER.findall(a), NUMBER.findall(b)))


def moved(name):
    """the states of a locked icon that are not as they were approved"""
    if not (ICONS / f'{name}.py').exists():
        return ['gone']
    want, have = json.loads(lock_file(name).read_text()), state(name)
    return [s for s in STATES if not same(want[s], have[s])]


def refusal(name):
    """why an icon must not be locked, or None"""
    if not (ICONS / f'{name}.py').exists():
        return f'there is no icon {name}'
    if load(name).status != 'approved':
        return f'{name} is a draft. Its file says STATUS = \'approved\' only after it was approved'
    bad = faults(name)
    if bad:
        return f'{name} does not pass the check: {bad[0]}'


def main(names):
    if not names:
        sys.exit(__doc__)
    reasons = list(filter(None, map(refusal, names)))
    if reasons:
        sys.exit('\n'.join(reasons))
    LOCKED.mkdir(exist_ok=True)
    for name in names:
        print(f'{name}: {", ".join(moved(name)) or "nothing changed" if lock_file(name).exists() else "new"}')
        lock_file(name).write_text(json.dumps(state(name), indent=1) + '\n')


if __name__ == '__main__':
    main(sys.argv[1:])
