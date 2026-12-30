// @softstone/ui, the main entry: everything that works on desktop and phone,
// grouped by family, the same groups as the folders in src/components.
//
// The other entries:
//   ./touch       parts that only make sense under a finger: the bottom sheet,
//                 Screen, Pager and the phone's bars
//   ./chart       Chart, on ECharts
//   ./code        Code, on CodeMirror
//   ./markdown    Markdown, on ProseMirror
//   ./styles.css  the tokens, the fonts and every class the components use
//   ./theme.css   the same tokens as a Tailwind theme, for your own classes
//   ./reset.css   the reset the components count on, for an app without Tailwind

// actions

export { Button, type ButtonProps, buttonVariants } from "./components/actions/button";
export { CopyButton, type CopyButtonProps } from "./components/actions/copy-button";
export {
	IconButton,
	type IconButtonProps,
	iconButtonVariants,
} from "./components/actions/icon-button";
export { Toggle, type ToggleProps, toggleVariants } from "./components/actions/toggle";

// inputs

export {
	Field,
	FieldContext,
	FieldError,
	FieldHelp,
	type FieldProps,
	type FieldState,
	Label,
	type LabelProps,
	useFieldControl,
} from "./components/inputs/field";
export { InlineEdit, type InlineEditProps } from "./components/inputs/inline-edit";
export { Input, type InputProps, inputVariants } from "./components/inputs/input";
export {
	InputAffix,
	type InputAffixProps,
	PasswordInput,
	type PasswordInputProps,
	SearchInput,
	type SearchInputProps,
} from "./components/inputs/input-affix";
export { InputGroup } from "./components/inputs/input-group";
export {
	NumberInput,
	type NumberInputProps,
	numberInputVariants,
} from "./components/inputs/number-input";
export { TagInput, tagInputVariants } from "./components/inputs/tag-input";
export { TextArea, type TextAreaProps, textAreaVariants } from "./components/inputs/text-area";

// choice

export { Autocomplete, type AutocompleteProps } from "./components/choice/autocomplete";
export { Checkbox, type CheckboxProps, checkboxVariants } from "./components/choice/checkbox";
export { CheckboxGroup, type CheckboxGroupProps } from "./components/choice/checkbox-group";
export {
	Combobox,
	ComboboxContent,
	ComboboxEmpty,
	ComboboxGroup,
	ComboboxInput,
	ComboboxItem,
	ComboboxList,
	ComboboxTrigger,
} from "./components/choice/combobox";
export { MultiSelect, type MultiSelectProps } from "./components/choice/multi-select";
export { type ChoiceOption, toggleOption } from "./components/choice/option";
export {
	RadioGroup,
	RadioGroupItem,
	type RadioGroupItemProps,
	radioGroupItemVariants,
} from "./components/choice/radio-group";
export {
	SegmentedControl,
	SegmentedControlItem,
	type SegmentedControlItemProps,
	type SegmentedControlProps,
	segmentedControlVariants,
	segmentedItemVariants,
} from "./components/choice/segmented-control";
export {
	Select,
	SelectContent,
	SelectGroup,
	SelectItem,
	SelectLabel,
	SelectSeparator,
	SelectTrigger,
	SelectValue,
} from "./components/choice/select";
export { Switch, type SwitchProps, switchVariants } from "./components/choice/switch";

// pickers

export { ColorPicker, type ColorPickerProps } from "./components/pickers/color-picker";
export { DatePicker, type DatePickerProps } from "./components/pickers/date-picker";
export {
	DateRangePicker,
	type DateRangePickerProps,
} from "./components/pickers/date-range-picker";
export {
	DateTimePicker,
	type DateTimePickerProps,
} from "./components/pickers/date-time-picker";
export {
	IconPicker,
	IconPickerContent,
	type IconPickerContentProps,
	IconPickerField,
	type IconPickerFieldProps,
	type IconPickerProps,
} from "./components/pickers/icon-picker";
export type { IconKind } from "./components/pickers/icon-picker-model";
export {
	Slider,
	type SliderMark,
	type SliderProps,
	type SliderRange,
	sliderVariants,
} from "./components/pickers/slider";
export { TimePicker, type TimePickerProps } from "./components/pickers/time-picker";

