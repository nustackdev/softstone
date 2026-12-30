// What every icon component is: one svg with one path, outlined or filled.

import {
	createElement,
	type ForwardRefExoticComponent,
	forwardRef,
	type RefAttributes,
	type SVGProps,
} from "react";

export interface IconProps extends Omit<SVGProps<SVGSVGElement>, "children" | "ref"> {
	/** The filled state: selected or on. Outlined is the default. */
	filled?: boolean;
	/** Width and height, in px or as a css length. 16 by default, the size the icons are made for. */
	size?: number | string;
}

export type Icon = ForwardRefExoticComponent<IconProps & RefAttributes<SVGSVGElement>>;

export function createIcon(name: string, outlinedPath: string, filledPath: string): Icon {
	const icon: Icon = forwardRef<SVGSVGElement, IconProps>(
		({ filled = false, size = 16, ...props }, ref) => {
			const labelled = props["aria-label"] || props["aria-labelledby"];
			return createElement(
				"svg",
				{
					xmlns: "http://www.w3.org/2000/svg",
					width: size,
					height: size,
					viewBox: "0 0 24 24",
					fill: "currentColor",
					...(labelled ? { role: "img" } : { "aria-hidden": true }),
					...props,
					ref,
				},
				createElement("path", { d: filled ? filledPath : outlinedPath }),
			);
		},
	);
	icon.displayName = name;
	return icon;
}
