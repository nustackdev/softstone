// Does softstone work for someone who only has the READMEs? Packs the four packages, makes two fresh Vite
// apps outside this repo, one plain and one with Tailwind, follows the README of ui to the letter, and opens
// the result in a browser. Then it adds the other packages. Build first: npm run build.
//
//   npm run test:app                 everything lands in a temp folder that is removed at the end
//   npm run test:app -- --keep       keeps it, with a picture of every page
//
// A code block of ui/README.md that names a file ("```css src/index.css") is written to that file. So the
// README is what runs here, and a step that does not work fails.

import { execFile } from "node:child_process";
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";
import { tmpdir } from "node:os";
import { dirname, extname, join } from "node:path";
import { promisify } from "node:util";
import { firefox } from "playwright";
import { manifest, PACKAGES, ROOT, report } from "./packages.mjs";

// Pinned, so a new template cannot turn CI red on its own day. Raise it now and then.
const CREATE_VITE = "vite@9.4.2";

const keep = process.argv.includes("--keep");
const temp = mkdtempSync(join(tmpdir(), "softstone-app-"));
const problems = [];

const exec = promisify(execFile);
// npm run -s would silence the npm in here too, and with it the reason of a failure.
const env = { ...process.env, npm_config_loglevel: "error" };
async function run(cwd, command, ...args) {
	try {
		return (await exec(command, args, { cwd, env, maxBuffer: 1 << 26 })).stdout;
	} catch (error) {
		throw new Error(`${command} ${args.join(" ")}\n${error.stdout ?? ""}${error.stderr ?? error}`);
	}
}

/** The files a part of the README asks for: name to content. */
function filesOf(readme, from, to) {
	const start = readme.indexOf(`\n### ${from}\n`);
	const end = to ? readme.indexOf(to, start + 1) : readme.length;
	if (start < 0 || end < 0) throw new Error(`ui/README.md has no part "${from}"`);
	const blocks = readme.slice(start, end).matchAll(/^```\w+ (\S+)\n([\s\S]*?)^```$/gm);
	const files = Object.fromEntries([...blocks].map(([, name, content]) => [name, content]));
	if (!Object.keys(files).length) throw new Error(`"${from}" in ui/README.md names no file`);
	return files;
}

const readme = readFileSync(join(ROOT, "ui/README.md"), "utf8");
const component = filesOf(readme, "The first component", "\n## ");
const ways = {
	plain: filesOf(readme, "Without Tailwind", "\n### "),
	tailwind: filesOf(readme, "With Tailwind 4", "\n### "),
};

// What an app adds for the other packages, after their READMEs.
const icons = `import { Button, Card } from "@softstone/ui";
import { Bell, MapIcon, Trash2 } from "@softstone/icons";
import trash from "@softstone/icons/svg/outlined/trash-2.svg";
import "@softstone/fonts/index.css";

export default function App() {
	return (
		<Card>
			<h1 style={{ font: '700 64px/1.1 "softstone display", system-ui' }}>softstone</h1>
			<code style={{ fontFamily: '"JetBrains Mono"' }}>npm install</code>
			<Button>
				<Trash2 /> Remove
			</Button>
			<Bell filled size={20} aria-label="Notifications" />
			<MapIcon />
			<img src={trash} alt="a bin" width={24} height={24} />
		</Card>
	);
}
`;
const tokens = {
	plain: `@import "@softstone/tokens/tokens.css";
.card { background: var(--role-bg-surface-raised); padding: var(--space-16); border-radius: var(--radius-md); }
`,
	tailwind: `@import "tailwindcss";
@import "@softstone/tokens/tokens.css";
@import "@softstone/tokens/tailwind.css";
`,
};
const tokensApp = `import { cssVar, roles } from "@softstone/tokens";

export default function App() {
	return (
		<div id="card" data-raised={roles["dark-1"]["bg-surface-raised"].hex} data-space={cssVar["space.4"]}
			className="card bg-surface-raised rounded-md p-4">
			softstone
		</div>
	);
}
`;

const TYPES = {
	".html": "text/html",
	".js": "text/javascript",
	".css": "text/css",
	".svg": "image/svg+xml",
	".woff2": "font/woff2",
};

/** Serves a folder on a free port. */
async function serve(folder) {
	const server = createServer((request, response) => {
		const path = new URL(request.url, "http://localhost").pathname;
		try {
			const body = readFileSync(join(folder, path === "/" ? "index.html" : path));
			response.writeHead(200, {
				"content-type": TYPES[extname(path === "/" ? ".html" : path)] ?? "",
			});
			response.end(body);
		} catch {
			response.writeHead(404).end();
		}
	});
	await new Promise((done) => server.listen(0, "127.0.0.1", done));
	return { url: `http://127.0.0.1:${server.address().port}/`, close: () => server.close() };
}

/** Everything a page can be asked from inside, in one go. */
const look = () => {
	const style = (selector) => {
		const node = document.querySelector(selector);
		if (!node) return null;
		const { backgroundColor, borderRadius, fontFamily, height, padding } = getComputedStyle(node);
		return { backgroundColor, borderRadius, fontFamily, height, padding };
	};
	return {
		body: style("body"),
		button: style("[data-slot=button]"),
		card: style("[data-slot=card], #card"),
		badge: document.querySelector("[data-slot=badge]")?.textContent,
		disabled: document.querySelector("[data-slot=button]")?.disabled,
		data: { ...document.querySelector("#card")?.dataset },
		loaded: [...document.fonts]
			.filter((f) => f.status === "loaded")
			.map((f) => f.family.replaceAll('"', "")),
		svgs: [...document.querySelectorAll("svg")].map(
			(svg) => svg.querySelector("path").getBBox().width,
		),
		images: [...document.images].map((image) => image.naturalWidth),
	};
};

