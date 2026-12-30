# The loop

Every icon goes through it before it is approved. Nobody draws from thin air, and nobody reviews their own work.

```
lucide  ->  drawer  ->  check  ->  eye reviewer  ->  blind reader  ->  approval  ->  lock
              ^           |             |                 |               |
              +-----------+-------------+-----------------+---------------+
                              what is wrong goes back
```

| Step | Who | What | With |
|---|---|---|---|
| 1. Reference | | the lucide icon lies next to the drawing from start to end: what it shows, its layout, its proportions | `reference/` |
| 2. Drawing | the drawer | both states from one drawing, looked at large and at 16 px, at least twice. [guide.md](guide.md) | `render.py show` |
| 3. Check | code | everything that can be measured. Nothing goes on until it passes | `softstone_icons.check` |
| 4. Eye review | a reviewer who never draws | balance, weight, curve, family, recognition. Says what is wrong, where, and how bad: heavy, medium or light. Never how to fix it | `render.py triple`, `render.py all` |
| 5. Blind reading | a reader who never saw the icons | names numbered icons at 16 px. Only the first answer counts | `render.py blind` |
| 6. Approval | the owner | sees lucide, outlined and filled in a row, a whole family at once | `render.py triple` |
| 7. Lock | the lead | `STATUS = 'approved'`, then the lock. From now on a test holds every point | `tests/lock.py` |

## Rules

- **The reviewer sees pictures only,** not the code and not the reasons of the drawer
- **The reader sees one folder only,** the one with the sheets. The key lies in another one. A reader is fresh: who has seen the names once, cannot be used again for these icons
- **Three rounds at most** between drawer and reviewers. Then the icon goes on with its open points written down
- **Three variations, once.** If an icon is weak and the fix is not clear, or it comes back weak a second time, the drawer makes three: `variants/key-1.py` to `variants/key-3.py`, files like those of the icons but without the words. Each is another idea for the form, not the same drawing nudged. All pass the check. The reviewer sees them as 1, 2 and 3 (`render.py pick key`) and picks the best one, not a perfect one. It moves into the file of the icon, the others are deleted. The folder `variants/` is not kept in the repo
- **A mistake that comes back twice** is a missing rule: it goes into [guide.md](guide.md)

## Many at the same time

The icons are drawn in [batches](batches.md). A drawer takes whole categories of a batch and touches only the files of these icons: `sources/softstone_icons/icons/<name>.py`, `svg/outlined/<name>.svg` and `svg/filled/<name>.svg`. No list has to be changed by hand. Sheets can go to a folder of your own with `--to`.

`pen.py`, `icon.py`, `parts.py`, the check and the docs belong to the lead. What a drawer needs there is asked for, and tried in the own file first.
