# Terminal To The Max

The slides, images and a cheat sheet for the **Terminal To The Max** lecture, with
instructions on how to install every tool shown in it.

The talk itself runs inside the terminal: it's one Markdown file rendered by
[presenterm](https://github.com/mfontanini/presenterm).

- [Repository layout](#repository-layout)
- [Run the presentation](#run-the-presentation)
- [Live demo](#live-demo)
- [Installations](#installations)
  - [Terminals](#terminals)
  - [Zsh](#zsh)
  - [Oh My Zsh](#oh-my-zsh)
  - [Powerlevel10k](#powerlevel10k)
- [Navigation](#navigation)
- [Plugins](#plugins)
- [k9s](#k9s)
- [Python versions](#python-versions)
- [Modern CLI tools](#modern-cli-tools)
- [Bonus: the dancing parrot](#bonus-the-dancing-parrot)

## Repository layout

```
.
├── talk.md            # the presentation (34 slides, speaker notes inside)
├── config.yaml        # presenterm settings: image protocol, transitions, speaker notes
├── images/            # slide images
├── demo/
│   └── setup.sh       # builds the playground folder for the live demo
├── tools/
│   └── make_images.py # regenerates the images (Python + Pillow)
└── README.md          # this cheat sheet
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
4. Go full screen (`ctrl+cmd+F`) and set the font size, then run the overflow check above.

In iTerm2, Ghostty and Kitty, the default `auto` protocol should work, so you can remove
the `image_protocol` line there.

### Regenerate the images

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

It holds the three folders and the `package.json` from the [AutoComplete](#autocomplete) and
[npm](#npm) examples, plus a small git history for `gst` and `glol`.

What to show, in order:

1. **Autocomplete**: `cd dir⇥`, `cd Cats⇥`, `cd awes⇥⇥`, `npm run ⇥⇥`, `npm run build⇥⇥`
2. **Aliases**: `..`, `...`, `-`, `2`, `l`, `ll`, `z awes`, then `gst`, `gcb demo`, `gcmsg`, `glol`, `npmst`, `npmt`
3. **zsh-autosuggestions**: type the start of an earlier command, press `→` to accept the grey text
4. **zsh-syntax-highlighting**: type `gti` (red), fix it to `git` (green)
5. **sudo**: run a command that fails, press `Esc` twice

Run step 1 and 2 once before the talk, so `z` and the autosuggestions have history to use.
`ggp` and `ggl` need a remote, so only mention them.

## Installations

For macOS users with [Homebrew](https://brew.sh/) installed.

### Terminals

```bash
brew install --cask iterm2    # the macOS classic
brew install --cask warp      # blocks, workflows, built-in AI agent
brew install --cask ghostty   # fast, native UI, full Kitty graphics since 1.4
brew install --cask kitty     # GPU rendered, kittens, its own image protocol
```

### Zsh

macOS includes zsh by default, but you can also install it with Homebrew:

```bash
brew install zsh
```

### Oh My Zsh

```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

More details in the [Oh My Zsh wiki](https://github.com/ohmyzsh/ohmyzsh/wiki).

#### zsh-autosuggestions

Grey suggestions from your history as you type. Press `→` to accept.
[Install docs](https://github.com/zsh-users/zsh-autosuggestions/blob/master/INSTALL.md#oh-my-zsh)

```bash
git clone https://github.com/zsh-users/zsh-autosuggestions ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-autosuggestions
```

#### zsh-syntax-highlighting

Commands turn green when valid and red when not, before you press Enter.
[Install docs](https://github.com/zsh-users/zsh-syntax-highlighting/blob/master/INSTALL.md#oh-my-zsh)

```bash
git clone https://github.com/zsh-users/zsh-syntax-highlighting.git ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting
```

#### Turn the plugins on

In `~/.zshrc`:

```bash
plugins=(
  git npm kubectl docker
  sudo copypath extract z aliases
  history-substring-search colored-man-pages
  zsh-autosuggestions zsh-syntax-highlighting
)
```

### Powerlevel10k

The prompt from the lecture (it replaces Starship from the previous version of this talk).
It shows the folder, git status, the last command's result and time, Node and Python
versions, and the Kubernetes context.

> The [Powerlevel10k README](https://github.com/romkatv/powerlevel10k) says the project now
> has very limited support and no new features are planned. It's stable and works well.
> [Starship](https://starship.rs/) is the actively developed alternative.

#### 1. Install the font

Powerlevel10k recommends MesloLGS NF. Without a Nerd Font, icons show as boxes.

```bash
brew install --cask font-meslo-for-powerlevel10k
```

Then pick **MesloLGS NF** as the font in your terminal's settings. Other Nerd Fonts are
listed at [nerdfonts.com](https://www.nerdfonts.com/) (for example
`brew install --cask font-fira-code-nerd-font`). The old `homebrew/cask-fonts` tap is
archived, so no `brew tap` is needed anymore.

#### 2. Install the theme

```bash
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git "${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k"
```

In `~/.zshrc`:

```bash
ZSH_THEME="powerlevel10k/powerlevel10k"
```

#### 3. Configure

```bash
exec zsh        # the configuration wizard starts on its own
p10k configure  # run it again any time
```

#### 4. Tune the segments

The wizard writes `~/.p10k.zsh`. The settings from the lecture:

```bash
typeset -g POWERLEVEL9K_LEFT_PROMPT_ELEMENTS=(dir vcs newline prompt_char)
typeset -g POWERLEVEL9K_RIGHT_PROMPT_ELEMENTS=(
  status command_execution_time
  node_version pyenv virtualenv kubecontext
)

# Show the Kubernetes context only while typing these commands
typeset -g POWERLEVEL9K_KUBECONTEXT_SHOW_ON_COMMAND='kubectl|helm|kubens|k9s'

# Show the Node version in every folder, not only Node projects
typeset -g POWERLEVEL9K_NODE_VERSION_PROJECT_ONLY=false
```

## Navigation

### Aliases

```
l     # alias for ls -lah
ll    # alias for ls -lh

..    # go one directory back
...   # go two directories back
....  # go three directories back, and so forth

-     # go to the last directory
2     # go to the last last directory
3     # go to the last last last directory
```

With the `z` plugin, `z memeler` jumps to the folder you visit most that matches.

### AutoComplete

Given this directory structure:

```
.
├── Directory1
├── awesomeCats
└── awesomeStuff
```

```
# case insensitive
cd dir + tab # auto-complete to Directory1

# understand part of directory name
cd Cats + tab # auto-complete to awesomeCats

# interactive navigation
cd awes + tab + tab # open a menu with this as option: `awesomeCats` `awesomeStuff`
```

## Plugins

### Git

The full alias list is in the [git plugin](https://github.com/ohmyzsh/ohmyzsh/tree/master/plugins/git).

Favorite aliases:

```
gst   # git status
gco   # git checkout
gcb   # git checkout -b
gcmsg # git commit -m
gcam  # git commit -am

ggp   # git push current branch
ggl   # git pull current branch
glol  # git log with timeline
```

### npm

The npm plugin autocompletes npm scripts. Given this `package.json`:

```json
{
  "name": "awesome-package",
  "version": "1.0.0",
  "scripts": {
    "script1": "echo 'script1'",
    "script2": "echo 'script2'",
    "script3": "echo 'script3'",
    "build": "echo 'build'",
    "build:server": "echo 'build:server'",
    "build:client": "echo 'build:client'"
  }
}
```

```
npm run s + tab + tab     # open a menu with this as option: `script1` `script2` `script3`
npm run build + tab + tab # open a menu with this as option: `build` `build:server` `build:client`
npm run tab + tab         # open a menu with all the npm scripts as option
```

Favorite aliases:

```
npmt  # alias for npm test
npmst # alias for npm start
```

### kubectl

The full alias list is in the [kubectl plugin](https://github.com/ohmyzsh/ohmyzsh/tree/master/plugins/kubectl).

```
k     # kubectl
kgp   # kubectl get pods
kl    # kubectl logs
kaf   # kubectl apply -f
```

### Small daily wins

```
sudo       # press Esc twice to put sudo in front of the last command
copypath   # copy the current folder's path
extract    # extract any archive: extract file.tar.gz
als        # (aliases plugin) list every alias you have
```

## k9s

A full-screen terminal UI for Kubernetes.

```bash
brew install k9s

k9s                 # current context
k9s -n payments     # start in a namespace
k9s --context prod  # pick a cluster
k9s info            # where the config, skins and logs live
```

| Key | What it does |
|---|---|
| `:pods` `:deploy` `:svc` | Jump to a resource |
| `:ns` | Switch namespace |
| `:ctx` | Switch cluster |
| `/text` | Filter the list |
| `l` | Logs |
| `s` | Shell into the container |
| `d` | Describe |
| `y` | View YAML |
| `shift-f` | Port forward |
| `ctrl-d` | Delete |
| `:xray deploy` | Tree of everything a deployment owns |
| `:pulses` | Live cluster dashboard |
| `?` | All keys |

Tip: give production its own red skin, so you never confuse it with staging.

## Python versions

Three ways to keep the right Python per project. Each writes a file into the project
(`.python-version` or `mise.toml`), so the version follows you into the folder.

### pyenv

```bash
brew install pyenv
pyenv install 3.12
pyenv local 3.12
python --version
```

### uv

```bash
brew install uv
uv python install 3.12 3.13
uv python list
uv python pin 3.12
uv run python --version
```

### mise

```bash
brew install mise
mise use python@3.12
mise use node@22
python --version
```

Powerlevel10k's `pyenv` and `virtualenv` segments show which Python is active.

## Modern CLI tools

| Old | New | Why |
|---|---|---|
| `cat` | `bat` | Syntax highlighting and line numbers |
| `ls` | `eza` | Colors, icons, git status |
| `cd` | `zoxide` | Jump to folders by a part of the name |
| `grep` | `ripgrep` (`rg`) | Much faster, respects `.gitignore` |
| `ctrl-r` | `fzf` | Fuzzy search your history |

```bash
brew install bat eza zoxide ripgrep fzf
```

## Bonus: the dancing parrot

```bash
curl parrot.live   # ctrl+c to stop the party
```
