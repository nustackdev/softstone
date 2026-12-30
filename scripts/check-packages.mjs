// Packs the four packages and looks at them the way npm and TypeScript will: publint for the manifests and
// files, arethetypeswrong for the types. Build first: npm run build.

import { execFileSync, spawnSync } from "node:child_process";
import { mkdtempSync, readdirSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { manifest, PACKAGES, ROOT, report } from "./packages.mjs";

const bin = (name) => join(ROOT, "node_modules/.bin", name);
const dir = mkdtempSync(join(tmpdir(), "softstone-pack-"));
const problems = [];

function run(what, command, args) {
	const { status, stdout, stderr } = spawnSync(command, args, { encoding: "utf8" });
	if (status === 0) return;
	console.error(stdout + stderr);
	problems.push(`${what} failed`);
}

/** Every file under a folder. */
const walk = (path) =>
	readdirSync(path, { withFileTypes: true, recursive: true })
		.filter((entry) => entry.isFile())
		.map((entry) => join(entry.parentPath, entry.name));

try {
	for (const folder of PACKAGES) {
		const tarball = join(dir, `${folder}.tgz`);
		const [packed] = Object.values(
			JSON.parse(
				execFileSync(
					"npm",
					["pack", "--ignore-scripts", "--json", "--pack-destination", dir, "-w", folder],
					{ cwd: ROOT, encoding: "utf8", maxBuffer: 1 << 26 },
				),
			),
		);
		execFileSync("mv", [join(dir, packed.filename), tarball]);

		run(`${folder}: publint`, bin("publint"), ["run", tarball, "--strict"]);

		// Css and the like have no types to be wrong. fonts has nothing else.
		const typed = Object.entries(manifest(folder).exports)
			.filter(([, target]) => target.types)
			.map(([entry]) => entry);
		if (typed.length)
			run(`${folder}: arethetypeswrong`, bin("attw"), [
				tarball,
				"--profile",
				"esm-only",
				"--entrypoints",
				...typed,
			]);

		// The sources name private design documents, the package must not.
		const out = join(dir, folder);
		execFileSync("mkdir", [out]);
		execFileSync("tar", ["xzf", tarball, "-C", out]);
		for (const file of walk(out))
			if (
				/\.(m?js|ts|json|css)$/.test(file) &&
				/["'`/]\d\d-[a-z-]+(\/|\.md)/.test(readFileSync(file, "utf8"))
			)
				problems.push(`${file.slice(out.length + 1)} of ${folder} names a design document`);

		console.log(
			`${folder}: ${packed.files.length} files, ${Math.round(packed.size / 1000)} kB packed`,
		);
	}
} finally {
	rmSync(dir, { recursive: true });
}
report("packages", problems, "ready to install");
