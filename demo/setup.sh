#!/usr/bin/env bash
# Builds a small playground for the live demo in Terminal To The Max.
# It only creates a new folder. It doesn't touch your shell settings.
#
#   bash demo/setup.sh              # creates ~/ttm-demo
#   bash demo/setup.sh /tmp/demo    # or any empty folder you choose
set -euo pipefail

DEMO_DIR="${1:-$HOME/ttm-demo}"

if [ -e "$DEMO_DIR" ] && [ -n "$(ls -A "$DEMO_DIR" 2>/dev/null)" ]; then
  echo "$DEMO_DIR already exists and isn't empty. Pick another folder." >&2
  exit 1
fi

mkdir -p "$DEMO_DIR"
cd "$DEMO_DIR"

# Folders for the autocomplete demo
mkdir -p Directory1 awesomeCats awesomeStuff

# package.json for the npm plugin demo
cat > package.json <<'JSON'
{
  "name": "awesome-package",
  "version": "1.0.0",
  "scripts": {
    "start": "echo 'start'",
    "test": "echo 'test'",
    "script1": "echo 'script1'",
    "script2": "echo 'script2'",
    "script3": "echo 'script3'",
    "build": "echo 'build'",
    "build:server": "echo 'build:server'",
    "build:client": "echo 'build:client'"
  }
}
JSON

# A small git history for the git plugin demo (gst, glol, gcb...)
git init -q -b main
git -c user.name="Demo" -c user.email="demo@example.com" add package.json
git -c user.name="Demo" -c user.email="demo@example.com" commit -q -m "Add package.json"
echo "# Awesome package" > README.md
git -c user.name="Demo" -c user.email="demo@example.com" add README.md
git -c user.name="Demo" -c user.email="demo@example.com" commit -q -m "Add README"
git checkout -q -b feature/cats
echo "meow" > cats.md
git -c user.name="Demo" -c user.email="demo@example.com" add cats.md
git -c user.name="Demo" -c user.email="demo@example.com" commit -q -m "Add a cat"
git checkout -q main

echo "Playground ready: cd $DEMO_DIR"