const rgb = (hex) =>
	`rgb(${[1, 3, 5].map((at) => Number.parseInt(hex.slice(at, at + 2), 16)).join(", ")})`;

async function testApp(way, tarballs, browser) {
	const app = join(temp, way);
	const expect = (ok, what) => {
		if (!ok) problems.push(`${way}: ${what}`);
	};
	const write = (files) => {
		for (const [name, content] of Object.entries(files)) {
			mkdirSync(dirname(join(app, name)), { recursive: true });
			writeFileSync(join(app, name), content);
		}
	};
	const install = (...names) => run(app, "npm", "install", "--no-audit", "--no-fund", ...names);

	/** Builds the app, opens it, and hands over what it shows. */
	async function open(name, act = () => {}) {
		await run(app, "npm", "run", "build");
		const site = await serve(join(app, "dist"));
		const page = await browser.newPage();
		page.on("console", (message) => {
			if (["error", "warning"].includes(message.type()))
				problems.push(`${way}, ${name}: the console says ${message.text()}`);
		});
		page.on("pageerror", (error) => problems.push(`${way}, ${name}: ${error}`));
		page.on("response", (response) => {
			if (!response.ok()) problems.push(`${way}, ${name}: ${response.status()} ${response.url()}`);
		});
		await page.goto(site.url, { waitUntil: "networkidle" });
		await act(page);
		await page.evaluate(() => document.fonts.ready);
		const seen = await page.evaluate(look);
		if (keep) await page.screenshot({ path: join(temp, `${way}-${name}.png`) });
		await page.close();
		site.close();
		const assets = readdirSync(join(app, "dist/assets"));
		return { ...seen, files: assets.filter((file) => file.endsWith(".woff2")) };
	}

	await run(
		temp,
		"npm",
		"create",
		"-y",
		CREATE_VITE,
		way,
		"--",
		"--template",
		"react-ts",
		"--no-interactive",
	);

	// The registry does not have our packages yet: ui finds its fonts through an override. The app itself
	// asks for nothing but ui.
	const file = join(app, "package.json");
	const pkg = JSON.parse(readFileSync(file, "utf8"));
	pkg.overrides = { "@softstone/fonts": `file:${tarballs.fonts}` };
	writeFileSync(file, JSON.stringify(pkg, null, 2));

	await install(tarballs.ui);
	if (way === "tailwind") await install("tailwindcss", "@tailwindcss/vite");
	write({ ...ways[way], ...component });
	const first = await open("ui", (page) => page.fill("[data-slot=input]", "softstone"));
	expect(
		first.body.backgroundColor === "rgb(249, 250, 252)",
		`ground is ${first.body.backgroundColor}`,
	);
	expect(
		first.button?.backgroundColor === "rgb(137, 70, 219)",
		`button is ${first.button?.backgroundColor}`,
	);
	expect(first.button?.height === "32px", `button is ${first.button?.height} high`);
	expect(first.card?.borderRadius === "8px", `card has the radius ${first.card?.borderRadius}`);
	expect(
		first.badge === "softstone" && !first.disabled,
		"typing does not reach the badge and the button",
	);
	expect(first.loaded.includes("Inter"), `Inter is not loaded, only: ${first.loaded}`);
	expect(first.files.length === 7, `ships ${first.files.length} font files, not the 7 of ui`);

	// All packages: the seven fonts of ui must not come a second time with fonts/index.css.
	const saved = JSON.parse(readFileSync(file, "utf8"));
	delete saved.overrides;
	writeFileSync(file, JSON.stringify(saved, null, 2));
	await install(tarballs.fonts, tarballs.icons, tarballs.tokens);
	write({ "src/App.tsx": icons });
	const second = await open("icons-and-fonts");
	expect(
		second.svgs.length === 3 && second.svgs.every((width) => width > 5),
		`icons draw ${second.svgs}`,
	);
	expect(second.images.length === 1 && second.images[0] > 0, "the svg file does not show");
	for (const family of ["Inter", "JetBrains Mono", "softstone display"])
		expect(second.loaded.includes(family), `${family} is not loaded, only: ${second.loaded}`);
	expect(
		second.files.length === 12,
		`ships ${second.files.length} font files, not 12: ${second.files}`,
	);

	// tokens alone, they do not share a page with ui yet (docs/packages.md).
	write({ "src/index.css": tokens[way], "src/App.tsx": tokensApp });
	const third = await open("tokens");
	expect(third.data.space === "--space-4", `cssVar gives ${third.data.space}`);
	expect(
		third.card?.backgroundColor === rgb(third.data.raised),
		`card is ${third.card?.backgroundColor}`,
	);
	expect(third.card?.padding === "16px", `card has the padding ${third.card?.padding}`);

	console.log(`${way}: ui, icons and fonts, tokens built and opened`);
}

let browser;
try {
	const tarballs = {};
	for (const folder of PACKAGES) {
		await run(ROOT, "npm", "pack", "--ignore-scripts", "--pack-destination", temp, "-w", folder);
		const { name, version } = manifest(folder);
		tarballs[folder] = join(temp, `${name.slice(1).replace("/", "-")}-${version}.tgz`);
	}
	browser = await firefox.launch();
	const results = await Promise.allSettled(
		Object.keys(ways).map((way) => testApp(way, tarballs, browser)),
	);
	for (const { reason } of results) if (reason) problems.push(reason.message);
} finally {
	await browser?.close();
	if (keep) console.log(`kept in ${temp}`);
	else rmSync(temp, { recursive: true });
}
report("app", problems, "the README works in a new app, with Tailwind and without");
