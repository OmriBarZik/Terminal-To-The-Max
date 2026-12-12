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

1. **Terminals**
2. **Oh My Zsh**, live
3. **Powerlevel10k**
4. **k9s**
5. **Python versions**
6. **Bonus**

<!--
speaker_note: |
  Six stops: four terminals, Oh My Zsh with a live demo, Powerlevel10k, k9s, Python versions, and a bonus.
  You don't need to write anything down. Every install step is in the README of the repo, link at the end.
-->

<!-- end_slide -->

Terminal vs. shell
===

<!-- column_layout: [1, 1] -->

<!-- column: 0 -->

### Terminal 🖥️

Draws the window: text, colors, fonts, images.

<!-- column: 1 -->

<!-- pause -->

### Shell 🐚

Runs your commands and scripts.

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

The classic

<!-- column: 1 -->

### fish

The friendly one

<!-- column: 2 -->

### zsh ⭐

The balance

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

* Split panes and hotkey windows
* tmux sessions as native tabs
* Triggers: highlight `ERROR` in red

<!--
speaker_note: |
  iTerm2 has been the default "real terminal" on Mac for over a decade. Free, stable, packed with features.
  Profiles, shell integration to jump between commands, and inline images with imgcat.
-->

<!-- end_slide -->

Warp: the modern default
===

<!-- incremental_lists: true -->

* Output in **blocks** you can copy and share
* An input editor like a code editor
* Built-in AI agent

<!--
speaker_note: |
  Warp rethinks the terminal: every command and its output is a block.
  Workflows let the team save parameterized commands. It's written in Rust and rendered on the GPU.
  Since March 2025 it speaks the iTerm2 and Kitty image protocols, which is how you're seeing images right now.
-->

<!-- end_slide -->

Ghostty: fast and native
===

<!-- incremental_lists: true -->

* From Mitchell Hashimoto, written in Zig
* A **native** UI on each OS
* Full Kitty graphics since 1.4

<!--
speaker_note: |
  Built by HashiCorp's co-founder. Its goal is fast, feature rich and native, without choosing two of three.
  Zero config to start, one plain text file when you want more.
  Version 1.4 (October 2026) added the complete Kitty graphics protocol, animated images included.
-->

<!-- end_slide -->

Kitty: the power user's terminal
===

<!-- incremental_lists: true -->

* Driven by keyboard and config
* **Kittens**: `icat`, `diff`, `ssh`
* Created the Kitty graphics protocol

<!--
speaker_note: |
  Kitty is for people who want to control everything from a config file.
  Kittens are small built-in tools: icat shows images, diff shows side-by-side diffs, ssh brings your setup to remote machines.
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

A framework on top of zsh: **themes**, **plugins**, smarter completion and history.

<!-- pause -->

```bash
plugins=(git npm kubectl sudo z
  zsh-autosuggestions zsh-syntax-highlighting)
```

<!-- pause -->

**Let's see it live.** 🎬

<!--
speaker_note: |
  One install command, then everything is one list in .zshrc. The full list and install steps are in the README.
  Now switch to the demo terminal. Before the talk: run "bash demo/setup.sh" and "cd ~/ttm-demo".
-->

<!-- end_slide -->

Live · Autocomplete
===

```bash
cd dir⇥          # case-insensitive
cd Cats⇥         # matches the middle of a name
cd awes⇥⇥        # a menu, move with the arrows

npm run ⇥⇥       # every script in package.json
npm run build⇥⇥  # build, build:server, build:client
```

<!--
speaker_note: |
  In ~/ttm-demo:
  1. Type "cd dir" and Tab. It completes to Directory1, even though I typed lowercase.
  2. Type "cd Cats" and Tab. It completes to awesomeCats, from the middle of the name.
  3. Type "cd awes" and Tab twice. A menu opens with awesomeCats and awesomeStuff. Move with arrows, Enter to pick.
  4. "npm run" Tab Tab shows all the scripts. "npm run s" Tab Tab shows script1 to 3. "npm run build" Tab Tab shows the three builds.
-->

<!-- end_slide -->

Live · Aliases
===

<!-- column_layout: [1, 1] -->

<!-- column: 0 -->

### Move around

