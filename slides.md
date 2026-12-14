---
theme: default
title: Terminal To The Max
info: Terminals, Oh My Zsh, Powerlevel10k and fixing a slow terminal, by Omri Bar-Zik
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

<div class="tiles cols-4">
  <Tile v-click label="Terminal"><mdi-monitor /></Tile>
  <Tile v-click label="Oh My Zsh"><devicon-ohmyzsh /></Tile>
  <Tile v-click label="Powerlevel10k"><mdi-lightning-bolt /></Tile>
  <Tile v-click label="Slow terminal?"><mdi-speedometer-slow /></Tile>
</div>

<div class="parrot-hint">🦜<sup>*</sup></div>

<!--
Four parts: what a terminal is, Oh My Zsh with a live demo, Powerlevel10k, and what to do when your terminal gets slow.
The little parrot in the corner? That's a surprise for the end. Don't ask.
You don't need to write anything down. Every install step is in the README of the repo, link at the end.
-->

---
layout: section
---

# 01 · What's a terminal?

---

# Terminal vs. shell

<div class="tiles cols-2">
  <Tile label="Terminal" sub="the screen"><mdi-monitor /></Tile>
  <Tile v-click label="Shell" sub="the brain"><mdi-brain /></Tile>
</div>

<!--
There are many kinds of terminals: the font, the novel, five songs, and of course the movie "The Terminal".
Today we mean the computer terminal: a program that opens a window and lets you talk to the shell.
It draws the window: text, colors, fonts, images. iTerm2, Warp, Ghostty, Kitty, the README lists them.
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

# 02 · Oh My Zsh

---
layout: center
---

<div class="text-center">
  <devicon-ohmyzsh class="hero-logo" />

```bash
sh -c "$(curl -fsSL https://install.ohmyz.sh)"
```

</div>

<!--
Oh My Zsh is a framework on top of zsh: a community project that manages your zsh configuration.
One install command. It gives you smarter completion and history out of the box, and two ecosystems: plugins and themes.
The install command is also in the README.
-->

---
class: code-slide
---

# Plugins

<div class="big-number">300+</div>

```bash
plugins=(git npm kubectl sudo z)
```

<!--
Oh My Zsh ships with more than 300 plugins. You turn one on by adding its name to one list in .zshrc.
git gives you aliases like gst and gco, npm and kubectl give completion and aliases, sudo adds sudo with Esc Esc, z jumps to folders you use.
And there are community plugins outside the box, like zsh-autosuggestions and zsh-syntax-highlighting. You clone them once, the README has the commands.
-->

---
class: code-slide
---

# Themes

<div class="big-number">140+</div>

```bash
ZSH_THEME="agnoster"
```

<!--
The other ecosystem: themes. More than 140 come built in, and you pick one with a single line in .zshrc.
A theme decides what your prompt shows and how it looks.
And there are community themes too. We'll get to my favorite, Powerlevel10k, in part three.
Now let's see the plugins live.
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
Then show a suffix alias: "alias -s json=code", then type "package.json" and Enter. It opens in VS Code.
And a global alias: "alias -g G='| grep'", then "ls G Dir". The backups have both.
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
These two plugins are community plugins, not built in. The README has the two clone commands.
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
Same shell, same machine. The difference is the prompt, and it's a theme: Powerlevel10k.
Folder, git branch and status, last command's result and time, Node and Python versions, and which Kubernetes cluster I'm on.
-->

---
class: code-slide
---

# Step 1 · A Nerd Font

```bash
brew install --cask font-fira-code-nerd-font
```

<!--
All those icons in the prompt come from the font, not from zsh.
Nerd Fonts takes popular coding fonts and patches in more than 10,000 icons: git, folders, languages, Kubernetes.
Without one your prompt shows empty boxes. Then set it as your terminal's font.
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
-->

---
class: code-slide
---

# Step 2 · The theme

```bash
ZSH_THEME="powerlevel10k/powerlevel10k"
p10k configure
```

<!--
After cloning Powerlevel10k into the custom themes folder (README), it's one line in .zshrc.
Then "p10k configure": a wizard asks you questions and builds the prompt for you. It writes everything to ~/.p10k.zsh.
Instant prompt: the prompt is usable before your plugins finish loading. Remember that one for part four.
Be aware the README says it has very limited support now: no new features, most bugs won't be fixed.
For me it's done, stable software. If you want something actively developed, Starship is a good pick.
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

# 04 · Why is my terminal slow?

---
class: code-slide
---

# Measure it

```bash
time zsh -i -c exit
```

<!--
For everyone who already has Oh My Zsh and a theme, and now waits for every new tab.
This starts an interactive zsh, which loads your whole .zshrc, and exits right away. "time" tells you how long that took.
Run it a few times, the first run is often slower. Under about a tenth of a second feels instant. A second or more, let's dig.
-->

---
class: code-slide
---

# Find the culprit

```bash
zmodload zsh/zprof   # first line of ~/.zshrc
zprof                # last line of ~/.zshrc
```

<!--
zprof is zsh's built-in profiler. Load it at the very top of .zshrc and call it at the very bottom.
Open a new tab and it prints a table: every function that ran during startup, how many times, and how much time it took.
The top rows are your culprits. Remove the two lines when you're done.
-->

---

# The usual suspects

<div class="tiles">
  <Tile v-click label="nvm" sub="loads Node on every tab"><logos-nodejs-icon /></Tile>
  <Tile v-click label="compinit" sub="rebuilds completions"><mdi-format-list-checks /></Tile>
  <Tile v-click label="Too many plugins" sub="each one costs time"><mdi-puzzle /></Tile>
