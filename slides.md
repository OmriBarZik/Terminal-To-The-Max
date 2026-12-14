---
theme: default
title: Terminal To The Max
info: Terminals, plugins, Powerlevel10k, k9s and Python versions, by Omri Bar-Zik
author: Omri Bar-Zik
colorSchema: dark
fonts:
  sans: Inter
  mono: Fira Code
transition: fade
mdc: true
layout: image
image: /images/title.png
backgroundSize: contain
---

<!--
Hi everyone, I'm Omri Bar-Zik, a senior frontend developer at Gong.
Today I'll show you how to make your terminal faster, smarter and a lot nicer to look at.
And there's a real terminal inside these slides, so the demo happens right here.
-->

---

# What's in it for me?

<div class="tiles">
  <Tile v-click label="Terminals"><mdi-monitor /></Tile>
  <Tile v-click label="Oh My Zsh"><devicon-ohmyzsh /></Tile>
  <Tile v-click label="Powerlevel10k"><mdi-lightning-bolt /></Tile>
  <Tile v-click label="k9s"><mdi-dog-side /></Tile>
  <Tile v-click label="Python"><logos-python /></Tile>
  <Tile v-click label="Bonus"><mdi-gift /></Tile>
</div>

<!--
Six stops: four terminals, Oh My Zsh with a live demo, Powerlevel10k, k9s, Python versions, and a bonus.
You don't need to write anything down. Every install step is in the README of the repo, link at the end.
-->

---

# Terminal vs. shell

<div class="tiles cols-2">
  <Tile label="Terminal" sub="the screen"><mdi-monitor /></Tile>
  <Tile v-click label="Shell" sub="the brain"><mdi-brain /></Tile>
</div>

<!--
There are many kinds of terminals: the font, the novel, five songs, and of course the movie "The Terminal".
Today we mean the computer terminal: a program that opens a window and lets you talk to the shell.
It draws the window: text, colors, fonts, images.
A shell exposes the operating system's services: start programs, read and write files, anything, if you know the commands.
The terminal is the screen. The shell is the brain.
-->

---

# So many shells

<div class="tiles">
  <Tile label="bash" sub="the classic"><logos-bash-icon /></Tile>
  <Tile label="fish" sub="the friendly one"><devicon-fish /></Tile>
  <Tile v-click label="zsh ⭐" sub="the balance"><logos-zsh /></Tile>
</div>

<!--
Bash is the best known, and the default on many Linux machines and CI.
Fish is cool and has excellent features, but poor compatibility with bash scripts.
Zsh is the default on Macs, with a good balance of features and compatibility. That's the one we take to the max today.
-->

---
layout: section
---

# 01 · The terminals

---
layout: image
image: /images/terminals.png
backgroundSize: contain
---

<!--
Four terminals I want to show you. They all run zsh, and everything in this talk works in all of them.
The difference is what the terminal itself gives you on top.
-->

---

# <simple-icons-iterm2 class="title-icon" /> iTerm2

<div class="tiles">
  <Tile v-click label="Split panes"><mdi-view-split-vertical /></Tile>
  <Tile v-click label="tmux as tabs"><mdi-tab /></Tile>
  <Tile v-click label="Triggers"><mdi-alert /></Tile>
</div>

<!--
iTerm2 has been the default "real terminal" on Mac for over a decade. Free, stable, packed with features.
Split panes and a hotkey window. tmux sessions show up as native tabs.
Triggers: for example, highlight every ERROR in red.
Profiles, shell integration to jump between commands, and inline images with imgcat.
-->

---

# <simple-icons-warp class="title-icon" /> Warp

<div class="tiles">
  <Tile v-click label="Blocks"><mdi-view-agenda /></Tile>
  <Tile v-click label="Editor input"><mdi-keyboard /></Tile>
  <Tile v-click label="AI agent"><mdi-robot /></Tile>
</div>

<!--
Warp rethinks the terminal: every command and its output is a block you can copy and share.
The input line works like a code editor. And there's a built-in AI agent.
Workflows let the team save parameterized commands. It's written in Rust and rendered on the GPU.
Since March 2025 it speaks the iTerm2 and Kitty image protocols.
-->

---

# <simple-icons-ghostty class="title-icon" /> Ghostty

<div class="tiles">
  <Tile v-click label="Fast" sub="written in Zig"><mdi-lightning-bolt /></Tile>
  <Tile v-click label="Native UI"><mdi-apple /></Tile>
  <Tile v-click label="Kitty graphics"><mdi-image-multiple /></Tile>
</div>

