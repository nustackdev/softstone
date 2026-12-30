# @softstone/tokens

The values of the [softstone](../README.md) design system: color, type, space, shape, elevation and motion. One source, written out for css, Tailwind, TypeScript and design tools.

## Install

```sh
npm install @softstone/tokens
```

## Use it

### In css

```css
@import "@softstone/tokens/tokens.css";

.card {
	background: var(--role-bg-surface-raised);
	color: var(--role-text-primary);
	padding: var(--space-16);
	border-radius: var(--radius-md);
	box-shadow: var(--elevation-raised);
}
```

Dark is the default. `data-mode="light-1"` makes a page, or any part of it, light, and `data-mode="dark-1"` dark again. `data-pointer="coarse"` gives touch screens larger controls and text:

```html
<html data-mode="light-1" data-pointer="coarse">
```

The spacing steps are named by their size in px: `--space-16` is 16 px. In Tailwind the same step is `p-4`, as it is everywhere in Tailwind.

Take colors by their role (`--role-bg-surface-raised`, `--role-text-danger`), not by their address (`--status-red-9`). A role is right in both modes.

### With Tailwind 4

```css
@import "tailwindcss";
@import "@softstone/tokens/tokens.css";
@import "@softstone/tokens/tailwind.css";
```

```html
<div class="bg-surface-raised text-primary text-body rounded-md shadow-raised p-4">
```

`tailwind.strict.css` is the same theme without the defaults of Tailwind: `bg-red-500` or `shadow-md` no longer exist, so nothing outside the system slips in. Import it instead of `tailwind.css`.

### In TypeScript

For what css cannot reach, like a chart on a canvas:

```ts
import { cssVar, ramps, roles } from "@softstone/tokens";

roles["dark-1"]["bg-brand-bold"].hex; // "#8d40e1"
cssVar["space.4"]; // "--space-4"
ramps("light-1"); // the continuous color scales for data
```

### In design tools

