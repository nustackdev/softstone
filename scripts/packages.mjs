// The four packages, in the order they are published: a package comes after those it depends on.

import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

export const ROOT = join(import.meta.dirname, "..");
export const PACKAGES = ["tokens", "icons", "fonts", "ui"];

export const readJson = (file) => JSON.parse(readFileSync(join(ROOT, file), "utf8"));
export const writeJson = (file, value) =>
	writeFileSync(join(ROOT, file), `${JSON.stringify(value, null, "\t")}\n`);
export const manifest = (folder) => readJson(`${folder}/package.json`);

/** Prints what is wrong and ends the script with an error, or says that all is well. */
export function report(name, problems, fine) {
	for (const problem of problems) console.error(`${name}: ${problem}`);
	if (problems.length) process.exit(1);
	console.log(`${name}: ${fine}`);
}
