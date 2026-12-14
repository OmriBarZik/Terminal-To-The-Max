import glob, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1]
C = dict(base="#1e1e2e", mantle="#181825", crust="#11111b", text="#cdd6f4", sub="#a6adc8",
         ov="#7f849c", s0="#313244", s1="#45475a", mauve="#cba6f7", blue="#89b4fa",
         green="#a6e3a1", peach="#fab387", red="#f38ba8", yellow="#f9e2af", teal="#94e2d5",
         pink="#f5c2e7", sky="#89dceb", lav="#b4befe")
INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono%s.ttf"  # fallback for symbols Fira Code lacks

# Fira Code, the talk's font. Looks in $FIRA_CODE_DIR, ./fonts, then the usual font folders.
def find_fira(style):
    dirs = [os.environ.get("FIRA_CODE_DIR", ""), "fonts", os.path.expanduser("~/Library/Fonts"),
            "/Library/Fonts", os.path.expanduser("~/.local/share/fonts"), "/usr/share/fonts"]
    for d in filter(None, dirs):
        for pat in (f"FiraCode-{style}.ttf", f"FiraCodeNerdFont-{style}.ttf", f"FiraCode-{style}.otf"):
            hits = glob.glob(os.path.join(d, "**", pat), recursive=True)
            if hits:
                return hits[0]
    return None

FIRA = {b: find_fira("Bold" if b else "Regular") for b in (False, True)}
if not FIRA[False]:
    print("Fira Code not found, using DejaVu Sans Mono. brew install --cask font-fira-code-nerd-font", file=sys.stderr)

def f(w, s): return ImageFont.truetype(INTER % w, s)
def ms(s, b=False): return ImageFont.truetype(SYM % ("-Bold" if b else ""), s)
def m(s, b=False, text=""):
    """Fira Code, unless the text has a symbol Fira Code can't draw."""
    if not FIRA[b]:
        return ms(s, b)
    font = ImageFont.truetype(FIRA[b], s)
    missing = bytes(font.getmask("\U000F0000"))
    for ch in set(text):
        if not ch.isspace() and bytes(font.getmask(ch)) == missing:
            return ms(s, b)
    return font

def canvas(w=1600, h=900):
    im = Image.new("RGB", (w, h), C["crust"])
    glow = Image.new("RGB", (w, h), C["crust"])
    g = ImageDraw.Draw(glow)
    g.ellipse((-300, -400, 900, 500), fill="#2a1f45")
    g.ellipse((w-800, h-500, w+300, h+400), fill="#16294a")
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    return glow, ImageDraw.Draw(glow)

def window(d, box, title="", r=22):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, r, fill=C["base"], outline=C["s1"], width=2)
    d.rounded_rectangle((x0, y0, x1, y0+52), r, fill=C["mantle"])
    d.rectangle((x0, y0+30, x1, y0+52), fill=C["mantle"])
    for i, col in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        d.ellipse((x0+22+i*30, y0+18, x0+38+i*30, y0+34), fill=col)
    if title:
        tw = d.textlength(title, font=m(20))
        d.text(((x0+x1-tw)/2, y0+14), title, font=m(20), fill=C["ov"])
    return x0+32, y0+80

def seg(d, x, y, text, bg, fg=C["crust"], h=46, font=None):
    font = font or m(24, True, text)
    w = d.textlength(text, font=font) + 36
    d.rectangle((x, y, x+w, y+h), fill=bg)
    d.polygon([(x+w, y), (x+w+20, y+h/2), (x+w, y+h)], fill=bg)
    d.text((x+18, y+9), text, font=font, fill=fg)
    return x+w+26

def save(im, name): im.save(f"{OUT}/{name}", optimize=True)

# 1 title
im, d = canvas()
d.text((120, 210), "~/talks", font=m(34), fill=C["mauve"])
d.text((290, 210), "❯", font=m(34, True, "❯"), fill=C["green"])
d.text((120, 290), "Terminal", font=f("ExtraBold", 150), fill=C["text"])
d.text((120, 450), "To The Max", font=f("ExtraBold", 150), fill=C["mauve"])
d.rectangle((126, 640, 146, 700), fill=C["green"])
d.text((180, 645), "Terminals · Plugins · Powerlevel10k · k9s · Python", font=f("Medium", 40), fill=C["sub"])
d.text((120, 780), "Omri Bar-Zik", font=f("SemiBold", 36), fill=C["text"])
save(im, "title.png")