<!--
Built by Mitchell Hashimoto, HashiCorp's co-founder, in Zig. Its goal is fast, feature rich and native, without choosing two of three.
A native UI on each OS. Zero config to start, one plain text file when you want more.
Version 1.4 (October 2026) added the complete Kitty graphics protocol, animated images included.
-->

---

# <simple-icons-kitty class="title-icon" /> Kitty

<div class="tiles">
  <Tile v-click label="Keyboard first"><mdi-keyboard-settings /></Tile>
  <Tile v-click label="Kittens" sub="icat · diff · ssh"><mdi-cat /></Tile>
  <Tile v-click label="Image protocol"><mdi-image /></Tile>
</div>

<!--
Kitty is for people who want to control everything from a config file and the keyboard.
Kittens are small built-in tools: icat shows images, diff shows side-by-side diffs, ssh brings your setup to remote machines.
Its image protocol became the standard others implement: Ghostty, Warp and iTerm2 all speak it.
-->

---
layout: image
image: /images/image-protocols.png
backgroundSize: contain
---

<!--
Terminals can draw real images, not only text. They do it with an image protocol.
There are three main ones: iTerm2's inline images, the Kitty graphics protocol, and the old sixel.
Which one works depends on your terminal. Try "kitten icat" in Kitty or Ghostty, or "imgcat" in iTerm2.
-->

---
layout: section
---

# 02 · Oh My Zsh

---

# <devicon-ohmyzsh class="title-icon" /> Oh My Zsh

<div class="tiles cols-4">
  <Tile label="git"><logos-git-icon /></Tile>
  <Tile label="npm"><logos-npm-icon /></Tile>
  <Tile label="kubectl"><logos-kubernetes /></Tile>
  <Tile label="sudo"><mdi-shield-star /></Tile>
  <Tile v-click label="z"><mdi-folder-arrow-right /></Tile>
  <Tile v-click label="autosuggestions"><mdi-auto-fix /></Tile>
  <Tile v-click label="syntax highlighting"><mdi-palette /></Tile>
  <Tile v-click label="Live!"><mdi-movie-open /></Tile>
</div>

<!--
Oh My Zsh is a framework on top of zsh: themes, plugins, smarter completion and history.
One install command, then everything is one plugins list in .zshrc. The full list and install steps are in the README.
The next slides have a real terminal in them. Before the talk: run "bash demo/setup.sh" once.
If the terminal doesn't start, each live slide has a small "backup" link in the corner.
-->

---

# Live · Autocomplete

<div class="cue">

`cd dir⇥` · `cd Cats⇥` · `cd awes⇥⇥` · `npm run ⇥⇥`

</div>

<Terminal />

<Link to="backup-autocomplete" class="backup-link">backup ↪</Link>

<!--
Click into the terminal to type, click outside it to move between slides again.
1. Type "cd dir" and Tab. It completes to Directory1, even though I typed lowercase.
2. Type "cd Cats" and Tab. It completes to awesomeCats, from the middle of the name.
3. Type "cd awes" and Tab twice. A menu opens with awesomeCats and awesomeStuff. Move with arrows, Enter to pick.
4. "npm run" Tab Tab shows all the scripts. "npm run s" Tab Tab shows script1 to 3. "npm run build" Tab Tab shows the three builds.
-->

---

# Live · Aliases

<div class="cue">

`..` `...` `-` `z awes` · `gst` `gcb` `glol` · `npmst`

</div>

<Terminal />

<Link to="backup-aliases" class="backup-link">backup ↪</Link>

<!--
Same shell as the last slide, so it's still where I left it.
Move around: cd into awesomeCats, then ".." goes up one, "..." goes up two. "-" goes back to the last folder, "2" to the one before.
"l" is ls -lah, "ll" is ls -lh. "z awes" jumps to the folder I visit most that matches.
git: "gst" is status. "gcb demo" creates a branch. "gcmsg 'message'" commits. "glol" shows the log as a graph, feature/cats is there.
"ggp" and "ggl" push and pull the current branch. Don't run them here, there's no remote.
npm: "npmst" runs npm start, "npmt" runs npm test.
"als" lists every alias.
-->

---

# Live · The two must-haves

<div class="tiles cols-2 compact">
  <Tile label="autosuggestions" sub="→ accepts"><mdi-auto-fix /></Tile>
  <Tile label="syntax highlighting" sub="gti ✗   git ✓"><mdi-palette /></Tile>
</div>

<Terminal height="250px" />

<Link to="backup-must-haves" class="backup-link">backup ↪</Link>

