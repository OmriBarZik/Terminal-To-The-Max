---
title: "**Terminal To The Max**"
sub_title: Terminals, plugins, Powerlevel10k, k9s and Python versions
author: Omri Bar-Zik
theme:
  name: catppuccin-mocha
---

<!--
speaker_note: |
  Hi everyone, I'm Omri Bar-Zik, a senior frontend developer at Gong.
  Today I'll show you how to make your terminal faster, smarter and a lot nicer to look at.
  And by the way, this whole talk is running inside a terminal. No Keynote, no Google Slides.
-->

<!-- end_slide -->

<!-- no_footer -->
<!-- jump_to_middle -->

![image:width:100%](images/title.png)

<!--
speaker_note: |
  Yes, that's a real image, drawn by the terminal. We'll see how in a few minutes.
-->

<!-- end_slide -->

What's in it for me?
===

<!-- incremental_lists: true -->

1. **Terminals**: iTerm2, Warp, Ghostty and Kitty
2. **Oh My Zsh**: plugins that do the boring work for you
3. **Powerlevel10k**: a prompt that tells you what you need to know
4. **k9s**: Kubernetes without typing `kubectl` a hundred times
5. **Python versions**: pyenv, uv and mise
6. **Bonus**: modern CLI tools, and a parrot

<!--
speaker_note: |
  Six stops. No live coding today: everything you see is a real setup you can copy.
-->

<!-- end_slide -->

Terminal vs. shell
===

<!-- column_layout: [1, 1] -->

<!-- column: 0 -->

### Terminal 🖥️

A program that opens a window and lets you talk to the shell.

It draws text, colors, fonts and (today) images.

<!-- column: 1 -->

<!-- pause -->

### Shell 🐚

A program that exposes the operating system's services to you.

It starts programs, reads and writes files, and runs your scripts.

<!-- reset_layout -->

<!-- pause -->

> The terminal is the screen. The shell is the brain.

<!--
speaker_note: |
  There are many kinds of terminals: the font, the novel, five songs, and of course the movie "The Terminal".
  Today we mean the computer terminal: a program that opens a window and lets you talk to the shell.
  A shell exposes the operating system's services: start programs, read and write files, anything, if you know the commands.
-->

<!-- end_slide -->

So many shells
===

<!-- column_layout: [1, 1, 1] -->

<!-- column: 0 -->

### bash

The classic.
Default on most Linux machines and CI servers.

<!-- column: 1 -->

### fish

The friendly one.
Great features out of the box, but not bash-compatible.

<!-- column: 2 -->

### zsh ⭐

The balance.
Default on macOS, rich features, bash-friendly.

<!-- reset_layout -->

<!-- pause -->

**Today we take zsh to the max.**

<!--
speaker_note: |
  Bash is the best known, and the default on many Linux machines and CI.
  Fish is cool and has excellent features, but poor compatibility with bash scripts.
  Zsh is the default on Macs, with a good balance of features and compatibility. That's the one we improve today.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

01 · The terminals
===

<!-- end_slide -->

<!-- jump_to_middle -->

![image:width:100%](images/terminals.png)

<!--
speaker_note: |
  Four terminals I want to show you. They all run zsh, and everything in this talk works in all of them.
  The difference is what the terminal itself gives you on top.
-->

<!-- end_slide -->

iTerm2: the macOS classic
===

<!-- incremental_lists: true -->

* Split panes, profiles and hotkey windows
* **tmux integration**: tmux sessions as native tabs and windows
* **Triggers**: react to text, for example highlight `ERROR` in red
* **Shell integration**: jump between commands, see where each one started
* Inline images with `imgcat`

```bash
brew install --cask iterm2
```

<!--
speaker_note: |
  iTerm2 has been the default "real terminal" on Mac for over a decade.
  Free, stable, and packed with features most people never open.
-->

<!-- end_slide -->

Warp: the modern default
===

<!-- incremental_lists: true -->

