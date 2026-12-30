// The provider: components read and move through the app's adapter, and the
// default stays out of the browser's history while they do.

import { act } from "react";
import { createRoot, type Root } from "react-dom/client";
import { afterEach, beforeEach, expect, it, vi } from "vitest";
import {
	Drawer,
	DrawerContent,
	DrawerTitle,
	DrawerTrigger,
} from "../../components/overlays/drawer";
import { AppBar, AppBarBack } from "../../components/touch/app-bar";
import { BottomBar, BottomBarItem } from "../../components/touch/bottom-bar";
import { Screen, ScreenClose, ScreenContent, ScreenTrigger } from "../../components/touch/screen";
import type { NavigationAdapter } from "./adapter";
import { browserNavigation } from "./browser";
import { NavigationProvider } from "./navigation";

(globalThis as unknown as { IS_REACT_ACT_ENVIRONMENT: boolean }).IS_REACT_ACT_ENVIRONMENT = true;

/**
 * A router that keeps its entries in memory, as a test or a native shell would.
 * Written as a class, so it also checks that methods are called on their object.
 */
class MemoryNavigation implements NavigationAdapter {
	entries: { path: string; marks: string[] }[] = [{ path: "/home", marks: [] }];
	private listeners = new Set<() => void>();

	private get top() {
		return this.entries[this.entries.length - 1];
	}
	private set(entries: { path: string; marks: string[] }[]) {
		this.entries = entries;
		for (const listener of this.listeners) listener();
	}
	push(path: string) {
		this.set([...this.entries, { path, marks: [] }]);
	}
	subscribe(listener: () => void) {
		this.listeners.add(listener);
		return () => this.listeners.delete(listener);
	}
	path() {
		return this.top.path;
	}
	canGoBack() {
		return this.entries.length > 1;
	}
	back() {
		this.set(this.entries.slice(0, -1));
	}
	hasMark(key: string) {
		return this.top.marks.includes(key);
	}
	pushMark(key: string) {
		this.set([...this.entries, { path: this.top.path, marks: [...this.top.marks, key] }]);
	}
	dropMark() {
		this.back();
	}
}

let host: HTMLDivElement;
let root: Root;

beforeEach(() => {
	host = document.createElement("div");
	document.body.append(host);
	root = createRoot(host);
});

afterEach(() => {
	act(() => root.unmount());
	host.remove();
	vi.restoreAllMocks();
});

const slot = (name: string) => document.querySelector<HTMLElement>(`[data-slot=${name}]`);

function App({ navigation }: { navigation: NavigationAdapter }) {
	return (
		<NavigationProvider value={navigation}>
			<AppBar title="Home" start={<AppBarBack />} />
			<Screen mark="sidebar">
				<ScreenTrigger>Menu</ScreenTrigger>
				<ScreenContent aria-label="Menu">
					<ScreenClose>Close</ScreenClose>
				</ScreenContent>
			</Screen>
			<Drawer mark="inspector">
				<DrawerTrigger>Inspect</DrawerTrigger>
				<DrawerContent>
					<DrawerTitle>Inspector</DrawerTitle>
				</DrawerContent>
			</Drawer>
			<BottomBar label="Places">
				<BottomBarItem label="Home" icon={<svg />} href="/home" />
				<BottomBarItem label="Search" icon={<svg />} href="/search" />
			</BottomBar>
		</NavigationProvider>
	);
}

it("runs every component on the app's adapter and leaves the browser's history alone", () => {
	const touched = [
		vi.spyOn(window.history, "pushState"),
		vi.spyOn(window.history, "replaceState"),
		vi.spyOn(window.history, "back"),
		vi.spyOn(window.history, "go"),
		vi.spyOn(browserNavigation, "subscribe"),
	];
	const listened = vi.spyOn(window, "addEventListener");
	const navigation = new MemoryNavigation();
	act(() => root.render(<App navigation={navigation} />));
	const current = () => host.querySelector("[aria-current=page]")?.getAttribute("aria-label");

	expect(current()).toBe("Home");
	expect(slot("app-bar-back")).toBeNull();
	act(() => navigation.push("/search"));
	expect(current()).toBe("Search");
	act(() => slot("app-bar-back")?.click());
	expect(navigation.path()).toBe("/home");

	act(() => slot("screen-trigger")?.click());
	expect(navigation.hasMark("sidebar")).toBe(true);
	expect(slot("screen")?.dataset.state).toBe("open");
	act(() => slot("screen-close")?.click());
	expect(slot("screen")?.dataset.state).toBe("closed");

	act(() => slot("drawer-trigger")?.click());
	expect(slot("drawer-content")).not.toBeNull();
	act(() => navigation.back());
	expect(slot("drawer-trigger")?.dataset.state).toBe("closed");

	for (const spy of touched) expect(spy).not.toHaveBeenCalled();
	expect(listened.mock.calls.filter(([type]) => type === "popstate")).toEqual([]);
});

it("follows a new adapter when the provider's value changes", () => {
	const first = new MemoryNavigation();
	const second = new MemoryNavigation();
	act(() => root.render(<App navigation={first} />));
	act(() => root.render(<App navigation={second} />));
	act(() => first.push("/search"));
	expect(host.querySelector("[aria-current=page]")?.getAttribute("aria-label")).toBe("Home");
	act(() => second.push("/search"));
	expect(host.querySelector("[aria-current=page]")?.getAttribute("aria-label")).toBe("Search");
});
