# Jellyfin-CSS
Just some CSS mods I use and others I found on reddit

## Files
- `mycss_v12.css`: theme for Jellyfin 12. Paste it into Dashboard → Branding → Custom CSS.
  - Green (`#096b48`) pill buttons with shading and a press effect, a frosted side menu and rounded cards.
  - KefinTweaks aware: the full theme applies with the "Jellyfin Default" skin. With any other KefinTweaks skin, the skin controls layout and colours and only the button shading is added.
  - Follows Jellyfin's theme setting (Settings → Display → Theme): Dark uses the green, other themes use their own colours.
- `mycss_v10.11.css`: older version for Jellyfin 10.11.

## Plugin docs
How `mycss_v12.css` works with other plugins:
- [KefinTweaks](docs/kefintweaks.md): skins, Jellyfin themes, the Watchlist button
- [Jellyfin Enhanced](docs/jellyfin-enhanced.md): Report Issue and other icon-only buttons
- [Password Reset](docs/password-reset.md): matching the button shading on its own pages
- [Account Requests and Wizarr Invites](docs/account-requests-and-wizarr.md): the sign-in links and their pages
- [Custom Tabs, Custom Menu Links, LogoSwap and more](docs/menus-tabs-and-others.md)
- `MisterDorli_v10.11.css`: someone else's CSS for 10.11.

Here's some photos of my setup:

Screenshots of `mycss_v12.css` with Jellyfin's Dark theme and no KefinTweaks skin (sample library):

**Sign-in page**

<img width="720" alt="Sign-in page with raised green buttons" src="screenshots/1-sign-in.png" />

**Home**

<img width="720" alt="Home page with rounded poster cards" src="screenshots/2-home.png" />

**Item details**

<img width="720" alt="Item details page with labelled raised buttons under the poster" src="screenshots/3-details.png" />

**Phone: item details and side menu**

<img width="300" alt="Item details on a phone" src="screenshots/4-details-phone.png" /> <img width="300" alt="Side menu open on a phone" src="screenshots/5-menu-phone.png" />
