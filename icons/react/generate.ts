// node react/generate.ts: writes react/icons, one component for each icon in svg/ and an index of them all.
// The build, the tests and the typecheck run it first. The result is not kept in the repo.

import { mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { componentName } from "./names.ts";

const SVG = join(import.meta.dirname, "../svg");
const OUT = join(import.meta.dirname, "icons");
const HEADER = "// Written by react/generate.ts from svg/. Do not edit.\n\n";

/** An svg of the set is one path and nothing else. Anything more would be lost in the component. */
const SHAPE =
	/^<svg xmlns="http:\/\/www\.w3\.org\/2000\/svg" width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="([^"]+)"\/><\/svg>\n$/;

function path(state: "outlined" | "filled", icon: string): string {
	const file = join(SVG, state, `${icon}.svg`);
	const found = SHAPE.exec(readFileSync(file, "utf8"));
	if (!found) throw new Error(`${file} is not one path in a box of 24`);
	return found[1] as string;
}

const icons = readdirSync(join(SVG, "outlined"))
	.map((file) => file.replace(/\.svg$/, ""))
	.sort();

// Every icon goes out under two names, and the types of the package have names too. No two may be the same.
const taken = new Map([
	["Icon", "a type"],
	["IconProps", "a type"],
]);
for (const icon of icons)
	for (const name of [componentName(icon), `${componentName(icon)}Icon`]) {
		if (taken.has(name)) throw new Error(`${name} is ${taken.get(name)} and ${icon}`);
		taken.set(name, icon);
	}

rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT);
for (const icon of icons) {
	const name = componentName(icon);
	writeFileSync(
		join(OUT, `${icon}.ts`),
		`${HEADER}import { createIcon, type Icon } from "../create-icon.ts";

export const ${name}: Icon = /* @__PURE__ */ createIcon(
	"${name}",
	"${path("outlined", icon)}",
	"${path("filled", icon)}",
);
`,
	);
}
writeFileSync(
	join(OUT, "index.ts"),
	HEADER +
		icons
			.map((icon) => {
				const name = componentName(icon);
				return `export { ${name}, ${name} as ${name}Icon } from "./${icon}.ts";\n`;
			})
			.join(""),
);
console.log(`${icons.length} components in react/icons`);
