# Account Requests and Wizarr Invites

Both plugins add a link under the sign-in form:

- [Account Requests](https://github.com/kylerobi/jellyfin-plugin-account-requests): "Don't have an account? Request one"
- [Wizarr Invites](https://github.com/kylerobi/jellyfin-plugin-wizarr): "Have an invite code? Join here"

The links sit in Jellyfin's login disclaimer, inside the sign-in box, so they get the theme's text colour and the sign-in box styling from `mycss_v12.css`.

The pages the links open (the sign-up form at `/AccountRequests/...` and the invite page at `/invite`) are separate pages, so Jellyfin's Custom CSS doesn't reach them:

- **Account Requests** uses its own dark style with a blue accent. It has no Custom CSS setting yet.
- **Wizarr Invites** shows Wizarr's own sign-up page, styled by Wizarr.
