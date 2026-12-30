// The default adapter in a real browser, for what jsdom has no way to tell: a
// move made by other code on the page, and one move told once.

import { expect, it } from "vitest";
import { createBrowserNavigation } from "./browser";

function popstate(go: () => void): Promise<void> {
	return new Promise((resolve) => {
		window.addEventListener("popstate", () => resolve(), { once: true });
		go();
	});
}

it("hears a pushState made by other code, and offers the back over it", async () => {
	const navigation = createBrowserNavigation();
	const seen: string[] = [];
	const unsubscribe = navigation.subscribe(() => seen.push(window.location.hash));
	const start = window.location.hash;
	expect(navigation.canGoBack()).toBe(false);
	window.history.pushState(null, "", "#elsewhere");
	expect(seen).toEqual(["#elsewhere"]);
	expect(navigation.canGoBack()).toBe(true);
	navigation.push("#own");
	expect(seen).toEqual(["#elsewhere", "#own"]);
	await popstate(() => navigation.back());
	await popstate(() => navigation.back());
	expect(seen).toEqual(["#elsewhere", "#own", "#elsewhere", start]);
	expect(navigation.canGoBack()).toBe(false);
	unsubscribe();
});