// capture

export {
	CameraCapture,
	type CameraCaptureHandle,
	type CameraCaptureProps,
	type CameraFacing,
	type CameraMode,
	type CameraResolution,
	type CameraTake,
	type CameraTakeMeta,
} from "./components/capture/camera-capture";
export {
	FileInput,
	type FileInputFile,
	type FileInputProps,
	fileInputFrameVariants,
	fileInputVariants,
} from "./components/capture/file-input";
export { FileRow, type FileRowProps, type FileState } from "./components/capture/file-row";
export { LevelMeter, type LevelMeterProps } from "./components/capture/level-meter";
export {
	MicCapture,
	type MicCaptureHandle,
	type MicCaptureProps,
	type MicTake,
	type MicTakeMeta,
} from "./components/capture/mic-capture";
export { SketchBoard, type SketchBoardProps } from "./components/capture/sketch-board";
export type {
	SketchBox,
	SketchControl,
	SketchDefaults,
	SketchElement,
	SketchLine,
	SketchPath,
	SketchPoint,
	SketchTool,
} from "./components/capture/sketch-board-model";
export type { CaptureError, CaptureStatus, PhotoFormat } from "./lib/capture/support";

// content

export { Heading, type HeadingProps, headingVariants } from "./components/content/heading";
export { Html, type HtmlProps } from "./components/content/html";
export { JsonView, type JsonViewProps } from "./components/content/json-view";
export { Kbd, type KbdProps, kbdVariants } from "./components/content/kbd";
export {
	List,
	ListItem,
	type ListProps,
	type ListVariant,
	listVariants,
} from "./components/content/list";
export { Quote, QuoteContent, QuoteHeader } from "./components/content/quote";
export {
	formatAbsolute,
	formatRelativeTime,
	RelativeTime,
	type RelativeTimeMode,
	type RelativeTimeProps,
} from "./components/content/relative-time";
export { Shortcut, type ShortcutProps } from "./components/content/shortcut";
export { Text, type TextProps, textVariants } from "./components/content/text";

// status

export {
	Alert,
	AlertDescription,
	AlertIcon,
	type AlertIconProps,
	type AlertProps,
	AlertTitle,
	alertVariants,
} from "./components/status/alert";
export { Badge, type BadgeProps, badgeVariants } from "./components/status/badge";
export {
	EmptyState,
	type EmptyStateProps,
	emptyStateVariants,
} from "./components/status/empty-state";
export { ErrorBoundary, type ErrorBoundaryProps } from "./components/status/error-boundary";
export { Gauge, type GaugeProps, gaugeVariants } from "./components/status/gauge";
export { Progress, type ProgressProps, progressVariants } from "./components/status/progress";
export { Skeleton, type SkeletonProps } from "./components/status/skeleton";
export { Spinner, type SpinnerProps, spinnerVariants } from "./components/status/spinner";
export {
	Stat,
	StatDelta,
	type StatDeltaProps,
	StatLabel,
	StatValue,
} from "./components/status/stat";
export { StatusDot, type StatusDotProps, statusDotVariants } from "./components/status/status-dot";
export {
	StatusPill,
	type StatusPillProps,
	statusPillVariants,
} from "./components/status/status-pill";
export {
	type StatusSquareCounts,
	StatusSquares,
	type StatusSquaresProps,
	type StatusSquaresTotal,
	type StatusSquareTone,
} from "./components/status/status-squares";
export {
	dismissToast,
	Toast,
	type ToastAction,
	type ToastEntry,
	Toaster,
	type ToasterProps,
	type ToastOptions,
	type ToastProps,
	type ToastTone,
	toast,
	useToasts,
} from "./components/status/toast";
export { STATUS_TONES, type StatusTone } from "./components/status/tone";

// data

