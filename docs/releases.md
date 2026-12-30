# Releases

The four packages share one version, one [changelog](../CHANGELOG.md) and one tag, `softstone@X.Y.Z`. Packages of the same version were tested together.

## What the number says

Before 1.0, a new middle number (0.2.0) may break something, and the changelog says what to do. A new last number (0.1.1) never does.

A break is: a component, a prop or a token that is renamed or gone, an import that moves, a new version of React that is required. A changed look is not a break, but it gets its line.

The font files of softstone display also carry a version, of the drawing. It grows when a letter changes, and has [a history of its own](../fonts/softstone-display/CHANGELOG.md).

## Make one

1. `npm run version:set -- 0.2.0` writes the version into the four packages, the dependency of ui on fonts, and the lockfile
2. In the changelog, give the entry its date: `## 0.2.0, 2027-02-01`
3. Commit, push to main, and wait for the checks
4. `git tag softstone@0.2.0 && git push origin softstone@0.2.0`

The tag starts [publish.yml](../.github/workflows/publish.yml):

1. The gate: the tag, the four versions and the changelog agree, and no package is private. If not, it stops here and says why
2. All checks, once more
3. The packages go to npm, ui last, because it needs fonts

If npm fails halfway, run the workflow again. It leaves out what is already there.

There is no npm token. npm trusts this one workflow of this repo, and signs where each package was built. That has to be set once for each package, on npmjs.com under Settings, Trusted publishing: the repo `nustackdev/softstone` and the workflow `publish.yml`.

## Not yet

All packages are marked `private: true` until the license is settled, so the gate stops every release. To open it: put the license into every package, remove `private`, and set up the trust on npm.