```bash
..   ...   -   2
l    ll
z awes
```

<!-- column: 1 -->

### git and npm

```bash
gst  gcb  gcmsg
ggp  ggl  glol
npmst  npmt
```

<!-- reset_layout -->

<!--
speaker_note: |
  Move around: cd into awesomeCats, then ".." goes up one, "..." goes up two. "-" goes back to the last folder, "2" to the one before.
  "l" is ls -lah, "ll" is ls -lh. "z awes" jumps to the folder I visit most that matches.
  git: "gst" is status. "gcb demo" creates a branch. "gcmsg 'message'" commits. "glol" shows the log as a graph, feature/cats is there.
  "ggp" and "ggl" push and pull the current branch. Don't run them here, there's no remote.
  npm: "npmst" runs npm start, "npmt" runs npm test.
  "als" lists every alias.
-->

<!-- end_slide -->

Live · The two must-haves
===

<!-- incremental_lists: true -->

* **zsh-autosuggestions**: grey ghost text, `→` accepts
* **zsh-syntax-highlighting**: `gti` red, `git` green
* **sudo**: `Esc` `Esc`

<!--
speaker_note: |
  1. Start typing "npm r". The rest of my last npm command appears in grey. Press right arrow to accept it.
  2. Type "gti" slowly: it's red, it doesn't exist. Fix it to "git": it turns green. All before I press Enter.
  3. Run "cat /etc/sudoers", it fails. Press Esc twice: sudo appears at the front. Don't run it, press ctrl-c.
  The first two plugins aren't built in. You clone them once, the README has the commands.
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

Nerd Fonts
===

<!-- incremental_lists: true -->

* Your coding font, plus **10,000+ icons**
* Git, folders, languages, Kubernetes
* No Nerd Font? Your prompt shows ☐ boxes

<!--
speaker_note: |
  All those icons in the prompt come from the font, not from zsh.
  Nerd Fonts takes popular coding fonts and patches in icon sets: Font Awesome, Devicons, Octicons, Material Design and the Powerline symbols.
  Powerlevel10k needs one, and so do tools like eza with --icons. Without it you get empty boxes.
  There are dozens of patched fonts on nerdfonts.com. Pick the one you like to read code in.
-->

<!-- end_slide -->

My pick: Fira Code
===

<!-- incremental_lists: true -->

* **Ligatures**: `=>` `!=` `===` become one symbol
* Comes as a Nerd Font: **FiraCode Nerd Font**
* Free and open source

<!--
speaker_note: |
  My recommendation is Fira Code. It's easy to read and it has programming ligatures: two or three characters drawn as one symbol.
  The Nerd Font version is called FiraCode Nerd Font, so you get the ligatures and the icons in one font.
  It's the font this whole talk is set in. Powerlevel10k's own pick is MesloLGS NF, but any Nerd Font works: run p10k configure after you switch.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

![image:width:100%](images/fira-code.png)

<!--
speaker_note: |
  Same characters, top and bottom. The only difference is that ligatures are on in the bottom one.
  Ghostty and Kitty show them by default. In Warp it's a setting, "Show ligatures in terminal". In iTerm2 it's "Ligatures" in the profile's Text tab.
  If you hate them, turn them off. The font still looks good.
-->

<!-- end_slide -->

Why Powerlevel10k
===

<!-- incremental_lists: true -->

* **Instant prompt**: usable before plugins load
* **`p10k configure`**: a wizard builds it for you
* **Show on command**: the cluster appears when you type `kubectl`

<!-- pause -->

> Feature-complete, "very limited support". Starship is the active alternative.

<!--
speaker_note: |
  In the previous version of this talk I used Starship. I moved to Powerlevel10k for instant prompt and the wizard.
  Transient prompt shrinks old prompts so history stays clean, and it's fast even in huge repos.
  Be aware the README says it has very limited support now: no new features, most bugs won't be fixed.
  For me it's done, stable software. If you want something actively developed, Starship is still a good pick.
-->

<!-- end_slide -->

Make the prompt work for you
===