`@softstone/tokens/dtcg/softstone.resolver.json` and the files it names hold every token in the [DTCG 2025.10](https://www.designtokens.org/tr/2025.10/) format.

### Fonts

The tokens name three families: Inter, JetBrains Mono and softstone display. They do not load them, [`@softstone/fonts`](../fonts/README.md) does. Without it the system font takes over.

## What is in the package

| Import | Holds |
|---|---|
| `@softstone/tokens` | typed names and values, and the scales for data |
| `@softstone/tokens/tokens.css` | every token as a custom property |
| `@softstone/tokens/tailwind.css` | the Tailwind 4 theme |
| `@softstone/tokens/tailwind.strict.css` | the same theme without the defaults of Tailwind |
| `@softstone/tokens/dtcg/*` | the tokens as DTCG json |
| `@softstone/tokens/generator` | the code that makes all of these, for build tools. The main entry never loads it |

Every value in one table: [generated/values.md](generated/values.md).

---

The rest of this page is for people who change the tokens.

## Layout

```
src/
  color/          the color generator: engine (OKLCH, WCAG, APCA, CVD), laws, the 25 sub-spheres, twelve domains,
                  and the role formula (roles.ts)
  foundations/    type, space, shape, elevation, motion, input: token sources, one file per foundation
  document/       the token document: one DTCG tree from color and foundations, with its scopes
  emit/           translators from the document: css, tailwind, ts, values table (python later)
  generated/      tokens.ts, written by the build (typed names and values for JS consumers)
  ramp.ts         a data ramp from its samples, OKLab between them (what tokens.ts runs, no generator)
  types.ts        the contracts between the parts above
  index.ts        the product entry: generated tokens and types, never the generator
  generator.ts    the build entry (@softstone/tokens/generator): buildColor, checkColor, buildDocument, emitAll
scripts/
  build.ts        node scripts/build.ts: checks color, builds the document and writes every output
  golden.ts       npm run golden: rewrites test/fixtures/color-golden.json from the TS generator (per intended color change)
generated/        tokens/ (DTCG), tokens.css, tailwind.css, tailwind.strict.css, values.md, written by the build, committed
dist/             the TypeScript entries as ES modules with types, written by the build, not committed
test/             golden values, the color checker, emitter contracts, outputs up to date
```

## The document is the contract

One neutral token document, in the [DTCG 2025.10](https://www.designtokens.org/tr/2025.10/) format. Emitters only translate it; no emitter computes a value or knows a rule.

- Token paths: `color.{domain}.{sub-sphere}.{index}` for primitives (`color.status.red.9`), `role.{role}` for roles, `{foundation}.{...}` for the rest (`space.4`, `radius.md`, `duration.fast`, `elevation.raised`)
- Roles come from the formula in `src/color/roles.ts`: closed vocabularies crossed per family, 371 roles, each bound to one address. Domains hold no roles
- Colors: `$value` is `{ colorSpace: "oklch", components: [L, C, h], alpha, hex }`. OKLCH is canonical, at 4, 4 and 2 decimals (the least that converts back to the same hex for every color, plus one on h); `hex` is the sRGB fallback the generator produced. Alpha values (washes, scrims, shadows) keep their alpha; they are never composited
- Roles are aliases (`"{color.status.red.9}"`). A role never holds a value of its own
- Status per token in `$extensions["dev.nustack"].status`: `locked` (decided), `proposed` (needed, but not fixed yet), `draft` (names not yet approved). The sources in `src/` also carry a `source`, the name of the design document behind the value. Those documents are not public, so the build leaves the names out of everything it writes

## Scopes

A value can depend on scopes. Two exist:

| Scope | Values | Default | Attribute |
|---|---|---|---|
| mode | `light-1`, `dark-1` | `dark-1` | `data-mode` |
| pointer | `fine`, `coarse` | `fine` | `data-pointer` |

- Every color depends on mode. Values that are the same in every mode (action fills, brand grounds and marks, media) are still written per mode; the checker proves they match
- Size steps, rows, hit targets and text roles depend on pointer (coarse remaps every size step to the lg values and the body, reading, control, small and caption roles up, see the input foundation). The text steps themselves (`text.*`, `leading.*`, `tracking.*`) are scope-free. Coarse mode is proposed, so are its values
- A scope applies to a subtree: `data-mode="light-1"` on a code block inside a dark page re-resolves everything under it

## Outputs

| File | For |
|---|---|
| `generated/tokens/*.tokens.json` + `generated/tokens/softstone.resolver.json` | the contract: DTCG sets per scope value, and the resolver that combines them |
| `generated/tokens.css` | custom properties. Defaults on `:root`, each scope value on its attribute selector. Colors as the generated hex (or rgb() with alpha), never oklch() |
| `generated/tailwind.css` | a Tailwind v4 theme that maps roles and foundations into Tailwind's namespaces, next to Tailwind's defaults. Each role goes into the namespace of its property only, so the class is the role name: `bg-*` background, `text-*` text and caret, `border-*` border, outline and ring, `ring-*` ring and outline, `fill-*`, `stroke-*`; `syntax-*` and `ansi-*` are utilities that set the text color |
| `generated/tailwind.strict.css` | the same theme with Tailwind's defaults cleared in every namespace softstone owns (`bg-red-500`, `shadow-md`, `rounded-3xl`, `@md` stop compiling). Meant for component libraries, where an off-system value should fail to compile |
| `src/generated/tokens.ts` | typed names and per-scope values for JS consumers (canvas charts, ECharts), plus the data ramps as samples |
| `generated/values.md` | every value in a table, for people and agents reading values without running anything |

CSS names: a token path joined by `-`, without the `color.` head: `--status-red-9`, `--role-bg-surface-canvas`, `--space-4`. Each role's own variable is `--role-{name}`, for arbitrary values and JS themes.

CSS rules the emitter keeps:

- A custom property that aliases a scoped value is declared again in every scope block, so it resolves inside the subtree. A role declared once on `:root` would freeze to the root's mode
- CSS paints the generated hex exactly. Every softstone color is an sRGB value, so an oklch() copy adds nothing, and the browser's conversion of a rounded oklch() back to 8 bits can land on a neighbour hex: near white that moves a ground's hue by several degrees
- Container widths go to `--container-*` as literals: `@container (width < var(--x))` is not valid CSS, and the literal turns on `@stack:` and `@max-stack:`. Our `prose` width is `max-w-reading` / `@reading:`, because Tailwind's static `max-w-prose` (65ch) always wins over the theme. `full` (100%) is not a token: DTCG dimensions hold px or rem only, and `w-full` / `max-w-full` already say it
- Text roles are `text-{role}` with size, line height, tracking and weight. Tailwind's `--text-*` has no font family, so roles in the code face (`text-code`, `text-kbd`) get an `@utility` of the same name that adds it
- A Tailwind `@theme` name never references a custom property of the same name. Where the names match (`--radius-md`), a plain `@theme` block carries the value; only scope-free tokens may match, since Tailwind inlines some theme values (shadows), which is why shadows live at `elevation.*` and map to `--shadow-*`

## The checker is the build test

`npm test` fails when:

- any color primitive differs from `test/fixtures/color-golden.json` (the experiment the generator was ported from), hex for hex, per mode
- any domain rule fails in any mode, or any value sits outside its sub-sphere
- any role points at an address that does not exist, in any mode
- the roles differ from the formula's dump (`test/fixtures/roles-formula.json`): count per family, names, addresses, values
- a token is locked while its design document says `Status: proposed` or `draft`. This one needs the documents: it runs when `SOFTSTONE_DESIGN_DOCS` points at them, and is skipped otherwise
- any generated file is out of date with the source

`npm run build` runs the same color checks (`checkColor`) and writes nothing when one fails.

## Changing a value

- Colors: change the law or the domain in `src/color`. The golden test then fails on purpose; look at what moved, and when it is intended, rewrite the golden from the TS generator (`npm run golden`). The first golden came from the experiment the generator was ported from. `buildColor()` replays the experiment's call order to fill the gamut memo, then seals it; a later call never adds a key, so ramps and `inTube` give the same answer whatever ran before.
- Roles: change the formula in `src/color/roles.ts`. A role is renamed only as a breaking change; a closed gap adds roles. `test/fixtures/roles-formula.json` holds every role as it was designed, so an intended change goes there too
- Foundations: change the source in `src/foundations`
- A value is never typed into an output; run `npm run build`

## License

Being settled. Until then the package is not published.
