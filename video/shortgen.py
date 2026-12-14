"""Reusable engine for faceless "Sharp in 30" C# Shorts.

A Short is described by a spec module in video/shorts/ (see short02.py for an example):
code states, captions, highlights, terminal runs and optional explainer panels.
This file turns a spec into a 1080x1920 MP4 with calm generated music and soft effects.

Usage:  python3 video/render.py short02 out.mp4      (or --preview to dump PNG frames)
Needs:  Python 3 with Pillow and numpy, plus ffmpeg on PATH.
"""
import math
import os
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))

FONT_CODE = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
FONT_CODE_REG = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
FONT_CAP = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_UI = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
LOGO = os.path.join(HERE, "assets", "logo.png")

_fonts = {}


def font(path, size):
    key = (path, int(size))
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, int(size))
    return _fonts[key]


# ---------------------------------------------------------------- colours
BG = (13, 15, 22)
EDITOR = (30, 30, 30)
TITLEBAR = (37, 37, 38)
TERM = (24, 24, 24)
TXT = (212, 212, 212)
GUTTER = (110, 118, 129)
RED = (255, 77, 77)
GREEN = (60, 220, 120)
YELLOW = (255, 200, 40)
ORANGE = (206, 145, 120)
WHITE = (255, 255, 255)
PURPLE = (124, 77, 255)
BLUE = (86, 156, 214)
CYAN = (156, 220, 254)
SYNTAX = {
    "kw": (86, 156, 214), "type": (78, 201, 176), "fn": (220, 220, 170),
    "str": (206, 145, 120), "var": (156, 220, 254), "num": (181, 206, 168),
    "p": TXT, "cmt": (106, 153, 85), "ctl": (197, 134, 192),
}
KEYWORDS = {"string", "new", "object", "int", "double", "decimal", "var", "public", "class",
            "record", "override", "bool", "get", "char", "long", "checked", "true", "false",
            "async", "void", "try", "catch", "throw", "readonly", "struct", "set", "namespace"}
CONTROL = {"for", "foreach", "in", "await", "return", "is", "if", "switch", "case", "default"}
TYPES = {"Console", "Task", "List", "User", "HashCode", "Math"}


def tokenize(line):
    for m in re.finditer(r'//.*|\$?"[^"]*"?|\'[^\']*\'?|\d+\.?\d*m?|[A-Za-z_]\w*|\s+|.', line):
        s = m.group(0)
        if s.startswith("//"):
            yield s, "cmt"
        elif s[0] in "\"'$":
            yield s, "str"
        elif s[0].isdigit():
            yield s, "num"
        elif s in KEYWORDS:
            yield s, "kw"
        elif s in CONTROL:
            yield s, "ctl"
        elif s in TYPES:
            yield s, "type"
        elif re.match(r"[A-Z]", s):
            yield s, "fn"
        elif re.match(r"[a-z_]", s):
            yield s, "var"
        else:
            yield s, "p"


def ease_out_back(x):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def mix(c1, c2, k):
    return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))


# ---------------------------------------------------------------- spec helpers
def C(text, color=WHITE):
    """One caption segment."""
    return (text, color)