export {
	CalendarHeatmap,
	type CalendarHeatmapProps,
	type CalendarHeatmapTone,
} from "./components/data/calendar-heatmap";
export type {
	CalendarHeatmapValue,
	CalendarHeatmapValues,
	CalendarHeatmapWeekStart,
} from "./components/data/calendar-heatmap-model";
export {
	DataTable,
	type DataTableColumn,
	type DataTableEdit,
	type DataTableHandle,
	type DataTableKind,
	type DataTableProps,
	type DataTableRow,
	type DataTableSort,
} from "./components/data/data-table";
export {
	type ColumnAlign,
	ColumnBox,
	type ColumnBoxProps,
	type ColumnLayout,
	type ColumnWrap,
	columnCellStyle,
	columnHeadStyle,
	Table,
	TableBody,
	TableCaption,
	TableCell,
	type TableCellProps,
	TableFooter,
	TableHead,
	TableHeader,
	type TableHeadProps,
	type TableProps,
	TableRow,
	type TableRowProps,
	tableVariants,
	useHiddenColumns,
} from "./components/data/table";
export {
	Timeline,
	type TimelineAxis,
	type TimelineItem,
	type TimelineLane,
	type TimelineLayout,
	TimelineLegend,
	type TimelineLegendProps,
	type TimelineMark,
	type TimelineProps,
	type TimelineTone,
} from "./components/data/timeline";
export {
	Tree,
	type TreeHandle,
	TreeItem,
	type TreeItemProps,
	type TreeItemState,
	type TreeProps,
} from "./components/data/tree";
export type { TreeMove, TreeRow, TreeSource } from "./components/data/tree-model";
export { Waterfall, type WaterfallProps } from "./components/data/waterfall";
export type { WaterfallSpan, WaterfallTone } from "./components/data/waterfall-model";

// layout

export {
	Accordion,
	AccordionContent,
	AccordionItem,
	AccordionTrigger,
} from "./components/layout/accordion";
export {
	Card,
	CardAction,
	CardContent,
	CardDescription,
	CardFooter,
	CardHeader,
	type CardHeaderProps,
	type CardProps,
	CardTitle,
	cardVariants,
} from "./components/layout/card";
export {
	Collapsible,
	CollapsibleContent,
	CollapsibleTrigger,
} from "./components/layout/collapsible";
export { Container, type ContainerProps, type PageWidth } from "./components/layout/container";
export {
	Grid,
	type GridAlign,
	type GridProps,
	gridPlace,
	gridSpan,
	templateTracks,
	useTrackCount,
} from "./components/layout/grid";
export { Line, type LineProps, lineChip, lineDot } from "./components/layout/line";
export {
	ResizableHandle,
	type ResizableHandleProps,
	type ResizableOrientation,
	type ResizableOverflow,
	ResizablePanel,
	ResizablePanelGroup,
	type ResizablePanelGroupHandle,
	type ResizablePanelGroupProps,
	type ResizablePanelProps,
	type ResizableSize,
} from "./components/layout/resizable";
export {
	ScrollArea,
	type ScrollAreaOrientation,
	type ScrollAreaProps,
} from "./components/layout/scroll-area";
export { Section, type SectionProps, sectionVariants } from "./components/layout/section";
export { Separator, type SeparatorProps } from "./components/layout/separator";
export { rowTriggerProps, TriggerRow, TriggerRowHeader } from "./components/layout/trigger-row";
export {
	type ScrollToKeyOptions,
	WindowedList,
	type WindowedListHandle,
	type WindowedListProps,
} from "./components/layout/windowed-list";

// nav

export {
	Breadcrumb,
	BreadcrumbEllipsis,
	BreadcrumbItem,
	type BreadcrumbItemProps,
	BreadcrumbLink,
	type BreadcrumbLinkProps,
	BreadcrumbList,
	BreadcrumbPage,
	BreadcrumbSeparator,
	type BreadcrumbSeparatorProps,
} from "./components/nav/breadcrumb";
export { NavLink, type NavLinkProps, navLinkVariants } from "./components/nav/nav-link";
export { PageLink, type PageLinkProps, pageLinkVariants } from "./components/nav/page-link";
export {
	Tabs,
	TabsContent,
	TabsList,
	type TabsListProps,
	TabsTrigger,
	type TabsTriggerProps,
	tabsListVariants,
} from "./components/nav/tabs";

// media

