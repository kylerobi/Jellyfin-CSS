# Jellyfin Enhanced

[Jellyfin Enhanced](https://github.com/n00bcodr/Jellyfin-Enhanced) adds icon-only buttons to the item page.

- **Report Issue** (Jellyseerr / Seerr, class `jellyseerr-report-issue-icon`): labelled "Report Issue", so it's a full-size pill like Play, Watched and Favourite. The theme places icons to the left of a text label, so a button without a label would collapse to a thin strip.
- **Any other icon-only button** (Spoiler blur, Hide, and so on): `.mainDetailButtons .detailButton-content` gets a minimum height, so it keeps the same height as the labelled buttons instead of collapsing.

To label another plugin button, add a rule next to the others in the "Plugin buttons" block:

```css
.your-button-class .detailButton-content:before {
    content: "Label";
}
```

Like the rest of the layout, these labels only apply with the KefinTweaks "Jellyfin Default" skin (see [kefintweaks.md](kefintweaks.md)). Skins handle their own buttons.