class Short:
    def __init__(self, spec):
        self.s = spec
        self.duration = spec.DURATION
        self.font_size = getattr(spec, "FONT", 48)
        # shrink the default code font until every code state fits the editor width
        while self.font_size > 24:
            fc = font(FONT_CODE_REG, self.font_size)
            widest = max(fc.getlength(line) for st in spec.CODE if "font" not in st
                         for line in st["code"].split("\n"))
            if 36 + self.font_size * 2.0 + widest + 30 <= 1044:
                break
            self.font_size -= 1
        self.editor_rows = spec.EDITOR_ROWS
        self.ed_y0 = 600
        lh = self.line_h(self.font_size)
        self.ed_y1 = self.ed_y0 + 64 + 40 + self.editor_rows * lh
        self.tm_y0 = self.ed_y1 + 28
        self.tm_y1 = max(self.tm_y0 + 300, 1600)
        self._cap_cache = {}
        bg = np.linspace(0, 1, H)[:, None]
        grad = np.array([22, 18, 48], float) * (1 - bg) + np.array(BG, float) * bg
        self.bg = Image.fromarray(np.repeat(grad[:, None, :], W, axis=1).astype(np.uint8))
        logo = Image.open(LOGO).convert("RGBA").resize((60, 60), Image.LANCZOS)
        mask = Image.new("L", (60, 60), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, 59, 59], fill=255)
        logo.putalpha(mask)
        self.logo = logo

    @staticmethod
    def line_h(size):
        return int(size * 1.5)

    # ---------------- code state
    def code_at(self, t):
        """Returns (text, font_size, cursor_index or None, wipe_k, ops_done)."""
        states = self.s.CODE
        cur = 0
        for i, st in enumerate(states):
            if t >= st["t"]:
                cur = i
        st = states[cur]
        size = st.get("font", self.font_size)
        new = st["code"]
        t_end = st.get("t_end")
        if cur == 0 or t_end is None or t >= t_end:
            show_cursor = t_end is not None and t < t_end + 0.6
            return new, size, (len(new) if show_cursor else None), 0.0, None
        old = states[cur - 1]["code"]
        if st.get("mode") == "wipe":
            k = clamp((t - st["t"]) / (t_end - st["t"]))
            if k < 1:
                return old, states[cur - 1].get("font", self.font_size), None, k, None
            return new, size, None, 0.0, None
        p = 0
        while p < min(len(old), len(new)) and old[p] == new[p]:
            p += 1
        s = 0
        while s < min(len(old), len(new)) - p and old[-1 - s] == new[-1 - s]:
            s += 1
        x = old[p:len(old) - s]
        y = new[p:len(new) - s]
        suffix = new[len(new) - s:]
        wd, wt = len(x) * 0.3, len(y)
        k = clamp((t - st["t"]) / (t_end - st["t"])) * (wd + wt)
        if k < wd:
            keep = len(x) - int(len(x) * k / max(wd, 1e-9))
            mid = x[:keep]
            ops = len(x) - keep
        else:
            n = int(round(len(y) * (k - wd) / max(wt, 1e-9)))
            mid = y[:n]
            ops = len(x) + n
        return new[:p] + mid + suffix, size, p + len(mid), 0.0, ops

    def highlight(self, t):
        for a, b, lines in getattr(self.s, "HIGHLIGHT", []):
            if a <= t < b:
                return set(lines)
        return set()

    # ---------------- drawing
    def draw_header(self, img, d):
        y = 520
        img.paste(self.logo, (40, y), self.logo)
        d.text((114, y + 4), "Sharp in 30", font=font(FONT_UI, 34), fill=WHITE)
        d.text((114, y + 40), "@SharpIn30", font=font(FONT_UI, 22), fill=(170, 160, 220))
        tag = getattr(self.s, "TAG", "")
        if tag:
            f = font(FONT_UI, 28)
            tw = f.getlength(tag)
            d.rounded_rectangle([1044 - tw - 40, y + 10, 1044, y + 54], 22, fill=(104, 33, 122))
            d.text((1044 - tw - 20, y + 15), tag, font=f, fill=WHITE)

    def draw_editor(self, img, d, t):
        x0, y0, x1, y1 = 36, self.ed_y0, 1044, self.ed_y1
        d.rounded_rectangle([x0, y0, x1, y1], 22, fill=EDITOR)
        d.rounded_rectangle([x0, y0, x1, y0 + 64], 22, fill=TITLEBAR)
        d.rectangle([x0, y0 + 42, x1, y0 + 64], fill=TITLEBAR)
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            cx = x0 + 40 + i * 36
            d.ellipse([cx - 11, y0 + 21, cx + 11, y0 + 43], fill=c)
        d.rectangle([x0 + 160, y0 + 8, x0 + 420, y0 + 64], fill=EDITOR)
        fu = font(FONT_UI, 34)
        d.text((x0 + 182, y0 + 16), "C#", font=fu, fill=(155, 79, 150))
        d.text((x0 + 238, y0 + 16), "Program.cs", font=fu, fill=TXT)

        text, size, cursor, wipe, _ = self.code_at(t)
        fc = font(FONT_CODE_REG, size)
        fg = font(FONT_CODE_REG, int(size * 0.82))
        lh = self.line_h(size)
        cy = y0 + 64 + 26
        cx0 = x0 + int(size * 2.0)
        lines = text.split("\n")
        hl = self.highlight(t)
        nrows = max(len(lines), int((y1 - cy - 10) / lh))
        for i in range(min(nrows, int((y1 - cy - 10) / lh))):
            y = cy + i * lh
            if i in hl:
                d.rectangle([x0 + 4, y - lh * 0.15, x1 - 4, y + lh * 0.85], fill=(45, 48, 72))
                d.rectangle([x0 + 4, y - lh * 0.15, x0 + 10, y + lh * 0.85], fill=YELLOW)
            d.text((x0 + 26, y + size * 0.12), f"{i + 1}", font=fg, fill=GUTTER)
        pos = 0
        for i, line in enumerate(lines):
            x, y = cx0, cy + i * lh
            for tok, kind in tokenize(line):
                col = SYNTAX[kind]
                if wipe:
                    col = mix(col, RED, min(1, wipe * 2.5))
                d.text((x, y), tok, font=fc, fill=col)
                x += fc.getlength(tok)
            if wipe > 0.4:
                ww = cx0 + (x - cx0)
                d.line([cx0, y + size * 0.6, ww, y + size * 0.6], fill=RED, width=max(2, size // 10))
            if cursor is not None and pos <= cursor <= pos + len(line):
                if int(t * 2.5) % 2 == 0 or (self.code_at(t)[4] is not None):
                    cxp = cx0 + fc.getlength(line[: cursor - pos])
                    d.rectangle([cxp + 1, y - 2, cxp + 5, y + size * 1.15], fill=WHITE)
            pos += len(line) + 1
        if wipe > 0:
            # fade the struck-out code into the editor background
            a = clamp((wipe - 0.55) / 0.45)
            if a > 0:
                ov = Image.new("RGBA", (x1 - x0 - 8, y1 - cy), EDITOR + (int(255 * a),))
                img.paste(ov, (x0 + 4, cy - 6), ov)

    def draw_terminal(self, img, d, t):
        x0, y0, x1, y1 = 36, self.tm_y0, 1044, self.tm_y1
        d.rounded_rectangle([x0, y0, x1, y1], 22, fill=TERM, outline=(60, 60, 60), width=2)
        fu = font(FONT_UI, 34)
        panel = None
        for p in getattr(self.s, "PANELS", []):
            if p["t"] <= t < p["t_end"]:
                panel = p
        title = panel["title"] if panel else "TERMINAL"
        col = YELLOW if panel else WHITE
        d.text((x0 + 34, y0 + 20), title, font=fu, fill=col)
        d.line([x0 + 34, y0 + 66, x0 + 34 + fu.getlength(title), y0 + 66], fill=col, width=4)
        if panel:
            self.draw_panel(img, d, t, panel, (x0, y0, x1, y1))
            return
        run = None
        for r in self.s.RUNS:
            if r["t"] <= t < r["t_end"]:
                run = r
        ft = font(FONT_CODE_REG, 40)
        prompt = "PS C:\\shorts> "
        y = y0 + 96
        d.text((x0 + 34, y), prompt, font=ft, fill=(120, 200, 120))
        px = x0 + 34 + ft.getlength(prompt)
        if run is None:
            if int(t * 2.5) % 2 == 0:
                d.rectangle([px + 2, y, px + 24, y + 46], fill=(200, 200, 200))
            return
        cmd = run.get("cmd", "dotnet run")
        k = clamp((t - run["t"]) / 0.45)
        d.text((px, y), cmd[: int(len(cmd) * k)], font=ft, fill=WHITE)
        outs = run["out"]
        avail = y1 - (y + 70) - 20
        size = min(run.get("size", 92), int(avail / max(1, len(outs)) / 1.2))
        for j, o in enumerate(outs):
            text, colr, mark, ta = o["text"], o.get("color", WHITE), o.get("mark"), o["t"]
            lt = t - ta
            if lt < 0:
                continue
            fo = font(FONT_CODE, size)
            while fo.getlength(text) + (size * 1.3 if mark == "tick" else 0) > (x1 - x0 - 90) and size > 20:
                fo = font(FONT_CODE, fo.size - 2)
            s = ease_out_back(clamp(lt / 0.3))
            shake = int(math.sin(lt * 70) * 16 * (1 - lt / 0.5)) if mark == "shake" and lt < 0.5 else 0
            lw = int(fo.getlength(text) + fo.size * 1.4) + 10
            lhh = int(fo.size * 1.3)
            layer = Image.new("RGBA", (lw, lhh), (0, 0, 0, 0))
            ld = ImageDraw.Draw(layer)
            ld.text((0, 0), text, font=fo, fill=colr)
            if mark == "tick":
                sz = fo.size * 0.8
                bx = fo.getlength(text) + fo.size * 0.35
                ld.line([(bx, sz * 0.75), (bx + sz * 0.38, sz * 1.1), (bx + sz, sz * 0.3)],
                        fill=colr, width=max(3, int(sz * 0.16)), joint="curve")
            sw, sh = max(1, int(lw * s)), max(1, int(lhh * s))
            layer = layer.resize((sw, sh), Image.LANCZOS)
            oy = y + 76 + j * int(size * 1.2) + (lhh - sh) // 2
            img.paste(layer, (x0 + 40 + shake, oy), layer)

    def draw_panel(self, img, d, t, p, box):
        x0, y0, x1, y1 = box
        lt = t - p["t"]
        y = y0 + 100
        for row in p["rows"]:
            delay = row.get("t", 0)
            if lt < delay:
                y += row.get("h", 90)
                continue
            a = clamp((lt - delay) / 0.3)
            x = x0 + 50 - int((1 - a) * 50)
            for text, colr, size in row["segs"]:
                f = font(FONT_CODE if row.get("mono", True) else FONT_CAP, size)
                d.text((x, y), text, font=f, fill=mix(TERM, colr, a))
                x += f.getlength(text)
            y += row.get("h", 90)

    def caption_image(self, idx):
        if idx in self._cap_cache:
            return self._cap_cache[idx]
        a, b, lines = self.s.CAPTIONS[idx][:3]
        big = len(self.s.CAPTIONS[idx]) > 3 and self.s.CAPTIONS[idx][3] == "big"
        base = 220 if big else 92
        lh = int(base * 1.22)
        img = Image.new("RGBA", (W, lh * len(lines) + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for i, segs in enumerate(lines):
            f = font(FONT_CAP, base)
            total = sum(f.getlength(s) for s, _ in segs)
            if total > W - 80:
                f = font(FONT_CAP, int(base * (W - 80) / total))
                total = sum(f.getlength(s) for s, _ in segs)
            x = (W - total) / 2
            for s, col in segs:
                d.text((x, 10 + i * lh), s, font=f, fill=col, stroke_width=9 if not big else 14,
                       stroke_fill=(0, 0, 0))
                x += f.getlength(s)
        self._cap_cache[idx] = img
        return img

    def draw_caption(self, img, t):
        for idx, cap in enumerate(self.s.CAPTIONS):
            a, b = cap[0], cap[1]
            if a <= t < b:
                im = self.caption_image(idx)
                s = 1.0 if a == 0 else 0.75 + 0.25 * ease_out_back(clamp((t - a) / 0.22))
                cw, ch = int(im.width * s), int(im.height * s)
                c = im.resize((cw, ch), Image.LANCZOS)
                img.paste(c, ((W - cw) // 2, 330 - ch // 2), c)
                return

    def frame(self, t):
        img = self.bg.copy()
        d = ImageDraw.Draw(img)
        self.draw_header(img, d)
        self.draw_editor(img, d, t)
        self.draw_terminal(img, d, t)
        self.draw_caption(img, t)
        d.rectangle([0, H - 10, int(W * t / self.duration), H], fill=(104, 33, 122))
        return img

    # ---------------- audio
    def make_audio(self, path):
        SR = 44100
        D = self.duration
        rng = np.random.default_rng(7)
        n = int(D * SR)

        def env(m, attack, release):
            e = np.ones(m)
            a, r = int(attack * SR), int(release * SR)
            if a:
                e[:a] = np.linspace(0, 1, a)
            if r:
                e[-r:] *= np.linspace(1, 0, r)
            return e

        def add(buf, t, snd, gain=1.0):
            i = int(t * SR)
            j = min(len(buf), i + len(snd))
            if 0 <= i < len(buf):
                buf[i:j] += snd[: j - i] * gain

        def lowpass(x, a):
            # one-pole filter, vectorised via scipy-free recursion in chunks
            y = np.empty_like(x)
            acc = 0.0
            for i, v in enumerate(x):
                acc += a * (v - acc)
                y[i] = acc
            return y

        def note(m):
            return 440.0 * 2 ** ((m - 69) / 12)

        def epiano(m, dur):
            f = note(m)
            tt = np.arange(int(dur * SR)) / SR
            tone = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 6)
                    + 0.5 * np.sin(2 * np.pi * f * 1.003 * tt))
            return tone * np.exp(-tt * 2.2) * env(len(tt), 0.008, 0.2)

        music = np.zeros(n)
        prog = getattr(self.s, "CHORDS", [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 59, 64], [55, 59, 62, 66]])
        cl = 2.4
        arp = [0, 1, 2, 3, 2, 1, 2, 3]
        for k in range(int(D / cl) + 1):
            ch = prog[k % len(prog)]
            t0 = k * cl
            for m in ch:
                add(music, t0, epiano(m, 2.0), 0.03)
            for j, idx in enumerate(arp):
                add(music, t0 + j * cl / 8 + 0.01 * (j % 2), epiano(ch[idx] + 12, 0.9), 0.022 if j % 2 else 0.03)
            tb = np.arange(int(cl * SR)) / SR
            add(music, t0, np.sin(2 * np.pi * note(ch[0] - 12) * tb) * np.exp(-tb * 1.2) * env(len(tb), 0.02, 0.3), 0.08)
        kt = np.arange(int(0.25 * SR)) / SR
        kick = np.sin(2 * np.pi * (48 + 60 * np.exp(-kt * 40)) * kt) * np.exp(-kt * 18)
        hat = rng.standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR * 90)
        hat = hat - lowpass(hat, 0.3)
        beat, b, i = cl / 4, 0.0, 0
        while b < D:
            if i % 2 == 0:
                add(music, b, kick, 0.18)
            add(music, b + beat / 2, hat, 0.025)
            b += beat
            i += 1
        music = lowpass(music, 0.25)

        sfx = np.zeros(n)
        prev = None
        cn = int(0.012 * SR)
        for fi in range(int(D * FPS)):
            t = fi / FPS
            ops = self.code_at(t)[4]
            if ops is not None and prev is not None and ops > prev:
                for q in range(min(ops - prev, 3)):
                    click = rng.standard_normal(cn) * np.exp(-np.arange(cn) / SR * 400)
                    click -= lowpass(click, 0.2)
                    add(sfx, t + q * 0.011 + rng.uniform(0, 0.006), click, 0.12)
            prev = ops

        def whoosh(dur=0.45):
            m = int(dur * SR)
            x = rng.standard_normal(m)
            y = np.empty(m)
            acc = 0.0
            for i2 in range(m):
                acc += (0.02 + 0.25 * math.sin(math.pi * i2 / m)) * (x[i2] - acc)
                y[i2] = acc
            return y * np.sin(np.linspace(0, np.pi, m)) ** 2

        tt2 = np.arange(int(0.2 * SR)) / SR
        pop = np.sin(2 * np.pi * 660 * tt2) * np.exp(-tt2 * 60)
        thud = np.sin(2 * np.pi * (180 - 300 * tt2) * tt2) * np.exp(-tt2 * 20)
        td = np.arange(int(1.0 * SR)) / SR
        ding = (np.sin(2 * np.pi * 1318.5 * td) + 0.6 * np.sin(2 * np.pi * 1975.5 * td)) * np.exp(-td * 5)
        soft = np.sin(2 * np.pi * 880 * td) * np.exp(-td * 9)
        wh = whoosh()
        for cap in self.s.CAPTIONS[1:]:
            add(sfx, cap[0], pop, 0.05)
        for st in self.s.CODE[1:]:
            if st.get("mode") in ("wipe", "swap"):
                add(sfx, st["t"] - 0.1, wh, 0.45)
        for p in getattr(self.s, "PANELS", []):
            add(sfx, p["t"] - 0.15, wh, 0.45)
        for r in self.s.RUNS:
            for o in r["out"]:
                m = o.get("mark")
                add(sfx, o["t"], thud if m == "shake" else ding if m == "tick" else soft,
                    0.3 if m == "shake" else 0.1 if m == "tick" else 0.06)
        mixd = music + sfx
        fade = int(0.4 * SR)
        mixd[-fade:] *= np.linspace(1, 0.4, fade)
        mixd /= max(1e-9, np.abs(mixd).max()) / 0.85
        import wave
        with wave.open(path, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((mixd * 32767).astype(np.int16).tobytes())

    def render(self, out):
        wav = out + ".wav"
        self.make_audio(wav)
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-i", wav,
            "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
            "-af", "loudnorm=I=-18:TP=-1.5:LRA=11", "-ar", "48000",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out,
        ]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for fi in range(int(self.duration * FPS)):
            p.stdin.write(self.frame(fi / FPS).tobytes())
        p.stdin.close()
        p.wait()
        os.remove(wav)
