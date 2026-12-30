// The gate before a release: node scripts/check-release.mjs softstone@0.1.0. It runs before anything is
// published, so a release that cannot be finished never starts.

import { readFileSync } from "node:fs";
import { join } from "node:path";
import { manifest, PACKAGES, ROOT, report } from "./packages.mjs";

const tag = process.argv[2] ?? "";
const version = tag.replace(/^softstone@/, "");
const problems = [];

for (const folder of PACKAGES) {
	const pkg = manifest(folder);
	if (pkg.version !== version)
		problems.push(`the tag is "${tag}", but ${pkg.name} is ${pkg.version}`);
	if (pkg.private)
		problems.push(
			`${pkg.name} is private. The license is being settled, until then nothing is published`,
		);
}
const heading = readFileSync(join(ROOT, "CHANGELOG.md"), "utf8")
	.split("\n")
	.find((line) => line.startsWith(`## ${version}`));
if (!heading || !/\d{4}-\d\d-\d\d/.test(heading))
	problems.push(`CHANGELOG.md has no entry "## ${version}, <date>"`);

report("release", problems, `${tag} can go out`);
