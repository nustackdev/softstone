// What may depend on what. ui may use fonts, the others stand alone, and nothing here knows the products
// that are built with softstone.

import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { manifest, PACKAGES, ROOT, report } from "./packages.mjs";

const MAY_USE = { tokens: [], icons: [], fonts: [], ui: ["@softstone/fonts"] };
const OURS = /^@(nustackdev|softstone)\//;
// from "x", import "x", import("x"), require("x"), @import "x", @import url("x")
const IMPORT = /(?:\bfrom|\bimport|\brequire|@import)\s*(?:url)?\(?\s*["']([^"']+)["']/g;

const problems = [];
const judge = (where, folder, name) => {
	const target = name.split("/").slice(0, 2).join("/");
	if (!OURS.test(name) || target === `@softstone/${folder}`) return;
	if (!MAY_USE[folder].includes(target)) problems.push(`${where} uses ${target}`);
};

for (const folder of PACKAGES) {
	const pkg = manifest(folder);
	for (const kind of [
		"dependencies",
		"peerDependencies",
		"optionalDependencies",
		"devDependencies",
	])
		for (const name of Object.keys(pkg[kind] ?? {})) judge(`${folder}/package.json`, folder, name);
}

const files = execFileSync("git", ["ls-files", "-co", "--exclude-standard", "--", ...PACKAGES], {
	cwd: ROOT,
	encoding: "utf8",
	maxBuffer: 1 << 26,
})
	.split("\n")
	.filter((file) => /\.(m?[jt]sx?|css)$/.test(file));
for (const file of files)
	for (const line of readFileSync(join(ROOT, file), "utf8").split("\n")) {
		// An example in a comment is not an import.
		if (/^\s*(\/\/|\/?\*)/.test(line)) continue;
		for (const [, name] of line.matchAll(IMPORT)) judge(file, file.split("/")[0], name);
	}

report("boundaries", problems, `${files.length} files keep to their package`);