# 2 terminals lineup
im, d = canvas()
d.text((100, 70), "Four terminals, one talk", font=f("ExtraBold", 72), fill=C["text"])
cards = [("iTerm2", "The macOS classic", ["Split panes, profiles", "tmux integration", "Triggers, shell hooks"], C["green"]),
         ("Warp", "The modern default", ["Output in blocks", "AI agent built in", "Rust, GPU rendered"], C["blue"]),
         ("Ghostty", "Fast and native", ["Native UI on each OS", "Zig, GPU rendered", "Full Kitty graphics (1.4)"], C["mauve"]),
         ("Kitty", "The power user's tool", ["GPU rendered", "Kittens: icat, diff, ssh", "Its own image protocol"], C["peach"])]
for i, (name, tag, pts, col) in enumerate(cards):
    x = 100 + i*360; y = 220
    d.rounded_rectangle((x, y, x+330, y+580), 26, fill=C["base"], outline=C["s1"], width=2)
    d.rectangle((x+26, y+40, x+86, y+48), fill=col)
    d.text((x+26, y+70), name, font=f("ExtraBold", 54), fill=col)
    d.text((x+26, y+145), tag, font=f("Medium", 28), fill=C["sub"])
    for j, p in enumerate(pts):
        d.text((x+26, y+240+j*90), "›", font=m(30, True, "›"), fill=col)
        d.text((x+58, y+243+j*90), p, font=f("Medium", 24), fill=C["text"])
save(im, "terminals.png")

# 3 prompt before/after
im, d = canvas(1600, 800)
d.text((100, 60), "Same shell, very different prompt", font=f("ExtraBold", 64), fill=C["text"])
x, y = window(d, (100, 180, 1500, 380), "before")
before = "omri@MacBook-Pro ~ % "
d.text((x, y+10), before, font=m(30, False, before), fill=C["text"])
cx = x + d.textlength(before, font=m(30, False, before))
d.rectangle((cx, y+12, cx+18, y+46), fill=C["text"])
x, y = window(d, (100, 430, 1500, 740), "after · powerlevel10k")
xx = seg(d, x, y, "  ~/code/memeler", C["blue"])
xx = seg(d, xx, y, "  main ✚2 ⇡1", C["green"])
rx = 1468
for text, col in reversed([("✔", C["green"]), ("3.2s", C["yellow"]), ("node 22", C["teal"]), ("py 3.13", C["peach"]), ("⎈ prod-eu", C["red"])]):
    w = d.textlength(text, font=m(24, True, text)) + 36
    d.rectangle((rx-w, y, rx, y+46), fill=col)
    d.polygon([(rx-w, y), (rx-w-20, y+23), (rx-w, y+46)], fill=col)
    d.text((rx-w+18, y+9), text, font=m(24, True, text), fill=C["crust"])
    rx -= w + 26
d.text((x, y+90), "❯", font=m(34, True, "❯"), fill=C["green"])
d.text((x+40, y+92), "kubectl get pods", font=m(30), fill=C["text"])
save(im, "prompt-before-after.png")

# 4 k9s mock
im, d = canvas(1600, 900)
x, y = window(d, (80, 60, 1520, 840), "k9s")
info = [("Context:", "prod-eu", C["peach"]), ("Cluster:", "eks-prod", C["text"]), ("K9s Rev:", "latest", C["text"])]
for i, (k, v, col) in enumerate(info):
    d.text((x, y+i*36), k, font=m(24), fill=C["peach"]); d.text((x+150, y+i*36), v, font=m(24), fill=col)