export { Audio, type AudioProps } from "./components/media/audio";
export { Avatar, AvatarFallback, AvatarImage, type AvatarProps } from "./components/media/avatar";
export { File, type FileProps } from "./components/media/file";
export {
	hasIcon,
	Icon,
	type IconProps,
	type IconSize,
	type IconSource,
	type IconTone,
	iconFrameVariants,
	iconVariants,
} from "./components/media/icon";
export {
	formatIcon,
	GRICON_PREFIX,
	type IconValue,
	normalizeIcon,
	parseIcon,
} from "./components/media/icon-value";
export { Image, type ImageProps } from "./components/media/image";
export { ImageViewer, type ImageViewerProps } from "./components/media/image-viewer";
export {
	MediaControls,
	type MediaControlsProps,
	MediaDownloadButton,
	MediaFullscreenButton,
	MediaPlayButton,
	MediaRate,
	MediaTime,
	MediaVolume,
	Scrubber,
	type ScrubberProps,
	type ScrubTrackState,
} from "./components/media/media-controls";
export { Video, type VideoProps } from "./components/media/video";

// overlays
//
// Tier 1 of the overlay hierarchy: both devices, one API, each knows its
// phone form (`./touch` holds what they turn into).
//   anchored  Popover, DropdownMenu, ContextMenu, Tooltip (`overflow` mode)
//   modal     Dialog, CommandPalette
//   edge      Drawer
// The parts behind them (surface, menu rows, behavior) stay internal, in
// components/overlays/parts. The recipes out are for a hand-built list (a
// slash menu over an editor) that cannot be a menu or a palette:
// `commandSurfaceClasses` for its panel, `menuItemVariants` (size `command`)
// for its rows and `menuLabelVariants` for its group labels.

export {
	CommandEmpty,
	CommandGroup,
	CommandInput,
	CommandItem,
	CommandList,
	CommandPalette,
	CommandSeparator,
	CommandShortcut,
	commandSurfaceClasses,
	useCommandPaletteHotkey,
} from "./components/overlays/command-palette";
export {
	ContextMenu,
	ContextMenuCheckboxItem,
	ContextMenuContent,
	type ContextMenuContentProps,
	ContextMenuDetail,
	ContextMenuDetails,
	ContextMenuGroup,
	ContextMenuItem,
	ContextMenuLabel,
	type ContextMenuProps,
	ContextMenuRadioGroup,
	ContextMenuRadioItem,
	ContextMenuSeparator,
	ContextMenuShortcut,
	ContextMenuSub,
	ContextMenuSubContent,
	ContextMenuSubTrigger,
	ContextMenuTrigger,
} from "./components/overlays/context-menu";
export {
	Dialog,
	DialogClose,
	DialogContent,
	type DialogContentProps,
	DialogDescription,
	DialogFooter,
	DialogHeader,
	type DialogProps,
	DialogTitle,
	DialogTitleBox,
	DialogTrigger,
} from "./components/overlays/dialog";
export {
	Drawer,
	DrawerClose,
	DrawerContent,
	type DrawerContentProps,
	DrawerDescription,
	DrawerFooter,
	DrawerHeader,
	type DrawerProps,
	type DrawerSide,
	DrawerTitle,
	DrawerTitleBox,
	DrawerTrigger,
} from "./components/overlays/drawer";
export {
	DropdownMenu,
	DropdownMenuCheckboxItem,
	DropdownMenuContent,
	type DropdownMenuContentProps,
	DropdownMenuDetail,
	DropdownMenuDetails,
	DropdownMenuGroup,
	DropdownMenuItem,
	DropdownMenuLabel,
	type DropdownMenuProps,
	DropdownMenuRadioGroup,
	DropdownMenuRadioItem,
	DropdownMenuSeparator,
	DropdownMenuShortcut,
	DropdownMenuSub,
	DropdownMenuSubContent,
	DropdownMenuSubTrigger,
	DropdownMenuTrigger,
} from "./components/overlays/dropdown-menu";
export {
	type MenuItemVariantProps,
	menuItemVariants,
	menuLabelVariants,
} from "./components/overlays/parts/menu";
export {
	Popover,
	PopoverAnchor,
	PopoverArrow,
	PopoverClose,
	PopoverContent,
	type PopoverContentProps,
	type PopoverProps,
	PopoverTrigger,
} from "./components/overlays/popover";
export {
	Tooltip,
	TooltipContent,
	type TooltipProps,
	TooltipProvider,
	TooltipTrigger,
} from "./components/overlays/tooltip";

