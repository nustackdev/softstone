// The decisions behind the browser's navigation: the back trail and marks.

import { describe, expect, it } from "vitest";
import {
	hasMark,
	MARKS_KEY,
	startTrail,
	stepTrail,
	type Trail,
	trailHasBack,
	withMark,
	withoutMark,
	withoutMarks,
} from "./history-model";

const at = (url: string, state: unknown = null) => ({ url, state });
const push = (t: Trail, url: string, state?: unknown) => stepTrail(t, "push", at(url, state));
const pop = (t: Trail, url: string, state?: unknown) => stepTrail(t, "pop", at(url, state));

describe("the back trail", () => {
	it("has no back on a fresh load, one after a push", () => {
		const t = startTrail(at("/a"));
		expect(trailHasBack(t)).toBe(false);
		expect(trailHasBack(push(t, "/b"))).toBe(true);
	});

	it("steps back and forward along what it saw", () => {
		let t = push(push(startTrail(at("/a")), "/b"), "/c");
		t = pop(t, "/b");
		expect(t.at).toBe(1);
		t = pop(t, "/a");
		expect(trailHasBack(t)).toBe(false);
		t = pop(t, "/b");
		expect(t.at).toBe(1);
	});

	it("tells entries apart by their state, marks among them", () => {
		let t = push(startTrail(at("/a")), "/a", withMark(null, "sidebar"));
		expect(trailHasBack(t)).toBe(true);
		t = pop(t, "/a");
		expect(trailHasBack(t)).toBe(false);
	});

	it("keeps where it stands on a replace, drops what was ahead on a push", () => {
		let t = push(push(startTrail(at("/a")), "/b"), "/c");
		t = pop(t, "/b");
		t = push(t, "/d");
		expect(t.entries.map((e) => e.url)).toEqual(["/a", "/b", "/d"]);
		t = stepTrail(t, "replace", at("/e"));
		expect(t.entries.map((e) => e.url)).toEqual(["/a", "/b", "/e"]);
		expect(t.at).toBe(2);
	});

	it("starts over on a pop it cannot place", () => {
		const t = pop(push(startTrail(at("/a")), "/b"), "/z");
		expect(trailHasBack(t)).toBe(false);
		expect(t.entries.map((e) => e.url)).toEqual(["/z"]);
	});
});

describe("marks", () => {
	it("sets a mark beside the rest of the state", () => {
		const one = withMark({ layout: [1, 2] }, "sidebar");
		expect(one).toEqual({ layout: [1, 2], [MARKS_KEY]: { sidebar: true } });
		expect(hasMark(one, "sidebar")).toBe(true);
		expect(hasMark(one, "editing")).toBe(false);
		const both = withMark(one, "editing");
		expect(hasMark(both, "sidebar")).toBe(true);
		expect(hasMark(both, "editing")).toBe(true);
	});

	it("drops one mark, and the whole state when nothing is left", () => {
		const both = withMark(withMark(null, "a"), "b");
		const one = withoutMark(both, "a");
		expect(one).toEqual({ [MARKS_KEY]: { b: true } });
		expect(withoutMark(one, "b")).toBeNull();
		expect(withoutMark({ x: 1, [MARKS_KEY]: { a: true } }, "a")).toEqual({ x: 1 });
		const plain = { x: 1 };
		expect(withoutMark(plain, "a")).toBe(plain);
	});

	it("reads nothing from a state with no room for marks", () => {
		expect(hasMark(null, "a")).toBe(false);
		expect(hasMark([1], "a")).toBe(false);
		expect(hasMark({ [MARKS_KEY]: "junk" }, "a")).toBe(false);
		expect(hasMark(withMark(null, "a"), "toString")).toBe(false);
		expect(withMark("text", "a")).toEqual({ [MARKS_KEY]: { a: true } });
	});

	it("drops every mark and keeps the rest", () => {
		expect(withoutMarks({ x: 1, [MARKS_KEY]: { a: true, b: true } })).toEqual({ x: 1 });
		expect(withoutMarks({ [MARKS_KEY]: { a: true } })).toBeNull();
		const plain = { x: 1 };
		expect(withoutMarks(plain)).toBe(plain);
		expect(withoutMarks(undefined)).toBeNull();
	});
});
