# KefinTweaks

`mycss_v12.css` is built to sit alongside [KefinTweaks](https://github.com/ranaldsgift/KefinTweaks) skins.

## Skins

KefinTweaks marks every skin stylesheet it loads with `data-kefin-skin`. The CSS checks for that:

| KefinTweaks skin | What you get |
|---|---|
| **Jellyfin Default** (no skin) | The full theme: green pill buttons, header pills, login box, detail page layout, frosted side menu, rounded cards. |
| **Any other skin** (ElegantFin, NetFin, GlassFin, Zombie...) | The skin's own layout and colours, including its colour schemes. Only a colour-neutral button shading is added: a light top edge, a darker bottom edge, a drop shadow, and a lift on hover / press-down on click. Hover and pressed colours stay the skin's. |

How it's done, if you edit the file:

- Blocks between `/* @always-on */` and `/* @end-always-on */` apply with every skin. Keep them colour-neutral.
- Every other selector starts with
  `:where(html:not(:has([data-kefin-skin])), html:not(:has([data-kefin-skin])) *)`
  so it only applies with "Jellyfin Default". `:where()` adds no specificity, so the rules behave exactly as they did before the prefix.
- A new rule added **without** that prefix applies with every skin too, and may fight the skin's layout.

## Jellyfin themes (Settings → Display → Theme)

With "Jellyfin Default" and the **Dark** theme you get the green. Any other Jellyfin theme (Purple Haze, Blue Radiance, Light, WMC, Apple TV) swaps the green, background and text colours for that theme's own palette (`--jf-palette-*`), and keeps the layout. The Light theme looks a little off in places, because the login box and some text use fixed dark colours.

## Watchlist button

The KefinTweaks **Watchlist** button on the item page has no text of its own. With "Jellyfin Default" the CSS labels it "Watchlist" so it's the same size as Play, Watched, Favourite and the rest. Skins label their own buttons, so the label is left off there.

## Self-hosting

If KefinTweaks is served by the [KefinTweaks Local](https://github.com/kylerobi/jellyfin-plugin-kefintweaks-local) plugin, nothing changes: the skin links carry the same `data-kefin-skin` marker.