```bash +line_numbers {1-4|6-7}
# ~/.p10k.zsh
typeset -g POWERLEVEL9K_RIGHT_PROMPT_ELEMENTS=(
  status command_execution_time
  node_version pyenv virtualenv kubecontext)

# Show the cluster only when it matters
typeset -g POWERLEVEL9K_KUBECONTEXT_SHOW_ON_COMMAND='kubectl|helm|k9s'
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

Watch the cluster live. Act with single keys.

![image:width:80%](images/k9s.png)

<!--
speaker_note: |
  k9s is like htop for Kubernetes. It refreshes live, so a crashing pod jumps out at you.
  "k9s -n payments" starts in a namespace, "k9s --context prod" picks a cluster.
-->

<!-- end_slide -->

k9s cheat sheet
===

| Key | What it does |
|---|---|
| `:pods` `:deploy` | Jump to a resource |
| `:ctx` `:ns` | Switch cluster or namespace |
| `/text` | Filter |
| `l` `s` `d` | Logs, shell, describe |
| `:xray deploy` | Everything a deployment owns |

<!--
speaker_note: |
  Nearly everything is one key. Press question mark any time to see them all.
  y shows YAML, shift-f port forwards, ctrl-d deletes, so check where you are first.
  That's why the Powerlevel10k kubecontext segment matters. ":pulses" gives a live dashboard.
-->

<!-- end_slide -->

Make k9s yours
===

<!-- incremental_lists: true -->

* **Skins**: red for prod
* **Aliases**: `:dp` for deployments
* **Plugins**: a key for any shell command

<!--
speaker_note: |
  A red skin for production is the single best k9s setting. You will never confuse prod and staging again.
  Hotkeys give one key to your favorite views. "k9s info" shows where all these files live.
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

The classic

```bash
pyenv local 3.12
```

<!-- column: 1 -->

### uv

The fast one

```bash
uv python pin 3.12
```

<!-- column: 2 -->

### mise

All languages

```bash
mise use python@3.12
```

<!-- reset_layout -->

<!-- pause -->

The version follows you into the folder.

<!--
speaker_note: |
  pyenv puts shims on your PATH and picks the version per folder.
  uv, from Astral, installs Python in seconds and also handles virtual environments and packages.
  mise does the same idea for Python, Node, Go and more, so it can replace nvm and pyenv together.
  All three write a file into the project, .python-version or mise.toml.
  Powerlevel10k's pyenv and virtualenv segments show you which one is active.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

06 · Bonus round
===

<!-- end_slide -->

Modern replacements for old commands
===

| Old | New |
|---|---|
| `cat` | `bat` |
| `ls` | `eza` |
| `cd` | `zoxide` |
| `grep` | `rg` |
| `ctrl-r` | `fzf` |

<!--
speaker_note: |
  bat adds syntax highlighting, eza adds colors, icons and git status, zoxide jumps by part of a name,
  ripgrep is much faster and respects .gitignore, fzf fuzzy-searches your history.
  Drop-in upgrades: install them, alias the old names, done.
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

<!-- end_slide -->
```

<!--
speaker_note: |
  Every slide you saw is one Markdown file. Images, columns, code highlighting and speaker notes, all in the terminal.
  My speaker notes are running in a second terminal right now.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

Everything is in the README
===

Every tool, every install step, and this deck:

**github.com/OmriBarZik/Terminal-To-The-Max**

<!--
speaker_note: |
  Terminals, Oh My Zsh and the plugins, Powerlevel10k and the font, k9s, pyenv, uv, mise and the modern CLI tools. All in one README.
  If you want to run this deck yourself, the link at the bottom of the README explains how.
-->

<!-- end_slide -->

<!-- jump_to_middle -->

One more thing 🦜
===

```bash
curl parrot.live
curl ascii.live/donut
curl ascii.live/nyan
curl ascii.live/matrix
```

Try it after the talk.

<!--
speaker_note: |
  The dancing parrot from the original talk. Don't run it now, or we'll be here all night. ctrl-c stops the party.
  ascii.live is the follow-up from the same author: over 90 curl animations in one place.
  Swap the name at the end: donut, nyan, matrix, dino, rocket. And yes, "rick" does exactly what you think.
-->

<!-- end_slide -->

<!-- no_footer -->
<!-- jump_to_middle -->

![image:width:100%](images/questions.png)

<!--
speaker_note: |
  Thank you! Questions?
-->
