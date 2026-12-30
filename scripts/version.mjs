// The four packages share one version, and a package asks for the others at that version.
//
//   npm run version:check            fails when they differ
//   npm run version:set -- 0.2.0     writes the version everywhere, the lockfile included

import { PACKAGES, readJson, report, writeJson } from "./packages.mjs";

const LOCK = "package-lock.json";
const wanted = process.argv[2];

/** Every place that holds a version: [where, holder, key, prefix]. */
function places(files) {
	const all = [];
	for (const folder of PACKAGES)
		for (const [file, manifest] of [
			[`${folder}/package.json`, files[`${folder}/package.json`]],
			[`${LOCK}, ${folder}`, files[LOCK].packages[folder]],
		]) {
			all.push([file, manifest, "version", ""]);
			for (const kind of ["dependencies", "peerDependencies", "devDependencies"])
				for (const name of Object.keys(manifest[kind] ?? {}))
					if (name.startsWith("@softstone/"))
						all.push([`${file}, ${name}`, manifest[kind], name, "^"]);
		}
	return all;
}

const names = [LOCK, ...PACKAGES.map((folder) => `${folder}/package.json`)];
const files = Object.fromEntries(names.map((name) => [name, readJson(name)]));

if (wanted) {
	if (!/^\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?$/.test(wanted))
		report("version", [`"${wanted}" is not a version like 0.2.0`]);
	for (const [, holder, key, prefix] of places(files)) holder[key] = prefix + wanted;
	for (const name of names) writeJson(name, files[name]);
}

const version = files["ui/package.json"].version;
report(
	"version",
	places(files)
		.filter(([, holder, key, prefix]) => holder[key] !== prefix + version)
		.map(([where, holder, key]) => `${where} is ${holder[key]}, ui is ${version}`),
	`all four packages are ${version}`,
);
