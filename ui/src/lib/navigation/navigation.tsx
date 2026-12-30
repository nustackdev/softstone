// Navigation: what the components need from the app's router, and the provider
// that hands it to them.
//
// Four parts of the library care where the page is. BottomBarItem lights up
// for the page it links to, AppBarBack shows while there is somewhere to go
// back to, and Drawer and Screen can bind their open state to a mark, so the
// system back closes them. None of them talks to the browser's history. They
// talk to a `NavigationAdapter` (./adapter.ts).
//
// A page has one history, and two writers that do not know of each other
// break it: the second one loses the state the first one keeps on an entry.
// So an app with a router passes it here, and then every read and every move
// goes through that router:
//
//   <NavigationProvider value={adapter}>
//     <App />
//   </NavigationProvider>
//
// An app with no router needs no provider: the default is `browserNavigation`
// (./browser.ts), which uses the browser's own history. Under a provider the
// default is never called, so it never listens and never writes.
//
// A mark is a state carried by a history entry instead of a flag: "the
// sidebar is open". `pushMark` adds an entry for the same url with the mark on
// it, so the system back, Android's back and the iOS edge swipe all leave it,
// and forward comes back to it. Most routers carry a state object per entry,
// and that is the place for marks.

import type * as React from "react";
import { createContext, useCallback, useContext, useSyncExternalStore } from "react";
import type { NavigationAdapter } from "./adapter";
import { browserNavigation } from "./browser";

const NavigationContext = createContext<NavigationAdapter>(browserNavigation);

export interface NavigationProviderProps {
	/** Your router. Keep it stable between renders: a new object subscribes again. */
	value: NavigationAdapter;
	children?: React.ReactNode;
}

/** Hands your router to every component under it, in place of the browser's history. */
export function NavigationProvider({ value, children }: NavigationProviderProps) {
	return <NavigationContext.Provider value={value}>{children}</NavigationContext.Provider>;
}

/** The nearest provided adapter, or `browserNavigation` without one. */
export function useNavigation(): NavigationAdapter {
	return useContext(NavigationContext);
}

// One value read off the adapter, rendering again only when it changes. The
// server knows no history, so it gets `server`.
function useNavigationValue<T extends string | boolean>(
	read: (navigation: NavigationAdapter) => T,
	server: T,
): T {
	const navigation = useNavigation();
	const subscribe = useCallback(
		(listener: () => void) => navigation.subscribe(listener),
		[navigation],
	);
	return useSyncExternalStore(
		subscribe,
		() => read(navigation),
		() => server,
	);
}

/** The page's pathname, "/" on the server. */
export function usePathname(): string {
	return useNavigationValue((navigation) => navigation.path(), "/");
}

/** Whether a back stays inside the app. */
export function useCanGoBack(): boolean {
	return useNavigationValue((navigation) => navigation.canGoBack(), false);
}

/** Whether the current history entry carries the mark `key`. */
export function useHasMark(key: string): boolean {
	return useNavigationValue((navigation) => navigation.hasMark(key), false);
}
