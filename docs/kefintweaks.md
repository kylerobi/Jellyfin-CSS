# KefinTweaks

`mycss_v12.css` works alongside [KefinTweaks](https://github.com/ranaldsgift/KefinTweaks) skins.

## Skins

KefinTweaks marks every skin stylesheet it loads with `data-kefin-skin`. A small helper script ([`kefin-skin-flag.js`](../kefin-skin-flag.js), see below) copies that into an attribute on `<html>`, and the CSS checks for it:

| KefinTweaks skin | Result |
|---|---|
| **Jellyfin Default** (no skin) | The full theme: green pill buttons, header pills, login box, detail page layout, frosted side menu, rounded cards. |
| **Any other skin** (ElegantFin, NetFin, GlassFin, Zombie...) | The skin's own layout and colours, including its colour schemes. Only a colour-neutral button shading is added: a light top edge, a darker bottom edge, a drop shadow, and a lift on hover / press-down on click. Hover and pressed colours stay the skin's. |

How it works, for anyone editing the file:

- Blocks between `/* @always-on */` and `/* @end-always-on */` apply with every skin. Keep them colour-neutral.
- Every other selector starts with
  `:where(html:not([data-kt-skinned]), html:not([data-kt-skinned]) *)`
  so it only applies with "Jellyfin Default". `:where()` adds no specificity, so the rules behave exactly as they did before the prefix.
- A new rule added **without** that prefix applies with every skin too, and may fight the skin's layout.

## Helper script (faster home screen)

`mycss_v12.css` relies on a small script, [`kefin-skin-flag.js`](../kefin-skin-flag.js), that sets attributes on `<html>`:

| Attribute | Meaning |
|---|---|
| `data-kt-skinned` | a KefinTweaks skin is active |
| `data-kt-skins` | the names of the loaded skins, e.g. `\|NetFin\|` |
| `data-kt-je-tab` | the open Jellyfin Enhanced tab (`calendar`, `requests` or `recommendations`) |
| `data-kt-admin` | the signed-in user is an administrator (used to show the server version in the side menu only to administrators) |

Checking for a skin with `html:has(...)` in CSS makes the browser re-check the whole page each time the page changes. KefinTweaks and other add-ons change it constantly while the home screen loads, so the page could freeze for many seconds. Reading a plain attribute instead is cheap, and the home screen loads much faster.

Install it with the [JavaScript Injector](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector) plugin:

1. Dashboard → Plugins → JavaScript Injector → add a new script and paste the contents of `kefin-skin-flag.js`.
2. Turn the script **on**.
3. Leave **Requires authentication** off, so the attribute is set on the sign-in page too.
4. Leave **Module** off.

Without the script the theme still loads, but it also applies on top of KefinTweaks skins.

## Jellyfin themes (Settings → Display → Theme)

With "Jellyfin Default" and the **Dark** theme, the theme is green. Any other Jellyfin theme (Purple Haze, Blue Radiance, Light, WMC, Apple TV) swaps the green, background and text colours for that theme's own palette (`--jf-palette-*`), and keeps the layout. With the Light theme, the login box and some text keep fixed dark colours.

## Watchlist button

The KefinTweaks **Watchlist** button on the item page has no text of its own. With "Jellyfin Default" the CSS labels it "Watchlist" so it's the same size as Play, Watched, Favourite and the rest. Skins label their own buttons, so the label is left off there.

## Self-hosting

If KefinTweaks is served by the [KefinTweaks Local](https://github.com/kylerobi/jellyfin-plugin-kefintweaks-local) plugin, nothing changes: the skin links carry the same `data-kefin-skin` marker.
