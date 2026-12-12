# Presenting Terminal To The Max

How to run this deck, show its images in Warp and prepare the live demo.
The tools themselves are in the [README](README.md).

## Repository layout

```
.
├── talk.md            # the presentation (37 slides, speaker notes inside)
├── config.yaml        # presenterm settings: image protocol, transitions, speaker notes
├── images/            # slide images
├── demo/
│   └── setup.sh       # builds the playground folder for the live demo
├── tools/
│   └── make_images.py # regenerates the images (Python + Pillow)
├── README.md          # the tools from the talk, with install steps
└── PRESENTATION.md    # this file
```

## Run the presentation

```bash
brew install presenterm

presenterm -c config.yaml talk.md      # while editing: reloads on every save
presenterm -c config.yaml -p talk.md   # on stage: presentation mode
```

Speaker notes in a second terminal window:

```bash
presenterm -c config.yaml -l talk.md
```

Keys: arrows or space to move, `gg` first slide, `G` last slide, `ctrl+c` to quit.

Check that nothing is cut off at your font size (it passes at 100 × 30 and larger):

```bash
presenterm -c config.yaml --validate-overflows talk.md
```

### Showing images in Warp

Warp draws images with the iTerm2 image protocol and the Kitty graphics protocol
(both since March 2025). There is no setting to turn on.

1. Update Warp to a recent build.
2. `config.yaml` forces `image_protocol: iterm2`. If images don't show, change it to
   `kitty-remote`. Avoid `kitty-local`: it sends images as files, which Warp doesn't read yet.
3. Don't run it inside tmux, or turn on `set -g allow-passthrough on`.
4. Set the font to **FiraCode Nerd Font** and turn on **Show ligatures in terminal**
   (Settings > Appearance > Text). Install steps are in the [README](README.md#1-install-a-nerd-font-fira-code).
5. Go full screen (`ctrl+cmd+F`) and set the font size, then run the overflow check above.

In iTerm2, Ghostty and Kitty, the default `auto` protocol should work, so you can remove
the `image_protocol` line there.

### Regenerate the images

The images use Fira Code. The script finds FiraCode Nerd Font in `~/Library/Fonts` after
`brew install --cask font-fira-code-nerd-font`, or a folder you point to with `FIRA_CODE_DIR`.

```bash
pip install pillow
python3 tools/make_images.py images
```

## Live demo

The Oh My Zsh part of the talk is live. The slides are cue cards, and the full script is in the
speaker notes. Before the talk, build the playground (it only creates a new folder):

```bash
bash demo/setup.sh        # creates ~/ttm-demo
cd ~/ttm-demo
```

It holds the three folders and the `package.json` from the [AutoComplete](README.md#autocomplete) and
[npm](README.md#npm) examples, plus a small git history for `gst` and `glol`.

What to show, in order:

1. **Autocomplete**: `cd dir⇥`, `cd Cats⇥`, `cd awes⇥⇥`, `npm run ⇥⇥`, `npm run build⇥⇥`
2. **Aliases**: `..`, `...`, `-`, `2`, `l`, `ll`, `z awes`, then `gst`, `gcb demo`, `gcmsg`, `glol`, `npmst`, `npmt`
3. **zsh-autosuggestions**: type the start of an earlier command, press `→` to accept the grey text
4. **zsh-syntax-highlighting**: type `gti` (red), fix it to `git` (green)
5. **sudo**: run a command that fails, press `Esc` twice

Run step 1 and 2 once before the talk, so `z` and the autosuggestions have history to use.
`ggp` and `ggl` need a remote, so only mention them.
