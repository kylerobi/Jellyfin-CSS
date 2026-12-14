# Account Requests and Wizarr Invites

Both plugins add a link under the sign-in form:

- [Account Requests](https://github.com/kylerobi/jellyfin-plugin-account-requests): "Don't have an account? Request one"
- [Wizarr Invites](https://github.com/kylerobi/jellyfin-plugin-wizarr): "Have an invite code? Join here"

The links sit in Jellyfin's login disclaimer, inside the sign-in box, so they get the theme's text colour and the sign-in box styling from `mycss_v12.css`.

The pages the links open (the sign-up form at `/AccountRequests/...` and the invite page at `/invite`) are separate pages, so Jellyfin's Custom CSS doesn't reach them:

- **Account Requests** uses its own dark style with a blue accent. It has its own Custom CSS box (**Dashboard → Account Requests → Appearance**), covered below.
- **Wizarr Invites** shows Wizarr's own sign-up page, styled by Wizarr.

## Matching the theme on the Account Requests pages

In **Dashboard → Account Requests → Appearance → Custom CSS**, paste [`examples/custom.css`](https://github.com/kylerobi/jellyfin-plugin-account-requests/blob/main/examples/custom.css) from the plugin's repository, press Save and reload the sign-up page. It gives the sign-up form and the welcome guide the same look as the sign-in page in `mycss_v12.css`:

- the green `#096b48` accent, `2rem` pill buttons with the shading and press effect, and `8px` text boxes that turn green while you type
- a frosted `#000000bf` box and the server's splash screen behind it
- the same heading weight as the "Sign In" title

The plugin's pages are built on `--ar-*` variables (colours, corner roundness, fields), so a smaller tweak can be as short as:

```css
:root {
    --ar-accent: #096b48;
    --ar-button-radius: 2rem;
    --ar-field-radius: 8px;
}
```

The full list of variables is in the plugin's [README](https://github.com/kylerobi/jellyfin-plugin-account-requests#custom-css).