</div>

<!--
nvm: its setup script finds and loads a Node version every time a shell starts. Often the single biggest cost.
compinit: the completion system. It scans and checks every completion file. Called twice, or with a broken cache, it gets slow.
Plugins: every plugin is code that runs on startup. Ten you never use still cost you on every tab.
-->

---
class: code-slide
---

# Fix it

```bash
zstyle ':omz:plugins:nvm' lazy yes
typeset -g POWERLEVEL9K_INSTANT_PROMPT=quiet
```

<!--
Lazy loading: Oh My Zsh's nvm plugin can wait until you actually type node, npm or nvm. Put the zstyle line before Oh My Zsh loads, and use the nvm plugin instead of nvm's own script.
Instant prompt: Powerlevel10k draws the prompt right away and loads everything else behind it. p10k configure turns it on, this is the line in ~/.p10k.zsh.
And remove plugins you don't use. Then measure again.
-->

---

# Live · Measure it

<div class="cue">

`time zsh -i -c exit` · `exec zsh`

</div>

<Terminal />

<Link to="backup-slow" class="backup-link">backup ↪</Link>

<!--
1. "time zsh -i -c exit": how long my shell takes to start.
2. Compare with a machine that loads nvm the slow way, if I have the number from before.
3. "exec zsh" restarts the shell in place, you see the instant prompt.
-->

---
layout: center
---

<div class="text-center">
  <div class="hero-emoji">🦜</div>
  <h1>Bonus</h1>
</div>

<!--
Remember the parrot from the start? Here's the surprise.
First, a few tools that live inside the terminal. Not the shell, not the terminal app. Just great commands.
-->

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

# <mdi-dog-side class="title-icon" /> k9s

<img src="/images/k9s.png" class="mt-4 mx-auto w-4/5 rounded-lg" />

<!--
k9s is like htop for Kubernetes. Watch the cluster live, act with single keys.
":pods" jumps to pods, "/" filters, "l" shows logs, "s" opens a shell, "?" shows every key.
A red skin for production is the single best k9s setting.
-->

---
class: code-slide
---

# <logos-uv class="title-icon" /> uv

```bash
uv python pin 3.12
```

<!--
One project needs Python 3.11, another 3.13. uv, from Astral, installs Python in seconds and pins the version per folder.
This writes .python-version, and the version follows you into the folder. pyenv and mise do the same, they're in the README.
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
Terminals, Oh My Zsh and the plugins, Powerlevel10k and the font, the slow-terminal fixes, and the bonus tools. All in one README.
If you want to run this deck yourself, the link at the bottom of the README explains how.
-->

---

# One more thing 🦜

<div class="cue">

`curl parrot.live` · `curl ascii.live/donut` · `curl ascii.live/nyan`

</div>

<Terminal id="bonus" cwd="~" />

<!--
The dancing parrot from the original talk. ctrl-c stops the party.
ascii.live is the follow-up from the same author: over 90 curl animations in one place.
Swap the name at the end: donut, nyan, matrix, dino, rocket. And yes, "rick" does exactly what you think.
If there's no internet, just tell them the parrot is shy.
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

<Link to="backup-suffix" class="backup-link">next backup ↪</Link>

---
routeAlias: backup-suffix
class: code-slide
---

# Backup · Suffix aliases

<BackLink />

```bash
alias -s json=code
package.json        # opens in VS Code
```

<Link to="backup-global" class="backup-link">next backup ↪</Link>

<!--
A suffix alias ties a file extension to a program. Type just the file name and press Enter, zsh opens it with that program.
Works for any extension: alias -s md=code, alias -s log=less.
Needs the "code" command on your PATH (VS Code: Shell Command: Install 'code' command in PATH).
-->

---
routeAlias: backup-global
class: code-slide
---

# Backup · Global aliases

<BackLink />

```bash
alias -g G='| grep'
ls G cats           # ls | grep cats
```

<Link to="backup-zshrc" class="backup-link">next backup ↪</Link>

<!--
A normal alias only works as the first word of a command. A global alias works anywhere on the line.
G expands to "| grep", so "ls G cats" runs "ls | grep cats". Others people like: L for "| less", NE for "2>/dev/null".
-->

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

<Link to="backup-slow" class="backup-link">next backup ↪</Link>

<!--
The wizard writes everything to ~/.p10k.zsh. You can edit it by hand.
My favorite: the Kubernetes context appears only when you're about to run kubectl, helm or k9s.
The prompt image earlier in the deck shows what it looks like.
-->

---
routeAlias: backup-slow
---

# Backup · A faster ~/.zshrc

<BackLink />

```bash {1-4|6-7|9-11}
# Instant prompt: keep this at the very top
if [[ -r "${XDG_CACHE_HOME:-$HOME/.cache}/p10k-instant-prompt-${(%):-%n}.zsh" ]]; then
  source "${XDG_CACHE_HOME:-$HOME/.cache}/p10k-instant-prompt-${(%):-%n}.zsh"
fi

# Load nvm only when you first type node, npm or nvm
zstyle ':omz:plugins:nvm' lazy yes

# Only the plugins you use
plugins=(git nvm sudo z zsh-autosuggestions zsh-syntax-highlighting)
source $ZSH/oh-my-zsh.sh
```

<!--
p10k configure writes the instant prompt block for you. This is what it looks like.
Measure again with "time zsh -i -c exit" after each change.
-->