<!--
1. Start typing "npm r". The rest of my last npm command appears in grey. Press right arrow to accept it.
2. Type "gti" slowly: it's red, it doesn't exist. Fix it to "git": it turns green. All before I press Enter.
3. Bonus, the sudo plugin: run "cat /etc/sudoers", it fails. Press Esc twice: sudo appears at the front. Don't run it, press ctrl-c.
The first two plugins aren't built in. You clone them once, the README has the commands.
-->

---
layout: section
---

# 03 · Powerlevel10k

---
layout: image
image: /images/prompt-before-after.png
backgroundSize: contain
---

<!--
Same shell, same machine. The difference is the prompt.
Folder, git branch and status, last command's result and time, Node and Python versions, and which Kubernetes cluster I'm on.
-->

---

# Nerd Fonts

<div class="tiles">
  <Tile v-click label="Your coding font"><mdi-format-font /></Tile>
  <Tile v-click label="+10,000 icons"><mdi-emoticon-cool /></Tile>
  <Tile v-click label="No Nerd Font?" sub="☐ ☐ ☐"><mdi-checkbox-blank-outline /></Tile>
</div>

<!--
All those icons in the prompt come from the font, not from zsh.
Nerd Fonts takes popular coding fonts and patches in icon sets: Font Awesome, Devicons, Octicons, Material Design and the Powerline symbols.
Git, folders, languages, Kubernetes, all icons.
Powerlevel10k needs one, and so do tools like eza with --icons. Without it you get empty boxes.
There are dozens of patched fonts on nerdfonts.com. Pick the one you like to read code in.
-->

---
layout: image
image: /images/fira-code.png
backgroundSize: contain
---

<!--
My pick is Fira Code. Easy to read, free, and it has programming ligatures: two or three characters drawn as one symbol.
Same characters, top and bottom. The only difference is that ligatures are on in the bottom one.
The Nerd Font version is called FiraCode Nerd Font, so you get the ligatures and the icons in one font. It's the font this whole talk is set in.
Ghostty and Kitty show ligatures by default. In Warp it's a setting, "Show ligatures in terminal". In iTerm2 it's "Ligatures" in the profile's Text tab.
Powerlevel10k's own pick is MesloLGS NF, but any Nerd Font works: run p10k configure after you switch.
-->

---

# Why Powerlevel10k

<div class="tiles">
  <Tile v-click label="Instant prompt"><mdi-lightning-bolt /></Tile>
  <Tile v-click label="Setup wizard" sub="p10k configure"><mdi-magic-staff /></Tile>
  <Tile v-click label="Context on demand"><logos-kubernetes /></Tile>
</div>

<!--
In the previous version of this talk I used Starship. I moved to Powerlevel10k for instant prompt and the wizard.
Instant prompt: the prompt is usable before your plugins finish loading.
p10k configure: a wizard asks you questions and builds the prompt for you.
Show on command: the Kubernetes cluster appears only when you start typing kubectl.
Be aware the README says it has very limited support now: no new features, most bugs won't be fixed.
For me it's done, stable software. If you want something actively developed, Starship is still a good pick.
-->

---

# Live · The prompt

<div class="cue">

`git checkout feature/cats` · `sleep 3` · `false` · `kubectl ` (no Enter)

</div>

<Terminal />

<Link to="backup-prompt" class="backup-link">backup ↪</Link>

<!--
Show what the prompt tells you, one thing at a time. Same shell, still in ~/ttm-demo.
1. In the repo: the git branch and status appear.
2. Switch branch: the prompt follows.
3. "sleep 3": the right side shows how long it took.
4. "false": the status turns red with the exit code.
5. Type "kubectl " and stop: the cluster name appears on the right. Delete the line, it disappears.
-->

---
layout: section
---

# 04 · k9s

---

# <mdi-dog-side class="title-icon" /> k9s

<img src="/images/k9s.png" class="mt-4 mx-auto w-4/5 rounded-lg" />

<!--
k9s is like htop for Kubernetes. Watch the cluster live, act with single keys.
It refreshes live, so a crashing pod jumps out at you.
"k9s -n payments" starts in a namespace, "k9s --context prod" picks a cluster.
-->

---

# k9s in a few keys

<div class="tiles">
  <Tile label="Jump" sub=":pods :deploy"><mdi-cube-outline /></Tile>
  <Tile label="Switch" sub=":ctx :ns"><mdi-swap-horizontal /></Tile>
  <Tile label="Filter" sub="/text"><mdi-filter /></Tile>
  <Tile label="Logs · shell · describe" sub="l s d"><mdi-text-box-search /></Tile>
  <Tile label="X-ray" sub=":xray deploy"><mdi-file-tree /></Tile>
  <Tile label="All keys" sub="?"><mdi-help-circle /></Tile>
