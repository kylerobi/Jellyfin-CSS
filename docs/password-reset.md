# Password Reset

The [Password Reset](https://github.com/kylerobi/jellyfin-plugin-password-reset) plugin's **Forgot password** and **reset** pages are separate pages, so Jellyfin's Custom CSS (Dashboard → General → Branding) doesn't reach them. Its **add-your-email** prompt shows inside the web client, so it gets both.

The plugin's defaults already match this theme: green `#096b48`, `2rem` rounding, `8px` text boxes, a `#000000bf` blurred box and the server's splash screen behind it.

## Matching the button shading

To give the plugin's buttons the same raised look and green gradient as `mycss_v12.css`, paste this into the plugin's **Appearance → Custom CSS**:

```css
/* Raised buttons with a gradient, like mycss_v12.css */
button, .pr-btn, button:hover, .pr-btn:hover {
    background:
        radial-gradient(95% 110% at 0% 0%, color-mix(in oklab, var(--pr-accent) 64%, #4df0ae), transparent),
        radial-gradient(75% 85% at 100% 100%, color-mix(in oklab, var(--pr-accent) 78%, #1fb5a8), transparent),
        color-mix(in oklab, var(--pr-accent) 42%, #02140f);
}
button, .pr-btn {
    border: 1px solid rgba(0, 0, 0, .35);
    box-shadow:
        inset 0 1px 0 rgba(255, 255, 255, .30),
        inset 0 -2px 0 rgba(0, 0, 0, .22),
        0 3px 0 #04452e,
        0 6px 14px rgba(0, 0, 0, .45);
    text-shadow: 0 1px 1px rgba(0, 0, 0, .45);
    transition: transform .12s ease, box-shadow .12s ease, filter .12s ease;
}
button:hover, .pr-btn:hover {
    filter: brightness(1.15);
    transform: translateY(-1px);
}
button:active, .pr-btn:active {
    filter: brightness(.95);
    transform: translateY(2px);
    box-shadow:
        inset 0 2px 5px rgba(0, 0, 0, .45),
        0 1px 0 #04452e,
        0 2px 4px rgba(0, 0, 0, .4);
}
```

## Other colours

Change the colours with the `--pr-*` variables in a `:root { }` block in the same box. The Appearance tab lists them all. The most useful are:

| Variable | Default | What it changes |
|---|---|---|
| `--pr-accent` | `#096b48` | Buttons, field labels, focused fields |
| `--pr-accent-hover` | `#0b8259` | Buttons under the mouse (the gradient above replaces it) |
| `--pr-round` | `2rem` | Box and button rounding |
| `--pr-field-round` | `8px` | Text box rounding |
| `--pr-box` | `#000000bf` | The box everything sits in |
| `--pr-background` | the splash screen | Page background (`none` for plain) |
