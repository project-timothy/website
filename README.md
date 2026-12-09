# Timothy — public website

The landing page at [asktimothy.org](https://asktimothy.org). Static HTML,
CSS, and the [Timothy design tokens](tokens.css); no build step.

The public face of Project Timothy. Tim's engine lives at
[project-timothy/engine](https://github.com/project-timothy/engine).

Four pages: `index.html` (home), `who.html` (who Tim serves), `built.html`
(how Tim is built and tested), and `security.html`. `vercel.json` serves them
at clean addresses (`/who`, `/built`, `/security`).

## Editing

The pages share `style.css` and `site.js` (the phone menu, the header's shadow, and a scroll reveal that
stays still for anyone who asks their device for less motion; every page reads with JavaScript off). Preview with `python3 -m http.server 8817 --bind 127.0.0.1`
and open `http://127.0.0.1:8817/index.html` (the clean addresses work only on Vercel,
so open the `.html` files locally).

Pictures: `img/` holds the web copies. `tools/make_art.sh` makes new raw art
(about $0.05 a picture through `~/bin/imagine`), and `tools/web_images.py`
turns the raw PNGs into `img/*.jpg`; the list of pictures lives there.
`tools/make_og.py` builds the share card, `og-image.png`, from `img/earth.jpg`.
`media/first-light.mp4` is the one-minute film; its piano credit sits under it on the home page.

Facts on the pages (test counts, attacks, lines of code) were counted on
2026-12-08. Recount before changing a number, and update the date beside it.

Colors, type, and spacing come from `tokens.css`, generated from the
brand kit. Don't hand-edit that file; a new version replaces it whole.

## Deploying

Pushes to `main` deploy automatically via Vercel.