</div>

<!--
Nearly everything is one key. Press question mark any time to see them all.
y shows YAML, shift-f port forwards, ctrl-d deletes, so check where you are first.
That's why the Powerlevel10k kubecontext segment matters. ":pulses" gives a live dashboard.
-->

---

# Make k9s yours

<div class="tiles">
  <Tile v-click label="Skins" sub="red for prod"><mdi-palette /></Tile>
  <Tile v-click label="Aliases" sub=":dp"><mdi-tag-multiple /></Tile>
  <Tile v-click label="Plugins" sub="a key for any command"><mdi-puzzle /></Tile>
</div>

<!--
A red skin for production is the single best k9s setting. You will never confuse prod and staging again.
Aliases: ":dp" for deployments. Plugins bind a key to any shell command.
Hotkeys give one key to your favorite views. "k9s info" shows where all these files live.
-->

---
layout: section
---

# 05 · Python versions

---
layout: image
image: /images/python-versions.png
backgroundSize: contain
---

<!--
Ask a Mac "which python" and you might get the system one, Homebrew's, or something else.
One project needs 3.11, another 3.13. We need a version manager.
-->

---

# Three ways to pick a Python

<div class="tiles">
  <Tile v-click label="pyenv" sub="pyenv local 3.12"><logos-python /></Tile>
  <Tile v-click label="uv" sub="uv python pin 3.12"><logos-uv /></Tile>
  <Tile v-click label="mise" sub="mise use python@3.12"><mdi-tools /></Tile>
</div>

<!--
pyenv puts shims on your PATH and picks the version per folder. The classic.
uv, from Astral, installs Python in seconds and also handles virtual environments and packages. The fast one.
mise does the same idea for Python, Node, Go and more, so it can replace nvm and pyenv together.
All three write a file into the project, .python-version or mise.toml. The version follows you into the folder.
Powerlevel10k's pyenv and virtualenv segments show you which one is active.
-->

---

# Live · Python versions

<div class="cue">

`which python` · `uv python list` · `uv python pin 3.12` · `python --version`

</div>

<Terminal />

<Link to="backup-python" class="backup-link">backup ↪</Link>

<!--
1. "which python": which one am I even running?
2. "uv python list": every Python on this machine, and the ones uv can install.
3. "uv python pin 3.12": writes .python-version in this folder.
4. Look at the prompt: the Python version changed. "python --version" agrees.
Needs uv installed (README). If it isn't, use pyenv: "pyenv versions", "pyenv local 3.12".
-->

---
layout: section
---

# 06 · Bonus round

---

# Modern replacements

<div class="swap">
  <span class="old">cat</span><mdi-arrow-right-bold class="arrow" /><span class="new">bat</span>
  <span class="old">ls</span><mdi-arrow-right-bold class="arrow" /><span class="new">eza</span>
  <span class="old">cd</span><mdi-arrow-right-bold class="arrow" /><span class="new">zoxide</span>
  <span class="old">grep</span><mdi-arrow-right-bold class="arrow" /><span class="new">rg</span>
  <span class="old">ctrl-r</span><mdi-arrow-right-bold class="arrow" /><span class="new">fzf</span>
</div>

<!--
bat adds syntax highlighting, eza adds colors, icons and git status, zoxide jumps by part of a name,
ripgrep is much faster and respects .gitignore, fzf fuzzy-searches your history.
Drop-in upgrades: install them, alias the old names, done.
-->

---

# This talk is Markdown

<div class="tiles">
  <Tile label="Markdown"><logos-markdown /></Tile>
  <Tile label="Slidev"><logos-slidev /></Tile>
  <Tile label="A real terminal"><mdi-console /></Tile>
</div>

<!--
Every slide you saw is one Markdown file, built with Slidev.
The terminal is a small Vue component connected to my own shell.
It only works when I run the deck on my laptop. The public site shows a note instead.
My speaker notes are in Slidev's presenter view on my screen.
-->

---
layout: center
---

<div class="text-center">
  <mdi-github class="hero" />
  <h1>Everything is in the README</h1>
  <div class="text-2xl mt-4"><b>github.com/OmriBarZik/Terminal-To-The-Max</b></div>
</div>

<!--
Terminals, Oh My Zsh and the plugins, Powerlevel10k and the font, k9s, pyenv, uv, mise and the modern CLI tools. All in one README.
If you want to run this deck yourself, the link at the bottom of the README explains how.
-->

---

# One more thing 🦜

<div class="cue">

`curl parrot.live` · `curl ascii.live/donut` · `curl ascii.live/nyan` · `curl ascii.live/matrix`

