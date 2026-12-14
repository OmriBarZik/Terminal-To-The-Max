# Terminal To The Max

Every tool from the **Terminal To The Max** lecture, with how to install and use it.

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
- [Bonus: terminal animations](#bonus-terminal-animations)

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
  git npm kubectl sudo z aliases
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

#### 1. Install a Nerd Font: Fira Code

[Nerd Fonts](https://www.nerdfonts.com/) are coding fonts patched with thousands of icons
(Font Awesome, Devicons, Octicons, Material Design, Powerline symbols). Powerlevel10k draws
its icons from one, and without one they show as boxes.

The lecture uses **FiraCode Nerd Font**: [Fira Code](https://github.com/tonsky/FiraCode) with
programming ligatures (`=>`, `!=`, `===` drawn as one symbol) plus the Nerd Font icons.

```bash
brew install --cask font-fira-code-nerd-font
```

Then pick **FiraCode Nerd Font** as the font in your terminal's settings, and turn on ligatures:

| Terminal | Ligatures |
|---|---|
| Warp | Settings > Appearance > Text > **Show ligatures in terminal** |
| iTerm2 | Settings > Profiles > Text > **Ligatures** |
| Ghostty | On by default |
| Kitty | On by default |

Powerlevel10k's own recommendation is MesloLGS NF (`brew install --cask font-meslo-for-powerlevel10k`).
Any Nerd Font works. After you change the font, run `p10k configure` again.
The old `homebrew/cask-fonts` tap is archived, so no `brew tap` is needed anymore.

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
typeset -g POWERLEVEL9K_KUBECONTEXT_SHOW_ON_COMMAND='kubectl|helm|k9s'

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
z awes     # (z plugin) jump to the folder you visit most that matches
als        # (aliases plugin) list every alias you have
```

## Is your terminal slow?

Measure how long a new shell takes to start:

```bash
time zsh -i -c exit
```

Find what's slow with zsh's built-in profiler. Add `zmodload zsh/zprof` as the first line of `~/.zshrc` and `zprof` as the last line, open a new tab, and read the table. Remove both lines when you're done.

The usual causes are nvm, compinit and too many plugins. Two fixes go a long way:

```bash
# before Oh My Zsh loads: load nvm only when you first type node, npm or nvm
zstyle ':omz:plugins:nvm' lazy yes

# in ~/.p10k.zsh: draw the prompt before everything else finishes loading
typeset -g POWERLEVEL9K_INSTANT_PROMPT=quiet
```

Use Oh My Zsh's `nvm` plugin instead of sourcing nvm's own script, and remove plugins you don't use.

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

## Bonus: terminal animations

```bash
curl parrot.live          # the dancing parrot, ctrl+c to stop the party
curl ascii.live/donut     # ascii.live: 90+ animations from the same author
curl ascii.live/nyan
curl ascii.live/matrix
```

The full list of [ascii.live](https://github.com/hugomd/ascii-live) animations is in its
`frames/frames.go`: try `dino`, `rocket`, `earth`, `dvd` and more.

## Presenting this talk

The talk is a [Slidev](https://sli.dev) deck with a real terminal inside the demo slides when you run it locally.
The slides are online at https://terminal-to-the-max.omribarzik.com/.
How to run it, present it and set up the live demo: [PRESENTATION.md](PRESENTATION.md).
