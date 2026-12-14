# Presenting Terminal To The Max

The talk is a [Slidev](https://sli.dev) deck. When you present it from your own computer, a few slides hold a real, working terminal, so the live demo happens inside the slides.

## What's in this repo

| Path | What it is |
| --- | --- |
| `slides.md` | The whole deck, with speaker notes in the HTML comments |
| `components/Terminal.vue` | The live terminal shown on the demo slides |
| `components/Tile.vue` | An icon with a short label, used for the icon grids |
| `vite.config.ts` | Connects that terminal to a real shell on your machine (dev server only) |
| `style.css` | Catppuccin Mocha colors and the Fira Code font |
| `public/images/` | The slide images |
| `tools/make_images.py` | Draws the slide images |
| `demo/setup.sh` | Builds the `~/ttm-demo` folder used in the live demo |
| `.github/workflows/deploy.yml` | Builds the deck and publishes it to GitHub Pages |

## Running it

You need Node 22.22 or newer.

```bash
npm install
npm run dev
```

The deck opens at http://localhost:3030.

- **Presenter view:** http://localhost:3030/presenter shows your notes, the next slide and a timer. Put it on your laptop and the deck on the projector.
- **Keys:** arrows or space to move, `o` for the slide overview, `f` for full screen, `d` for dark mode.
- **PDF:** `npm run export` writes a PDF of the slides (it installs a headless browser the first time).

## The live terminal

The live slides (Autocomplete, Aliases, The two must-haves, The prompt, Python versions, and the bonus slide) each hold a real terminal.

- It only runs with `npm run dev`. On the published site it shows a short note instead.
- If it fails on the day, each live slide has a small **backup ↪** link in its bottom corner. It jumps to a backup slide at the end of the deck with the same commands as code. Press `g` and type `backup` to jump there by hand.
- Click inside it to type. Click outside it to get your arrow keys back for the slides.
- All demo slides share one shell, so a `cd` on one slide carries over to the next. The presenter view and the projector window show the same shell.
- It starts a login shell (`$SHELL -l`), so your Oh My Zsh, plugins and Powerlevel10k load as usual.
- It starts in `~/ttm-demo`. Use the `cwd` prop to change that, for example `<Terminal id="bonus" cwd="~" />`. If the folder is missing, it starts in your home folder.
- Install a Nerd Font (FiraCode Nerd Font) so the prompt icons draw properly.
- It uses [node-pty](https://github.com/microsoft/node-pty), which `npm install` builds for your machine. If that build fails, the deck still runs and the terminal says it couldn't start.
- It only accepts connections from your own machine (localhost, same origin), so nobody on the venue Wi-Fi can type into your shell.

## The live demo

Build the demo folder once before the talk:

```bash
bash demo/setup.sh
```

It creates `~/ttm-demo` with a few folders, a `package.json` full of scripts and a git repo with a `feature/cats` branch. It refuses to run if the folder already exists and isn't empty.

The script for each demo slide is in that slide's speaker notes:

1. **Autocomplete:** `cd dir` Tab, `cd Cats` Tab, `cd awes` Tab Tab, `npm run` Tab Tab.
2. **Aliases:** `..`, `...`, `-`, `z awes`, then `gst`, `gcb`, `gcmsg`, `glol`, `npmst`, `npmt`.
3. **The two must-haves:** autosuggestions (right arrow accepts), syntax highlighting (`gti` red, `git` green), and sudo with `Esc` `Esc`.
4. **The prompt:** `git checkout feature/cats`, `sleep 3`, `false`, then type `kubectl ` without Enter to show the cluster.
5. **Python versions:** `which python`, `uv python list`, `uv python pin 3.12`, `python --version` (needs uv).
6. **Bonus:** `curl parrot.live`, then `curl ascii.live/donut`, `ascii.live/nyan` and `ascii.live/matrix`. Press `Ctrl+C` to stop each one.

## Publishing to GitHub Pages

Every push to `main` runs `.github/workflows/deploy.yml`, which builds the deck and publishes it to:

https://terminal-to-the-max.omribarzik.com/

To turn it on the first time:

1. Open the repo's **Settings > Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Open the **Actions** tab and re-run the latest "Deploy slides to GitHub Pages" run (or push any change).

The custom domain needs two more settings:

1. **Cloudflare:** a `CNAME` record from `terminal-to-the-max` to `omribarzik.github.io`, set to **DNS only** (grey cloud).
2. **GitHub:** in **Settings > Pages**, type `terminal-to-the-max.omribarzik.com` under **Custom domain**, save, then tick **Enforce HTTPS** once GitHub offers it.

The deck is built for the root of that domain (`npm run build`). To host it under a path instead, build with `npx slidev build --base /some-path/`.

GitHub Pages on a private repo needs a paid plan (Pro, Team or Enterprise). On a free plan the repo has to be public. Either way, the published site itself is public.

You can also run the workflow by hand from the Actions tab (it has a "Run workflow" button).

## Regenerating the images

The slide images are drawn by a script with Pillow and Fira Code:

```bash
pip install pillow
python3 tools/make_images.py public/images
```

It looks for Fira Code in your fonts folders. Set `FIRA_CODE_DIR` to a folder of Fira Code `.ttf` files if it can't find them.