</div>

<Terminal id="bonus" cwd="~" />

<!--
The dancing parrot from the original talk. ctrl-c stops the party.
ascii.live is the follow-up from the same author: over 90 curl animations in one place.
Swap the name at the end: donut, nyan, matrix, dino, rocket. And yes, "rick" does exactly what you think.
-->

---
layout: image
image: /images/questions.png
backgroundSize: contain
---

<!--
Thank you! Questions?
-->

---
layout: section
routeAlias: backup
---

# Backup

If the live terminal doesn't work

<!--
Everything after this slide is only for when the live demo fails. Each live slide links here with "backup" in its corner.
-->

---
routeAlias: backup-autocomplete
---

# Backup · Autocomplete

<BackLink />

```bash {1|2|3-5|6-8}
$ cd dir⇥            →  cd Directory1/
$ cd Cats⇥           →  cd awesomeCats/
$ cd awes⇥⇥
awesomeCats/   awesomeStuff/
                     ↑ ↓ to move, Enter to pick
$ npm run ⇥⇥
build  build:client  build:server  script1  script2  script3  start  test
$ npm run build⇥⇥   →  build  build:client  build:server
```

<Link to="backup-aliases" class="backup-link">next backup ↪</Link>

<!--
Case-insensitive: "dir" finds Directory1.
Matches from the middle of the name: "Cats" finds awesomeCats.
Two Tabs open a menu you move through with the arrows.
npm run Tab Tab lists the scripts from package.json.
-->

---
routeAlias: backup-aliases
---

# Backup · Aliases

<BackLink />

```bash {1-4|6-10|12-13}
..        # cd ..
...       # cd ../..
-         # cd to the last folder
z awes    # jump to the folder you use most that matches

gst       # git status
gcb demo  # git checkout -b demo
gcmsg 'm' # git commit -m 'm'
glol      # git log --graph --oneline
ggp ggl   # push / pull the current branch

npmst     # npm start
npmt      # npm test
```

<Link to="backup-must-haves" class="backup-link">next backup ↪</Link>

<!--
"als" lists every alias you have.
-->

---
routeAlias: backup-must-haves
---

# Backup · The two must-haves

<BackLink />

```bash {1-3|5-7|9-12}
# zsh-autosuggestions: grey text from your history
$ npm r█un build:client
#      → right arrow accepts it

# zsh-syntax-highlighting: before you press Enter
$ gti status     # red: no such command
$ git status     # green

# sudo: press Esc twice
$ cat /etc/sudoers
cat: /etc/sudoers: Permission denied
$ sudo cat /etc/sudoers
```

<Link to="backup-zshrc" class="backup-link">next backup ↪</Link>

---
routeAlias: backup-zshrc
---

# Backup · Install the plugins

<BackLink />

```bash {1-4|6-10}
git clone https://github.com/zsh-users/zsh-autosuggestions \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-autosuggestions
git clone https://github.com/zsh-users/zsh-syntax-highlighting \
  ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting

# ~/.zshrc
plugins=(git npm kubectl sudo z
  zsh-autosuggestions
  zsh-syntax-highlighting)   # keep it last
source $ZSH/oh-my-zsh.sh
```

<!--
zsh-syntax-highlighting should be the last plugin in the list.
-->

---
routeAlias: backup-prompt
---

# Backup · The prompt config

<BackLink />

```bash {1-4|6-7} {lines:true}
# ~/.p10k.zsh
typeset -g POWERLEVEL9K_RIGHT_PROMPT_ELEMENTS=(
  status command_execution_time
  node_version pyenv virtualenv kubecontext)

# Show the cluster only when it matters
typeset -g POWERLEVEL9K_KUBECONTEXT_SHOW_ON_COMMAND='kubectl|helm|k9s'
```

<Link to="backup-python" class="backup-link">next backup ↪</Link>

<!--
The wizard writes everything to ~/.p10k.zsh. You can edit it by hand.
My favorite: the Kubernetes context appears only when you're about to run kubectl, helm or k9s.
So you always know which cluster you're about to touch, without the noise the rest of the time.
The prompt image earlier in the deck shows what it looks like.
-->

---
routeAlias: backup-python
---

# Backup · Python versions

<BackLink />

```bash {1-2|4|5-6}
$ which python        # which one am I running?
$ uv python list      # every Python here, and the ones uv can install

$ uv python pin 3.12  # writes .python-version in this folder
$ python --version
Python 3.12.x
```

<!--
The folder decides the version. pyenv: "pyenv versions", "pyenv local 3.12". mise: "mise use python@3.12".
-->
