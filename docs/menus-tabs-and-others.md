# Custom Tabs, Custom Menu Links and other plugins

## Custom Tabs

[Custom Tabs](https://github.com/kylerobi/jellyfin-plugin-custom-tabs) adds tabs to the header. They're normal Jellyfin header tabs, so the theme's header styling (rounded, blurred green pills, 60px tall on desktop) applies to them. Tick **Match the theme colour** on a tab's image so it's drawn in the tab text colour like the built-in icons.

In the Jellyfin 12 top bar, tabs placed on the right sit with the other icons at the same size and spacing, and the open tab is marked with a soft highlight and a thin line in the theme colour. When there are more icons than fit on a phone, the row scrolls sideways instead of wrapping.

## Custom Menu Links

[Custom Menu Links](https://github.com/kylerobi/jellyfin-plugin-custom-menu-links) adds links to the side (hamburger) menu. They're styled like every other menu entry: the menu is a frosted dark panel with a rounded right edge, the page behind it is dimmed, and the open page is a raised pill with the green gradient. Images set to match the theme colour follow the menu's text colour.

## LogoSwap

The "LogoSwap CSS" block swaps the Jellyfin logo for the LogoSwap plugin's image in the header, the side menu and the dashboard. The `?v=` number in its URLs comes from LogoSwap. Copy a fresh block from LogoSwap's settings if you upload a new logo.

## Skip intro button

The skip button (`#skipIntro`) gets the same raised pill and green gradient. `--skip-hide-duration` in `:root` sets how long it stays on screen.

## Jellyfish progress bar

The `@import` of Jellyfish's floating progress bar is commented out (an `@import` only works at the very top of the file). The floating progress bar is built into the CSS instead.

## Media Bar

[Media Bar](https://github.com/IAmParadox27/jellyfin-plugin-media-bar) shows a rotating banner at the top of the home page. With `mycss_v12.css` the banner starts below the floating top bar instead of behind it:

```css
body:has(#slides-container) {
    --top-bar-space: calc(max(.5rem, env(safe-area-inset-top)) + 3.4rem + .6rem);
}
#slides-container {
    top: var(--top-bar-space) !important;
}
body:has(#slides-container) .homeSectionsContainer {
    padding-top: var(--top-bar-space);
}
```

The banner's own gear menu has more options (Motion effects, Sync page backdrop, Layout, trailers).

## Scrollbar in long menus

Long menus (the user menu behind the avatar, context menus, and the filter, sort and view menus on library pages) scroll inside their panel. The panel now has a light scrollbar thumb on a dark track, so it stands out on the green menu colour. Phones draw their own thin scrollbar that appears only while scrolling and can't be styled (iOS Safari ignores `scrollbar-color` and `::-webkit-scrollbar` for it), so the panel also gets a soft dark shade at the top or bottom edge while there is more to scroll to. The rules are under "Scrollable menus" in `mycss_v12.css` and, like the rest of the theme, only apply when no KefinTweaks skin is chosen. Ticked boxes and switches in these menus use the text colour, so they stay visible in every Jellyfin theme.

## Options menus that don't fit

Jellyfin places the Options menu (the three dots on item pages and cards) once, when it opens. Plugins such as Jellyfin Enhanced and KefinTweaks then add entries, so the end of the menu could run off the bottom of the window. The CSS now moves a menu that doesn't fit against the bottom edge, the right edge or both, and it scrolls when it is taller than the window. In windows up to 900 px high, used with a mouse, the rows are a little lower so that a long menu fits without scrolling. This works with every KefinTweaks skin and needs a browser with `position-try` (Chrome and Edge 125, Safari 26, Firefox 147 or newer); older browsers keep Jellyfin's own position.