* Output comes in **blocks**: copy, share or search one command's output
* An input editor that behaves like a code editor
* **Workflows**: saved, parameterized commands for the team
* A built-in AI agent
* Written in Rust, rendered on the GPU
* Shows images: iTerm2 protocol and Kitty protocol (since March 2025)

```bash
brew install --cask warp
```

<!--
speaker_note: |
  Warp rethinks the terminal: every command and its output is a block.
  This deck runs in Warp, which is how you're seeing images right now.
-->

<!-- end_slide -->

Ghostty: fast and native
===

<!-- incremental_lists: true -->

* Built by Mitchell Hashimoto (HashiCorp's co-founder)
* Written in Zig, rendered on the GPU
* A **native** UI on each OS: it feels like a Mac app on a Mac
* Zero config to start, one plain text file when you want more
* Version 1.4 (Oct 2026): full Kitty graphics protocol support

```bash
brew install --cask ghostty
```

<!--
speaker_note: |
  Ghostty's goal is to be fast, feature rich and native, without choosing two of three.
  Version 1.4 added the complete Kitty graphics protocol, animated images included.
-->

<!-- end_slide -->

Kitty: the power user's terminal
===

<!-- incremental_lists: true -->

* GPU rendered, driven entirely by keyboard and config
* **Kittens**: small built-in tools
  * `kitten icat` shows images
  * `kitten diff` shows side-by-side diffs
  * `kitten ssh` brings your shell setup to remote machines
* Created the **Kitty graphics protocol**, which other terminals now adopt

```bash
brew install --cask kitty
```

<!--
speaker_note: |
  Kitty is for people who want to control everything from a config file.
  Its image protocol became the standard others implement: Ghostty, Warp and iTerm2 all speak it.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

![image:width:100%](images/image-protocols.png)

<!--
speaker_note: |
  This slide is literally a PNG. presenterm sends it to the terminal using an image protocol.
  There are three main ones: iTerm2's inline images, the Kitty graphics protocol, and the old sixel.
  Which one works depends on your terminal.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

02 · Oh My Zsh
===

<!-- end_slide -->

Oh My Zsh
===

An open-source framework on top of zsh: **themes**, **plugins**, better completion and smarter history.

<!-- pause -->

### Install in one line

```bash
sh -c "$(curl -fsSL \
  https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

<!-- pause -->

### Turn plugins on in `~/.zshrc`

```bash
plugins=(
  git kubectl docker
  sudo copypath extract z
  history-substring-search colored-man-pages
  zsh-autosuggestions zsh-syntax-highlighting
)
```

<!--
speaker_note: |
  Paste one command, five seconds later Oh My Zsh is installed.
  Everything else is one list in your .zshrc.
-->

<!-- end_slide -->

Plugins that type for you
===

<!-- column_layout: [1, 1] -->

<!-- column: 0 -->

### git

```bash
gst   # git status
gco   # git checkout
gcb   # git checkout -b
gl    # git pull
gp    # git push
```

<!-- column: 1 -->

### kubectl

```bash
k     # kubectl
kgp   # kubectl get pods
kl    # kubectl logs
kaf   # kubectl apply -f
```

<!--
speaker_note: |
  These are all built in. You only add the name to the plugins list.
  Hundreds of aliases, and you can list them all with "als".
-->

<!-- end_slide -->

Small, daily wins
===

<!-- incremental_lists: true -->

* **sudo**: press `Esc` twice to put `sudo` in front of the last command
* **copypath**: copy the current folder's path
* **extract**: `extract anything.tar.gz`, whatever the format
* **z**: `z memeler` jumps to the folder you visit most
* **aliases**: `als` lists every alias you have

<!--
speaker_note: |
  The sudo one alone saves you from retyping commands every day.
-->

<!-- end_slide -->

Two plugins everyone should have
===

<!-- column_layout: [1, 1] -->

<!-- column: 0 -->

### zsh-autosuggestions

Grey "ghost text" from your history.
Press `→` to accept.

<!-- column: 1 -->

### zsh-syntax-highlighting

Commands turn **green** when valid and **red** when not, before you press Enter.

<!-- reset_layout -->

<!-- pause -->

```bash
git clone https://github.com/zsh-users/zsh-autosuggestions \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-autosuggestions

git clone https://github.com/zsh-users/zsh-syntax-highlighting \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting
```

<!--
speaker_note: |
  These two aren't built in, so you clone them once into the custom plugins folder.
  After that, add them to the plugins list like any other.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

03 · Powerlevel10k
===

<!-- end_slide -->

<!-- jump_to_middle -->

![image:width:100%](images/prompt-before-after.png)

<!--
speaker_note: |
  Same shell, same machine. The difference is the prompt.
  Folder, git branch and status, last command's result and time, Node and Python versions, and which Kubernetes cluster I'm on.
-->

<!-- end_slide -->

Why Powerlevel10k
===

<!-- incremental_lists: true -->

* **Instant prompt**: your shell is usable before your plugins finish loading
* **`p10k configure`**: a wizard that builds your prompt by asking questions
* **Transient prompt**: old prompts shrink, so history stays clean
* **Show on command**: the Kubernetes segment appears only when you type `kubectl`
* Very fast, even in huge git repos

<!-- pause -->

> Honest note: the project is feature-complete and in "very limited support" mode.
> It works great today. Starship is the actively developed alternative.

<!--
speaker_note: |
  In the previous version of this talk I used Starship. I moved to Powerlevel10k for instant prompt and the wizard.
  Be aware the README says it has very limited support now: no new features, most bugs won't be fixed.
  For me it's done, stable software. If you want something actively developed, Starship is still a good pick.
-->

<!-- end_slide -->

Install in three steps
===

### 1. Get a Nerd Font

Powerlevel10k recommends **MesloLGS NF**.

```bash
brew install --cask font-meslo-for-powerlevel10k
```

<!-- pause -->

### 2. Clone the theme

```bash
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git \
  "${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k"
```

<!-- pause -->

### 3. Turn it on and configure

```bash
# ~/.zshrc
ZSH_THEME="powerlevel10k/powerlevel10k"
```

```bash
exec zsh        # the wizard starts on its own
p10k configure  # run it again any time
```

<!--
speaker_note: |
  Without a Nerd Font you'll see boxes instead of icons, so the font comes first.
  Then clone, set ZSH_THEME, restart the shell, and answer the wizard's questions.
-->

<!-- end_slide -->

Make the prompt work for you
===

```bash +line_numbers {1-7|9-10|12-13}
# ~/.p10k.zsh
typeset -g POWERLEVEL9K_LEFT_PROMPT_ELEMENTS=(
  dir vcs newline prompt_char)
typeset -g POWERLEVEL9K_RIGHT_PROMPT_ELEMENTS=(
  status command_execution_time
  node_version pyenv virtualenv kubecontext)

# Show the cluster only when it matters
typeset -g POWERLEVEL9K_KUBECONTEXT_SHOW_ON_COMMAND='kubectl|helm|kubens|k9s'

# Show Node everywhere, not only in Node projects
typeset -g POWERLEVEL9K_NODE_VERSION_PROJECT_ONLY=false
```

<!--
speaker_note: |
  The wizard writes everything to ~/.p10k.zsh. You can edit it by hand.
  My favorite: the Kubernetes context appears only when you're about to run kubectl, helm or k9s.
  So you always know which cluster you're about to touch, without the noise the rest of the time.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

04 · k9s
===

<!-- end_slide -->

k9s: Kubernetes in your terminal
===

A full-screen terminal UI that watches your cluster and lets you act on it with single keys.

```bash
brew install k9s
k9s                 # current context
k9s -n payments     # start in a namespace
k9s --context prod  # pick a cluster
k9s info            # where the config, skins and logs live
```

<!-- pause -->

![image:width:80%](images/k9s.png)

<!--
speaker_note: |
  k9s is like htop for Kubernetes. It refreshes live, so a crashing pod jumps out at you.
-->

<!-- end_slide -->

k9s cheat sheet
===

<!-- column_layout: [1, 1] -->

<!-- column: 0 -->

### Move around

| Key | What it does |
|---|---|
| `:pods` `:deploy` `:svc` | Jump to a resource |
| `:ns` | Switch namespace |
| `:ctx` | Switch cluster |
| `/text` | Filter the list |
| `?` | Show all keys |

<!-- column: 1 -->

### Act on a resource

| Key | What it does |
|---|---|
| `l` | Logs |
| `s` | Shell into the container |
| `d` | Describe |
| `y` | View YAML |
| `shift-f` | Port forward |
| `ctrl-d` | Delete ⚠️ |

<!-- reset_layout -->

<!-- pause -->

**Pro tips:** `:xray deploy` shows a tree of everything a deployment owns, and `:pulses` gives a live dashboard of the cluster.

<!--
speaker_note: |
  Nearly everything is one key. Press question mark any time to see them.
  And this is why the Powerlevel10k kubecontext segment matters: know where you are before you press ctrl-d.
-->

<!-- end_slide -->

Make k9s yours
===

<!-- incremental_lists: true -->

* **Skins**: color themes per cluster, for example **red for prod**
* **Aliases**: your own shortcuts, like `:dp` for deployments
* **Plugins**: bind a key to any shell command, like opening a pod's dashboard
* **Hotkeys**: one key to your favorite views

<!-- pause -->

Run `k9s info` to see where these files live on your machine.

<!--
speaker_note: |
  A red skin for production is the single best k9s setting. You will never confuse prod and staging again.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

05 · Python versions
===

<!-- end_slide -->

<!-- jump_to_middle -->

![image:width:100%](images/python-versions.png)

<!--
speaker_note: |
  Ask a Mac "which python" and you might get the system one, Homebrew's, or something else.
  One project needs 3.11, another 3.13. We need a version manager.
-->

<!-- end_slide -->

Three ways to manage Python versions
===

<!-- column_layout: [1, 1, 1] -->

<!-- column: 0 -->

### pyenv

The classic. Shims on your `PATH`.

```bash
pyenv install 3.12
pyenv local 3.12
python --version
```

<!-- column: 1 -->

### uv

Very fast, from Astral. Python and packages.

```bash
uv python install 3.12 3.13
uv python pin 3.12
uv run python --version
```

<!-- column: 2 -->

### mise

One tool for Python, Node, Go and more.

```bash
mise use python@3.12
mise use node@22
python --version
```

<!-- reset_layout -->

<!-- pause -->

All three write a file into the project (`.python-version` or `mise.toml`), so the right version follows you into the folder.

<!--
speaker_note: |
  pyenv is the classic: it puts shims on your PATH and picks the version per folder.
  uv installs Python in seconds and also handles virtual environments and packages.
  mise does the same idea for many languages at once, so it can replace nvm and pyenv together.
  And Powerlevel10k's pyenv and virtualenv segments show you which one is active.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

06 · Bonus round
===

<!-- end_slide -->

Modern replacements for old commands
===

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

<!--
speaker_note: |
  These are drop-in upgrades. Install them, alias the old names, and you're done.
-->

<!-- end_slide -->

This talk was a terminal
===

Built with **presenterm**: Markdown in, slides out.

```markdown
Slide title
===

* A bullet
<!-- pause -->
* Another bullet

![image:width:80%](images/k9s.png)

<!-- end_slide -->
```

```bash
brew install presenterm
presenterm talk.md
```

<!--
speaker_note: |
  Every slide you saw is one Markdown file. Images, columns, code highlighting and speaker notes, all in the terminal.
  My speaker notes are running in a second terminal right now.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

One more thing 🦜
===

```bash
curl parrot.live
```

Try it after the talk. Press `ctrl-c` to stop the party.

<!--
speaker_note: |
  The dancing parrot from the original talk. Don't run it now, or we'll be here all night.
-->

<!-- end_slide -->

<!-- no_footer -->
<!-- jump_to_middle -->

![image:width:100%](images/questions.png)

<!--
speaker_note: |
  Thank you! Questions?
-->
