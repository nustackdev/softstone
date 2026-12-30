// The default adapter on jsdom's real window.history.

import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { type BrowserNavigation, createBrowserNavigation } from "./browser";
import { MARKS_KEY } from "./history-model";

let navigation: BrowserNavigation;
let moves: string[];
let unsubscribe: () => void;

beforeEach(() => {
	window.history.replaceState(null, "", "/start");
	navigation = createBrowserNavigation();
	moves = [];
	unsubscribe = navigation.subscribe(() => moves.push(window.location.pathname));
});

afterEach(() => unsubscribe());

/** Run `go` and wait for the popstate it causes. */
function traversal(go: () => void): Promise<void> {
	return new Promise((resolve) => {
		window.addEventListener("popstate", () => resolve(), { once: true });
		go();
	});
}

describe("moves", () => {
	it("pushes and replaces, telling each move at once", () => {
		const depth = window.history.length;
		navigation.push("/a?x=1#h");
		expect(window.history.length).toBe(depth + 1);
		expect(navigation.path()).toBe("/a");
		expect(moves).toEqual(["/a"]);
		navigation.replace("/b");
		expect(window.history.length).toBe(depth + 1);
		expect(moves).toEqual(["/a", "/b"]);
	});

	it("skips a move to the entry it is on", () => {
		const depth = window.history.length;
		navigation.push("/start");
		navigation.replace("/start");
		expect(window.history.length).toBe(depth);
		expect(moves).toEqual([]);
	});

	it("resolves a relative url against the page", () => {
		navigation.push("/docs/intro");
		navigation.push("guide?x=1");
		expect(window.location.pathname + window.location.search).toBe("/docs/guide?x=1");
	});

	it("hears the browser's own back and forward, once each", async () => {
		navigation.push("/one");
		await traversal(() => window.history.back());
		await traversal(() => window.history.forward());
		expect(moves).toEqual(["/one", "/start", "/one"]);
	});

	it("stops telling an unsubscribed listener", () => {
		const listener = vi.fn();
		navigation.subscribe(listener)();
		navigation.push("/x");
		expect(listener).not.toHaveBeenCalled();
	});
});

describe("canGoBack", () => {
	it("is true only over entries this page pushed", async () => {
		expect(navigation.canGoBack()).toBe(false);
		navigation.push("/x");
		expect(navigation.canGoBack()).toBe(true);
		navigation.replace("/y");
		expect(navigation.canGoBack()).toBe(true);
		await traversal(() => navigation.back());
		expect(navigation.canGoBack()).toBe(false);
		await traversal(() => window.history.forward());
		expect(navigation.canGoBack()).toBe(true);
	});
});

describe("marks", () => {
	it("pushes a mark over the entry, keeping its state, and leaves it with a back", async () => {
		window.history.replaceState({ keep: 1 }, "", "/m");
		navigation = createBrowserNavigation();
		const depth = window.history.length;
		navigation.pushMark("sidebar");
		expect(window.history.length).toBe(depth + 1);
		expect(navigation.path()).toBe("/m");
		expect(navigation.hasMark("sidebar")).toBe(true);
		expect(window.history.state).toMatchObject({ keep: 1 });
		navigation.pushMark("sidebar");
		expect(window.history.length).toBe(depth + 1);
		await traversal(() => navigation.dropMark("sidebar"));
		expect(navigation.hasMark("sidebar")).toBe(false);
		expect(window.history.state).toEqual({ keep: 1 });
	});

	it("drops a mark it never pushed in place, and settles stale marks", () => {
		window.history.replaceState({ [MARKS_KEY]: { a: true, b: true }, keep: 1 }, "", "/stale");
		navigation = createBrowserNavigation();
		const then = vi.fn();
		navigation.dropMark("a", then);
		expect(then).toHaveBeenCalledOnce();
		expect(window.history.state).toEqual({ [MARKS_KEY]: { b: true }, keep: 1 });
		navigation.settleMarks();
		expect(window.history.state).toEqual({ keep: 1 });
	});

	it("leaves the marked entry before it navigates on", async () => {
		navigation.pushMark("sidebar");
		await new Promise<void>((resolve) => {
			navigation.dropMark("sidebar", () => {
				expect(navigation.hasMark("sidebar")).toBe(false);
				navigation.push("/b");
				resolve();
			});
		});
		expect(navigation.path()).toBe("/b");
		await traversal(() => navigation.back());
		expect(navigation.path()).toBe("/start");
		expect(navigation.hasMark("sidebar")).toBe(false);
	});

	it("runs `then` at once when there is no mark to leave", () => {
		const then = vi.fn();
		navigation.dropMark("sidebar", then);
		expect(then).toHaveBeenCalledOnce();
	});
});
