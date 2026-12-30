// The components are the svgs: every icon has one, with the same paths, and it behaves as the README says.

import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { act, createElement, createRef } from "react";
import { createRoot } from "react-dom/client";
import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import catalogue from "../catalogue.json" with { type: "json" };
import * as all from "../react/index.ts";
import { type Icon, type IconProps, MapIcon, Map as MapPin, Trash2 } from "../react/index.ts";
import { componentName } from "../react/names.ts";

const SVG = join(import.meta.dirname, "../svg");
const components = all as unknown as Record<string, Icon>;
const names = (state: string) =>
	readdirSync(join(SVG, state))
		.map((file) => file.replace(/\.svg$/, ""))
		.sort();
const file = (state: string, name: string) =>
	readFileSync(join(SVG, state, `${name}.svg`), "utf8").trim();

/** An element from the markup of an icon. */
function render(icon: Icon, props: IconProps = {}): SVGSVGElement {
	const box = document.createElement("div");
	box.innerHTML = renderToStaticMarkup(createElement(icon, props));
	return box.firstElementChild as SVGSVGElement;
}

describe("the set", () => {
	const icons = names("outlined");

	it("has the same icons outlined, filled and in the catalogue", () => {
		expect(icons.length).toBeGreaterThan(0);
		expect(names("filled")).toEqual(icons);
		expect(Object.keys(catalogue).sort()).toEqual(icons);
	});

	it("exports a component for every svg, also with Icon at the end, and nothing else", () => {
		const want = icons.flatMap((icon) => [componentName(icon), `${componentName(icon)}Icon`]);
		expect(Object.keys(components).sort()).toEqual(want.sort());
		for (const icon of icons)
			expect(components[`${componentName(icon)}Icon`]).toBe(components[componentName(icon)]);
	});

	it("draws exactly the svg, in both states", () => {
		const apart: string[] = [];
		for (const icon of icons)
			for (const state of ["outlined", "filled"]) {
				const drawn = renderToStaticMarkup(
					createElement(components[componentName(icon)] as Icon, {
						size: 24,
						filled: state === "filled",
					}),
				)
					.replace(' aria-hidden="true"', "")
					.replace("></path>", "/>");
				if (drawn !== file(state, icon)) apart.push(`${state}/${icon}`);
			}
		expect(apart).toEqual([]);
	});
});

describe("names", () => {
	it("are those of lucide", () => {
		expect(["trash-2", "a-arrow-up", "arrow-down-0-1", "grid-2x2", "x"].map(componentName)).toEqual(
			["Trash2", "AArrowUp", "ArrowDown01", "Grid2x2", "X"],
		);
	});

	it("have a second form for the ones that hide a global", () => {
		expect(MapIcon).toBe(MapPin);
		expect(Trash2.displayName).toBe("Trash2");
	});
});

describe("a component", () => {
	it("is outlined, 16 px and in the color of the text by default", () => {
		const svg = render(Trash2);
		expect(svg.getAttribute("width")).toBe("16");
		expect(svg.getAttribute("height")).toBe("16");
		expect(svg.getAttribute("fill")).toBe("currentColor");
		expect(file("outlined", "trash-2")).toContain(svg.innerHTML.replace("></path>", "/>"));
	});

	it("takes a size, and passes on every other svg prop", () => {
		const svg = render(Trash2, { size: "1em", className: "bin", id: "a", style: { color: "red" } });
		expect(svg.getAttribute("width")).toBe("1em");
		expect(svg.getAttribute("height")).toBe("1em");
		expect(svg.getAttribute("class")).toBe("bin");
		expect(svg.id).toBe("a");
		expect(svg.style.color).toBe("red");
		expect(svg.hasAttribute("filled")).toBe(false);
	});

	it("is hidden from screen readers until it has a label", () => {
		const plain = render(Trash2);
		expect(plain.getAttribute("aria-hidden")).toBe("true");
		expect(plain.hasAttribute("role")).toBe(false);
		for (const label of [{ "aria-label": "Delete" }, { "aria-labelledby": "title" }]) {
			const labelled = render(Trash2, label);
			expect(labelled.hasAttribute("aria-hidden")).toBe(false);
			expect(labelled.getAttribute("role")).toBe("img");
		}
	});

	it("gives its svg to a ref", () => {
		(globalThis as { IS_REACT_ACT_ENVIRONMENT?: boolean }).IS_REACT_ACT_ENVIRONMENT = true;
		const ref = createRef<SVGSVGElement>();
		const root = createRoot(document.createElement("div"));
		act(() => root.render(createElement(Trash2, { ref })));
		expect(ref.current?.tagName).toBe("svg");
		act(() => root.unmount());
	});
});
