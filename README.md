# Jellyfin-CSS
Just some CSS mods I use and others I found on reddit

## Files
- `mycss_v12.css`: theme for Jellyfin 12. Paste it into Dashboard → Branding → Custom CSS.
  - Green (`#096b48`) with depth: buttons, open tabs, the user menu and other menus share a light-to-dark gradient. Buttons are raised pills with a press effect, cards have a thin lit edge, and the side menu is frosted. To turn the gradient off, delete the "Green glow" block.
  - KefinTweaks aware: the full theme applies with the "Jellyfin Default" skin. With any other KefinTweaks skin, the skin controls layout and colours and only the button shading is added.
  - Follows Jellyfin's theme setting (Settings → Display → Theme): Dark uses the green, other themes use their own colours.
  - Needs the helper script `kefin-skin-flag.js` (JavaScript Injector plugin) so the theme can tell whether a KefinTweaks skin is active without slow page-wide CSS checks. This makes the home screen load much faster. See [KefinTweaks](docs/kefintweaks.md#helper-script-faster-home-screen).
- `kefin-skin-flag.js`: the helper script. Add it in JavaScript Injector, enabled, without requiring authentication, not as a module.
- `mycss_v10.11.css`: older version for Jellyfin 10.11.

## Plugin docs
How `mycss_v12.css` works with other plugins:
- [KefinTweaks](docs/kefintweaks.md): skins, Jellyfin themes, the Watchlist button
- [Jellyfin Enhanced](docs/jellyfin-enhanced.md): Report Issue and other icon-only buttons
- [Password Reset](docs/password-reset.md): matching the button shading on its own pages
- [Account Requests and Wizarr Invites](docs/account-requests-and-wizarr.md): the sign-in links, and matching the Account Requests pages
- [Custom Tabs, Custom Menu Links, LogoSwap and more](docs/menus-tabs-and-others.md)
- `MisterDorli_v10.11.css`: someone else's CSS for 10.11.

Here's some photos of my setup:

Screenshots of `mycss_v12.css` with Jellyfin's Dark theme, once without KefinTweaks and once with KefinTweaks and its NetFin skin (KefinTweaks' Watchlist, hamburger menu and Jellyfin Enhanced switched on, as in my setup). The library is a made-up demo; see [screenshots/demo-library](screenshots/demo-library) to rebuild it. The server logo in these shots is a placeholder "DEMO" logo, and the account is an administrator.

## Without KefinTweaks

**Sign-in page** (the background slowly pans across the server's splash screen)

<img width="720" alt="Sign-in page over the library splash screen, with green gradient buttons" src="screenshots/1-sign-in.png" />

**Home** (the header has the menu button, the logo, the tabs and the icons on the right)

<img width="720" alt="Home page with the pill header, library covers, gradient tiles for libraries without artwork, Continue Watching and Next Up" src="screenshots/2-home.png" />

**Side menu** (only the logo at the top, then the menu entries)

<img width="540" alt="Side menu open, with the logo at the top and the Home entry highlighted" src="screenshots/7-side-menu.png" />

**Movie details**

<img width="720" alt="Movie details page with labelled gradient buttons" src="screenshots/3-details.png" />

<img width="720" alt="Cast and crew and More Like This on the movie details page" src="screenshots/3b-cast.png" />

**Show details**

<img width="720" alt="Show details page with Next Up" src="screenshots/6-series.png" />

**Phone: movie details and side menu**

<img width="300" alt="Movie details on a phone" src="screenshots/4-details-phone.png" /> <img width="300" alt="Side menu open on a phone" src="screenshots/5-menu-phone.png" />

## With the KefinTweaks NetFin skin

With a KefinTweaks skin the skin controls the layout and colours; only the button shading, the header logo and the side menu changes from `mycss_v12.css` are added.

**Home**

<img width="720" alt="Home page with the NetFin skin" src="screenshots/kefintweaks-2-home.png" />

**Movie details**

<img width="720" alt="Movie details page with the NetFin skin" src="screenshots/kefintweaks-3-details.png" />

**Show details**

<img width="720" alt="Show details page with the NetFin skin" src="screenshots/kefintweaks-6-series.png" />

**Side menu**

<img width="540" alt="Side menu open with the NetFin skin" src="screenshots/kefintweaks-7-side-menu.png" />

**Phone: side menu**

<img width="300" alt="Side menu open on a phone with the NetFin skin" src="screenshots/kefintweaks-5-menu-phone.png" />
