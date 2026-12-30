// Grid's arithmetic: the track list, how many tracks fit a width, and where a
// cell that spans or takes a place goes.

import { describe, expect, it } from "vitest";
import { gridPlace, gridSpan, gridTemplate, templateTracks, trackCount } from "./grid";

describe("Grid", () => {
	it("caps at N columns by sharing the row after the gaps", () => {
		expect(gridTemplate(3, 240, 4)).toBe(
			"repeat(auto-fill, minmax(min(100%, max(240px, (100% - 2 * var(--spacing) * 4) / 3)), 1fr))",
		);
		expect(gridTemplate(0, 200, 2)).toBe("repeat(auto-fill, minmax(min(100%, 200px), 1fr))");
	});

	it("counts the tracks auto-fill lays out at a width", () => {
		// maxColumns 4, min 140, 12px gaps: four at 800, two at 336, one at 200.
		expect(trackCount(800, 4, 140, 12)).toBe(4);
		expect(trackCount(336, 4, 140, 12)).toBe(2);
		expect(trackCount(200, 4, 140, 12)).toBe(1);
		// maxColumns 0: as many as fit at min width.
		expect(trackCount(1000, 0, 240, 16)).toBe(3);
		expect(trackCount(0, 3, 240, 16)).toBe(1);
	});

	it("clamps a span to the tracks there are, and stacks it flat in one", () => {
		expect(gridSpan(3, 2, 2)).toEqual({
			gridColumn: "span 2 / span 2",
			gridRow: "span 2 / span 2",
		});
		expect(gridSpan(2, 2, 1)).toEqual({ gridColumn: undefined, gridRow: undefined });
		expect(gridSpan(2, 1, Number.POSITIVE_INFINITY).gridColumn).toBe("span 2 / span 2");
	});

	it("counts the tracks a template names", () => {
		expect(templateTracks("2fr 1fr")).toBe(2);
		expect(templateTracks("240px minmax(0, 1fr) auto")).toBe(3);
		expect(templateTracks("repeat(3, minmax(0, 1fr))")).toBe(3);
		expect(templateTracks("200px repeat(2, 1fr 2fr)")).toBe(5);
		expect(templateTracks("repeat(auto-fill, minmax(100px, 1fr))")).toBe(Number.POSITIVE_INFINITY);
	});

	it("places from zero-based row and column", () => {
		expect(gridPlace(0, 0, 1, 1, 2)).toEqual({ gridRow: "1", gridColumn: "1" });
		expect(gridPlace(2, 1, 4, 2, 3)).toEqual({ gridRow: "3 / span 2", gridColumn: "2 / span 2" });
	});
});