keys = [("<l>", "Logs"), ("<s>", "Shell"), ("<d>", "Describe"), ("<y>", "YAML"), ("<ctrl-d>", "Delete")]
for i, (k, v) in enumerate(keys):
    d.text((x+560+(i//3)*330, y+(i%3)*36), k, font=m(24, True), fill=C["blue"])
    d.text((x+700+(i//3)*330, y+(i%3)*36), v, font=m(24), fill=C["sub"])
ty = y+140
d.rectangle((x, ty, 1488, ty+44), fill=C["s0"])
d.text((x+530, ty+8), " Pods(payments)[6] ", font=m(26, True), fill=C["sky"])
hdr = ["NAME", "READY", "STATUS", "RESTARTS", "AGE"]; cols = [0, 560, 720, 1010, 1200]
for h, cx in zip(hdr, cols): d.text((x+cx, ty+70), h, font=m(24, True), fill=C["text"])
rows = [("api-7d9f8b6c4-2xkqp", "1/1", "Running", "0", "3d"), ("api-7d9f8b6c4-9wzlm", "1/1", "Running", "0", "3d"),
        ("worker-5b7c9d8f6-hj2n4", "1/1", "Running", "1", "26h"), ("worker-5b7c9d8f6-q8rtx", "0/1", "CrashLoopBackOff", "14", "41m"),
        ("redis-0", "1/1", "Running", "0", "12d"), ("migrate-28915-ljv6x", "0/1", "Completed", "0", "2h")]
for i, r in enumerate(rows):
    ry = ty+120+i*58
    col = C["red"] if "Crash" in r[2] else (C["ov"] if r[2] == "Completed" else C["teal"])
    if i == 3: d.rectangle((x-8, ry-8, 1488, ry+40), fill=C["s0"])
    for v, cx in zip(r, cols): d.text((x+cx, ry), v, font=m(24), fill=col)

d.text((x+8, 780), "<pod>", font=m(22, True), fill=C["crust"])
save(im, "k9s.png")

# 5 python versions
im, d = canvas(1600, 800)
d.text((100, 60), "Which python is “python”?", font=f("ExtraBold", 68), fill=C["text"])
boxes = [("macOS", "/usr/bin/python3", C["ov"]), ("Homebrew", "/opt/homebrew/bin/python3", C["yellow"]),
         ("pyenv", "~/.pyenv/shims/python", C["green"]), ("uv", "~/.local/share/uv/python", C["mauve"])]
for i, (name, path, col) in enumerate(boxes):
    x = 100 + i*360
    d.rounded_rectangle((x, 220, x+330, 420), 22, fill=C["base"], outline=col, width=3)
    d.text((x+24, 250), name, font=f("Bold", 40), fill=col)
    d.text((x+24, 330), path, font=m(17), fill=C["sub"])
    d.line((x+165, 420, 800, 560), fill=C["s1"], width=3)
d.rounded_rectangle((520, 560, 1080, 700), 22, fill=C["s0"], outline=C["peach"], width=3)
d.text((560, 585), "$ python --version", font=m(30, True), fill=C["text"])
d.text((560, 638), "Python 3.??  (it depends)", font=m(30), fill=C["peach"])
save(im, "python-versions.png")

# 6 images-in-terminal / protocols
im, d = canvas(1600, 800)
d.text((100, 60), "Terminals draw images too", font=f("ExtraBold", 76), fill=C["text"])
d.text((100, 160), "Three protocols send a picture through plain text.", font=f("Medium", 38), fill=C["sub"])
rows = [("iTerm2 inline images", "OSC 1337", "iTerm2, Warp", C["green"]),
        ("Kitty graphics", "APC _G", "Kitty, Ghostty, Warp, iTerm2", C["mauve"]),
        ("Sixel", "DCS q", "the old-school one (foot, WezTerm…)", C["peach"])]
for i, (name, esc, who, col) in enumerate(rows):
    y = 290 + i*150
    d.rounded_rectangle((100, y, 1500, y+120), 20, fill=C["base"], outline=C["s1"], width=2)
    d.rectangle((100, y, 112, y+120), fill=col)
    d.text((150, y+22), name, font=f("Bold", 40), fill=col)
    d.text((150, y+74), esc, font=m(24), fill=C["ov"])
    d.text((760, y+40), who, font=f("Medium", 32), fill=C["text"])
save(im, "image-protocols.png")

# 8 Fira Code ligatures
im, d = canvas(1600, 800)
d.text((100, 60), "Fira Code: ligatures for code", font=f("ExtraBold", 68), fill=C["text"])
d.text((100, 160), "Same characters, drawn as one symbol.", font=f("Medium", 38), fill=C["sub"])
sample = "=>  ->  !=  ===  >=  <=  &&  ||  ::"
for i, (label, feats, col) in enumerate([("ligatures off", ["-calt", "-liga"], C["ov"]),
                                         ("ligatures on", None, C["green"])]):
    x, y = window(d, (100, 260 + i*260, 1500, 480 + i*260), label)
    font = m(52, False, sample)
    kw = {"features": feats} if feats else {}
    d.text((x, y+40), sample, font=font, fill=col if i else C["text"], **kw)
save(im, "fira-code.png")

# 7 questions
im, d = canvas(1600, 700)
d.text((120, 200), "Questions?", font=f("ExtraBold", 150), fill=C["text"])
d.text((126, 420), "❯ exit", font=m(48, True, "❯ exit"), fill=C["green"])
d.text((126, 520), "omribarzik.com", font=f("Medium", 40), fill=C["sub"])
save(im, "questions.png")
print("ok")
