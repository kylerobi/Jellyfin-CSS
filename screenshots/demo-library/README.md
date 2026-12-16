# Demo library for screenshots

A made-up Jellyfin library (16 movies, 4 shows, cast, library covers and watch history) used for the README screenshots. Every title, person and picture here is fictional and drawn by the scripts, so the screenshots can be retaken whenever the CSS changes.

## What's here

| File | What it does |
| --- | --- |
| `art/` | The finished artwork: posters, backdrops, thumbs, logos, season posters, episode stills, cast photos, library covers and a profile picture. |
| `data.py` | Titles, years, descriptions, genres, ratings and colours of every movie and show. |
| `gen.py`, `make.py` | Draw the artwork into `art/`. Only needed to add or change titles (`pip install pillow`). |
| `make_media.py` | Creates `movies/` and `shows/` folders with small placeholder videos (black picture, silent audio) so Jellyfin reports real runtimes. Needs `ffmpeg`. |
| `load.py` | Fills in a Jellyfin 12 server: metadata, artwork, cast photos, library covers, avatar, Continue Watching, Next Up and favourites. |
| `screenshots.js` | Applies `mycss_v12.css` as the server's custom CSS and takes the README screenshots with Playwright. |

## Retaking the screenshots

1. Run a throwaway Jellyfin 12 server, for example `docker run -d -p 8096:8096 -v $PWD/media:/media jellyfin/jellyfin`, and finish its setup wizard.
2. `python3 make_media.py ./media`, then add two libraries in the dashboard: Movies (`/media/movies`) and Shows (`/media/shows`, type Shows). Let the scan finish.
3. `JF_TOKEN=<API key> python3 load.py` (create the key in Dashboard → API Keys). Then run a library scan again so the sign-in page's splash screen is rebuilt from the new artwork.
4. `JF_TOKEN=<API key> JF_USER=<user> JF_PASS=<password> node screenshots.js`. The images go to `./shots/`; copy them up one folder.

`JF` sets the server address (default `http://localhost:8096`) and `CSS` the stylesheet to apply (default `../../mycss_v12.css`).

## Notes on the README screenshots

- The server logo is swapped for a plain "DEMO" placeholder at screenshot time (the header and side menu are drawn around the server logo), and the pages are shown as an administrator.
- The "KefinTweaks" set uses the NetFin skin (`kefinTweaks_selectedSkin` = `NetFin` in the browser's local storage) with `kefin-skin-flag.js` added in JavaScript Injector. The "no skin" set uses KefinTweaks' "Jellyfin Default".
- Any browser automation works for the shots; `screenshots.js` above uses Playwright.
