// What a chart does to its option without ECharts: merge a partial one the way
// ECharts would, pick the build it needs, and read the theme off the tokens.

import { describe, expect, it } from "vitest";
import { mergeOption, needsFull } from "./option";
import { chartTheme, readChartTokens, resolveVars } from "./theme";

describe("mergeOption", () => {
	it("matches by id, then name, then the first free slot", () => {
		const base = { series: [{ id: "a", v: 1 }, { name: "b", v: 2 }, { v: 3 }] };
		const out = mergeOption(base, { series: [{ name: "b", w: 2 }, { id: "a", w: 1 }, { w: 3 }] });
		expect(out.series).toEqual([
			{ id: "a", v: 1, w: 1 },
			{ name: "b", v: 2, w: 2 },
			{ v: 3, w: 3 },
		]);
		expect(base.series[0]).toEqual({ id: "a", v: 1 });
	});

	it("replaces value arrays and appends past the free slots", () => {
		const out = mergeOption(
			{ color: ["#000"], series: [{ name: "a", data: [1, 2] }] },
			{ color: ["#fff"], series: [{ name: "a", data: [3] }, { name: "z" }] },
		);
		expect(out.color).toEqual(["#fff"]);
		expect(out.series).toEqual([{ name: "a", data: [3] }, { name: "z" }]);
	});

	it("treats one object and a list as the same component", () => {
		expect(mergeOption({ xAxis: [{ type: "time" }] }, { xAxis: { name: "t" } }).xAxis).toEqual([
			{ type: "time", name: "t" },
		]);
	});

	it("knows what needs the full build", () => {
		expect(needsFull({ series: [{ type: "line" }, { type: "sankey" }] })).toBe(false);
		expect(needsFull({ series: [{ type: "map" }] })).toBe(true);
		expect(needsFull({ dataZoom: [{}], series: [] })).toBe(true);
	});
});

describe("theme", () => {
	it("reads the tokens where the chart sits and falls back to Dawn", () => {
		const el = document.createElement("div");
		el.style.setProperty("--chart-1", "#123456");
		document.body.appendChild(el);
		const t = readChartTokens(el);
		expect(t.palette[0]).toBe("#123456");
		expect(t.palette[1]).toBe("#4269d0");
		expect(t.palette).toHaveLength(10);
		const theme = chartTheme(t);
		expect((theme.color as string[])[0]).toBe("#123456");
		expect(resolveVars(el, { color: ["var(--chart-1)", "#fff"], data: [1, 2] })).toEqual({
			color: ["#123456", "#fff"],
			data: [1, 2],
		});
		el.remove();
	});
});