// windows
//
// Tray: persistent windows, not an overlay. On a desktop a bar and windows
// laid out by mode; on a phone a bar above the BottomBar whose items open a
// tray as a Screen. Only the front tray is live on a phone (`runningTrays`).

export {
	Tray,
	TrayActions,
	type TrayBounds,
	type TrayChange,
	TrayClose,
	TrayContent,
	type TrayDrag,
	type TrayDrop,
	TrayHeader,
	type TrayHeaderProps,
	TrayMenu,
	type TrayMenuProps,
	type TrayProps,
	type TraySnap,
	TrayStack,
	type TrayStackActions,
	type TrayStackProps,
	type UseTrayStackOptions,
	useTrayStack,
} from "./components/windows/tray";
// The tray stack state and the actions an app runs on it.
export {
	closeAllTrays,
	closeTray,
	focusTray,
	isTrayOpen,
	openTray,
	raiseTray,
	runningTrays,
	setTrayMode,
	setTrayOpen,
	setTraysMinimized,
	shownFront,
	shownTrays,
	shownWindows,
	type TrayCorner,
	type TrayMode,
	type TrayOpened,
	type TrayPlace,
	type TrayRect,
	type TraySize,
	type TrayStackState,
	toggleTray,
	toggleTraysMinimized,
	trayStackState,
	trimTrays,
} from "./components/windows/tray-stack-model";

// navigation: how BottomBar, AppBarBack, Drawer and Screen reach your router

export type { NavigationAdapter } from "./lib/navigation/adapter";
export { type BrowserNavigation, browserNavigation } from "./lib/navigation/browser";
export {
	NavigationProvider,
	type NavigationProviderProps,
	useCanGoBack,
	useHasMark,
	useNavigation,
	usePathname,
} from "./lib/navigation/navigation";

// hooks, helpers and class recipes, for a component of your own that should
// behave and look like these

export { type AnchorProps, type AnchorTarget, anchorProps, matchesPath } from "./lib/anchor";
export { copyText } from "./lib/clipboard";
export { formatBytes, formatCount, formatFullCount } from "./lib/count";
export { SKELETON_DELAY_MS, useAfter, useSkeletonDelay } from "./lib/delay";
export { acceptHint, accepts, mimeGlyph, mimeLabel, srcFileName } from "./lib/file";
export {
	type LongPressOptions,
	type LongPressProps,
	type SwipeDismissOptions,
	type SwipeEdge,
	useLongPress,
	useSwipeDismiss,
} from "./lib/gestures";
export { griconSvg } from "./lib/gricon";
export { ICON_NAMES, iconFor, isIconName } from "./lib/icons";
export { type KeyBindings, type KeyScope, type SubmitOn, useKeyScope } from "./lib/keyboard";
export { formatTime, type MediaCommand } from "./lib/media/model";
export {
	type MediaApi,
	type MediaKeyOptions,
	type MediaSnapshot,
	useMedia,
	useMediaKeys,
} from "./lib/media/use-media";
export {
	control as controlClasses,
	controlSize,
	field as fieldClasses,
	type Tone,
	tone as toneClasses,
} from "./lib/recipes";
export { CLICK_SLOP, type DragAxis, splitHandleClasses, trackDrag } from "./lib/resize";
export {
	ROVING_KEY,
	type RovingFocus,
	type RovingOptions,
	useRovingFocus,
} from "./lib/roving";
export {
	type ScrollAnchor,
	type ScrollAnchorOptions,
	useScrollAnchor,
} from "./lib/scroll/anchor";
export {
	type Edge,
	type EdgeLoader,
	type EdgeLoaderOptions,
	edgeDistances,
	useEdgeLoader,
} from "./lib/scroll/edge-loader";
export { ITEM_KEY_ATTR, itemKeyProps } from "./lib/scroll/item";
export { formatShortcut, isMac, keyLabel, keySpoken, type Platform } from "./lib/shortcut";
export { STACK_WIDTH, useStacked } from "./lib/stack";
export { TouchProvider, touchDevice, useTouch } from "./lib/touch";
export { cn, ringClasses } from "./lib/utils";
