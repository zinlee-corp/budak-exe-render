#!/usr/bin/env python3
"""Renderer video IT vertikal 1080x1920 gaya diorama JisooExe.

Gaya utama (default): motion-graphic diorama teknis 2.5D — background
grid blueprint gelap, laptop di atas lempengan berwarna, chip progres
tahap, aksen warna per adegan, objek panel/kubus/folder/server yang
slide/pop-in, label teknis monospace, caption karaoke pill hitam.
Gaya lama "panel" tetap tersedia lewat "gaya": "panel" di job JSON.

Python + Pillow + ffmpeg saja (tanpa Remotion/Blender), supaya ringan
dan jalan di GitHub Actions maupun lokal.

Pemakaian:
    python3 renderer/render.py jobs/contoh.json
    python3 renderer/render.py jobs/video-010.json -o out/video-010.mp4

Format job JSON: lihat README.md dan jobs/contoh.json.
Audio narasi dibuat DI LUAR renderer ini (TTS apa pun), per adegan,
lalu path-nya ditulis di JSON. Adegan tanpa audio hanya boleh untuk
job contoh ("contoh": true) dan memakai "durasi_detik" tetap.
"""

import argparse
import functools
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30

# Palet diorama: gelap blueprint, aksen per tahap.
BG_TOP = (10, 12, 16)
BG_BOTTOM = (22, 26, 34)
WHITE = (240, 246, 243)
GREY = (150, 163, 180)
ACCENTS = [
    (46, 230, 140),    # hijau
    (255, 201, 60),    # kuning
    (77, 171, 255),    # biru
    (190, 130, 255),   # ungu
    (255, 140, 66),    # oranye
    (255, 105, 160),   # merah muda
]
ACCENT_NAMES = {
    "hijau": ACCENTS[0], "green": ACCENTS[0],
    "kuning": ACCENTS[1], "yellow": ACCENTS[1],
    "biru": ACCENTS[2], "blue": ACCENTS[2],
    "ungu": ACCENTS[3], "purple": ACCENTS[3],
    "oranye": ACCENTS[4], "orange": ACCENTS[4],
    "merah": (255, 95, 86), "red": (255, 95, 86),
    "pink": ACCENTS[5], "merah muda": ACCENTS[5],
}

FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans.ttf",
    ],
    "mono": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
    ],
    "mono_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf",
    ],
}


@functools.lru_cache(maxsize=64)
def font(kind, size):
    env = os.environ.get("FONT_" + kind.upper())
    paths = ([env] if env else []) + FONT_CANDIDATES[kind]
    for p in paths:
        if p and Path(p).exists():
            return ImageFont.truetype(p, int(size))
    raise SystemExit(
        f"Font {kind} tidak ditemukan. Install fonts-dejavu-core "
        f"atau set env FONT_{kind.upper()} ke path .ttf."
    )


def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-3000:] + "\n" + r.stderr[-3000:] + "\n")
        raise SystemExit(f"Perintah gagal ({r.returncode}): {cmd[0]}")
    return r


def probe_duration(path):
    r = run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ])
    return float(r.stdout.strip())


# ---------- util gambar ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    return tuple(int(lerp(a, b, t)) for a, b in zip(c1[:3], c2[:3]))


def ease_out(t):
    return 1 - (1 - clamp(t)) ** 3


def ease_back(t):
    t = clamp(t)
    c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def parse_color(value, default):
    if value is None:
        return default
    if isinstance(value, (list, tuple)) and len(value) == 3:
        return tuple(int(v) for v in value)
    s = str(value).strip().lower()
    if s in ACCENT_NAMES:
        return ACCENT_NAMES[s]
    if s.startswith("#") and len(s) == 7:
        try:
            return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
        except ValueError:
            pass
    return default


def wrap(draw, text, fnt, max_width):
    words, lines, cur = str(text).split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, kind, text, max_width, size, min_size=28):
    while size > min_size and draw.textlength(text, font=font(kind, size)) > max_width:
        size -= 4
    return font(kind, size)


# ---------- resolusi skema job ----------
def resolve_stages(job, scenes):
    """Chip progres: job['tahap'] bila ada, else turunkan dari adegan."""
    raw = job.get("tahap") or job.get("chips")
    stages = []
    if raw:
        for i, item in enumerate(raw):
            if isinstance(item, dict):
                name = str(item.get("nama") or item.get("label") or f"TAHAP {i + 1}")
                accent = parse_color(item.get("aksen"), ACCENTS[i % len(ACCENTS)])
            else:
                name, accent = str(item), ACCENTS[i % len(ACCENTS)]
            stages.append({"nama": name.upper(), "aksen": accent})
        return stages
    seen = []
    for i, scene in enumerate(scenes):
        name = (scene.get("tahap") if isinstance(scene.get("tahap"), str)
                else scene.get("label")
                or (scene.get("visual") or {}).get("judul")
                or f"TAHAP {i + 1}")
        name = str(name).upper()[:18]
        if name not in seen:
            seen.append(name)
            stages.append({
                "nama": name,
                "aksen": parse_color(scene.get("aksen"),
                                     ACCENTS[len(stages) % len(ACCENTS)]),
            })
    return stages or [{"nama": "TAHAP 1", "aksen": ACCENTS[0]}]


def scene_stage_index(scene, idx, stages):
    t = scene.get("tahap")
    if isinstance(t, int):
        return clamp(t, 0, len(stages) - 1) if t >= 0 else 0
    if isinstance(t, str):
        for i, s in enumerate(stages):
            if s["nama"] == t.upper():
                return i
    return min(idx, len(stages) - 1)


def scene_accent(scene, stage_idx, stages):
    return parse_color(scene.get("aksen"), stages[stage_idx]["aksen"])


def scene_label(scene, stage_idx, stages):
    label = scene.get("label") or (scene.get("visual") or {}).get("judul") \
        or stages[stage_idx]["nama"]
    return str(label).upper()


def scene_objects(scene):
    """Objek adegan: field baru 'objek', else turunkan dari visual lama."""
    objs = scene.get("objek")
    if isinstance(objs, list) and objs:
        out = []
        for o in objs[:4]:
            if isinstance(o, dict):
                out.append({
                    "tipe": str(o.get("tipe", "panel")).lower(),
                    "label": str(o.get("label", "")),
                    "baris": [str(b) for b in o.get("baris", [])][:4],
                })
            else:
                out.append({"tipe": "panel", "label": str(o), "baris": []})
        return out
    visual = scene.get("visual") or {}
    tipe = str(visual.get("tipe", "panel")).lower()
    baris = [str(b) for b in visual.get("baris", [])]
    if tipe in ("daftar", "terminal", "kartu"):
        return [{"tipe": tipe, "label": str(visual.get("judul", "")),
                 "baris": baris[:4]}]
    if baris:
        return [{"tipe": "panel", "label": b, "baris": []} for b in baris[:3]]
    if visual.get("judul"):
        return [{"tipe": "panel", "label": str(visual["judul"]), "baris": []}]
    return []


def screen_lines(scene):
    visual = scene.get("visual") or {}
    lines = [str(b) for b in visual.get("baris", [])][:4]
    if lines:
        return lines
    label = scene.get("label") or visual.get("judul")
    return [str(label)] if label else ["••••••••"]


# ---------- background (precompute sekali) ----------
def _make_bg():
    small = Image.new("RGB", (1, H))
    d = ImageDraw.Draw(small)
    for y in range(H):
        d.point((0, y), fill=mix(BG_TOP, BG_BOTTOM, y / H))
    return small.resize((W, H))


def _make_vignette():
    small = Image.new("L", (270, 480), 0)
    px = small.load()
    for y in range(480):
        for x in range(270):
            dx, dy = (x - 135) / 195.0, (y - 221) / 298.0
            d = math.sqrt(dx * dx + dy * dy)
            px[x, y] = int(clamp(d - 0.55) ** 1.6 * 190)
    alpha = small.resize((W, H), Image.BILINEAR)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.putalpha(alpha)
    return img


def _make_shadow():
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([W / 2 - 430, 1235, W / 2 + 430, 1375],
                               fill=(0, 0, 0, 110))
    return ov.filter(ImageFilter.GaussianBlur(18))


BG = _make_bg()
VIG = _make_vignette()
SHADOW = _make_shadow()


def draw_grid(d, t, accent):
    horizon, vp_x = 1010, W // 2
    col = mix((38, 46, 58), accent, 0.22)
    for i in range(-9, 10):
        d.line([(vp_x + i * 26, horizon), (vp_x + i * 210, H)], fill=col, width=2)
    phase = (t * 0.35) % 1.0
    for k in range(12):
        p = (k + phase) / 12.0
        y = horizon + (H - horizon) * (p ** 2.1)
        d.line([(0, y), (W, y)], fill=col, width=2)
    d.line([(0, horizon), (W, horizon)], fill=mix(col, accent, 0.35), width=3)


def iso_slab(d, cx, cy, w, thick, top_col, side_col):
    dep = w * 0.24
    top = [(cx - w / 2, cy), (cx, cy - dep), (cx + w / 2, cy), (cx, cy + dep)]
    left = [(cx - w / 2, cy), (cx, cy + dep), (cx, cy + dep + thick),
            (cx - w / 2, cy + thick)]
    right = [(cx, cy + dep), (cx + w / 2, cy), (cx + w / 2, cy + thick),
             (cx, cy + dep + thick)]
    d.polygon(left, fill=mix(side_col, (0, 0, 0), 0.25))
    d.polygon(right, fill=side_col)
    d.polygon(top, fill=top_col, outline=mix(top_col, (255, 255, 255), 0.35), width=3)


def iso_cube(d, cx, cy, s, col, label=None):
    top = [(cx, cy - s * 0.5), (cx + s * 0.5, cy - s * 0.25), (cx, cy),
           (cx - s * 0.5, cy - s * 0.25)]
    left = [(cx - s * 0.5, cy - s * 0.25), (cx, cy), (cx, cy + s * 0.5),
            (cx - s * 0.5, cy + s * 0.25)]
    right = [(cx, cy), (cx + s * 0.5, cy - s * 0.25),
             (cx + s * 0.5, cy + s * 0.25), (cx, cy + s * 0.5)]
    d.polygon(left, fill=mix(col, (0, 0, 0), 0.35))
    d.polygon(right, fill=mix(col, (0, 0, 0), 0.12))
    d.polygon(top, fill=mix(col, (255, 255, 255), 0.28),
              outline=(240, 245, 250), width=2)
    if label:
        f = fit_font(d, "mono_bold", label, s * 0.95, max(20, int(s * 0.24)))
        d.text((cx, cy + s * 0.16), label, font=f, fill=(10, 14, 18), anchor="mm")


def panel_box(d, x, y, w, h, col, radius=22, outline=None, width=3):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=col,
                        outline=outline, width=width if outline else 1)


def draw_laptop(d, cx, cy, scale, accent, lines, lt, dur):
    """cy = titik tumpu keyboard. Layar miring gaya 2.5D."""
    sw, sh = 560 * scale, 380 * scale
    skew = 46 * scale
    sx, sy = cx - sw / 2, cy - sh - 16 * scale
    body = [(sx + skew, sy), (sx + sw + skew, sy), (sx + sw, sy + sh), (sx, sy + sh)]
    d.polygon(body, fill=(28, 34, 44), outline=(120, 135, 155), width=4)
    inset = 26 * scale
    inner = [(sx + skew + inset * 0.4, sy + inset),
             (sx + sw + skew - inset * 1.4, sy + inset),
             (sx + sw - inset * 1.4, sy + sh - inset),
             (sx + inset * 0.4, sy + sh - inset)]
    d.polygon(inner, fill=(13, 18, 24))
    ix, iy = sx + 70 * scale, sy + 55 * scale
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        r = 11 * scale
        d.ellipse([ix + i * 42 * scale - r, iy - r, ix + i * 42 * scale + r, iy + r],
                  fill=c)
    # Baris layar muncul bertahap mengikuti progres adegan.
    shown = max(1, int(clamp(lt / max(dur, 0.1)) * len(lines) + 0.999))
    y = sy + sh * 0.34
    for line in lines[:shown]:
        f = fit_font(d, "mono", line, sw - 110 * scale, int(40 * scale), 24)
        d.text((cx + skew / 2, y), line, font=f, fill=accent, anchor="mm")
        y += 62 * scale
    kw, kh = 680 * scale, 120 * scale
    deck = [(cx - kw / 2 + 40 * scale, cy), (cx + kw / 2 + 40 * scale, cy),
            (cx + kw / 2 + 110 * scale, cy + kh), (cx - kw / 2 - 30 * scale, cy + kh)]
    d.polygon(deck, fill=(40, 48, 62), outline=(130, 145, 165), width=4)
    for r in range(3):
        for c in range(10):
            kx = cx - kw / 2 + 90 * scale + c * 58 * scale + r * 16 * scale
            ky = cy + 26 * scale + r * 32 * scale
            d.rounded_rectangle([kx, ky, kx + 42 * scale, ky + 18 * scale],
                                radius=5, fill=(70, 82, 100))
    d.rounded_rectangle([cx - 110 * scale, cy + kh - 30 * scale,
                         cx + 150 * scale, cy + kh - 12 * scale],
                        radius=6, fill=(70, 82, 100))


# Posisi slot objek: (cx akhir, cy, sisi masuk -1 kiri/+1 kanan)
OBJ_SLOTS = [(185, 780, -1), (900, 660, 1), (205, 500, -1), (885, 900, 1)]


def draw_object(d, obj, slot, lt, t, accent, delay):
    cx_end, cy, side = OBJ_SLOTS[slot % len(OBJ_SLOTS)]
    bob = math.sin(t * 2.2 + slot) * 10
    p = ease_out((lt - delay) / 0.6)
    if p <= 0:
        return
    s = max(0.01, ease_back((lt - delay) / 0.55))
    if s < 0.2:
        return  # terlalu kecil, geometri objek belum valid
    cx = lerp(-220 if side < 0 else W + 220, cx_end, p)
    tipe, label, baris = obj["tipe"], obj["label"], obj["baris"]
    if tipe == "kubus":
        iso_cube(d, cx, cy + bob, 165 * s, accent, label[:10] or None)
    elif tipe == "folder":
        fw, fh = 215 * s, 145 * s
        fy = cy + bob
        d.rounded_rectangle([cx - fw / 2, fy - fh / 2 + 16 * s, cx + fw / 2, fy + fh / 2],
                            radius=max(1, int(16 * s)), fill=mix((26, 38, 56), accent, 0.5),
                            outline=accent, width=3)
        d.rounded_rectangle([cx - fw / 2, fy - fh / 2,
                             cx - fw / 2 + fw * 0.45, fy - fh / 2 + 38 * s],
                            radius=max(1, int(10 * s)), fill=mix((26, 38, 56), accent, 0.75))
        if label:
            f = fit_font(d, "mono_bold", label, fw - 24, 30)
            d.text((cx, fy + 22), label, font=f, fill=(10, 16, 22), anchor="mm")
    elif tipe == "server":
        x = cx - 125 * s
        for i in range(3):
            y = cy + 90 - i * 105 + bob * 0.5
            panel_box(d, x, y, 250 * s, 88, (20, 28, 38), radius=14,
                      outline=accent, width=3)
            for j in range(3):
                d.ellipse([x + 24 + j * 34, y + 32, x + 44 + j * 34, y + 52],
                          fill=accent if (int(t * 2) + i + j) % 3 else (90, 105, 125))
            d.rounded_rectangle([x + 140, y + 30, x + 225, y + 44], radius=6,
                                fill=(70, 85, 105))
        if label:
            f = fit_font(d, "mono_bold", label, 240, 30)
            d.text((cx, cy - 150 + bob * 0.5), label, font=f, fill=accent, anchor="mm")
    elif tipe == "hp":
        x, y = cx - 90 * s, cy - 165 + bob
        panel_box(d, x, y, 180 * s, 330, (18, 24, 32), radius=30,
                  outline=accent, width=4)
        if s > 0.35:
            d.rounded_rectangle([x + 22, y + 40, x + 180 * s - 22, y + 230],
                                radius=16, fill=(30, 40, 52))
        lines = baris or ([label] if label else [])
        ly = y + 95
        for line in lines[:3]:
            f = fit_font(d, "mono_bold", line, 140, 38)
            d.text((cx, ly), line, font=f, fill=accent if ly == y + 95 else WHITE,
                   anchor="mm")
            ly += 62
        d.ellipse([cx - 12, y + 262, cx + 12, y + 286], outline=(150, 165, 185), width=3)
    else:  # panel / kartu / daftar / terminal
        lines = ([label] if label else []) + baris
        wdt = 330
        hgt = 92 if len(lines) <= 1 else 70 + len(lines) * 52
        x, y = cx - wdt / 2, cy - hgt / 2 + bob
        panel_box(d, x, y, wdt, hgt, (16, 22, 30), outline=accent)
        ly = y + hgt / 2 - (len(lines) - 1) * 26
        for i, line in enumerate(lines[:5]):
            prefix = "✓ " if tipe == "daftar" and i > 0 else ""
            f = fit_font(d, "mono_bold" if i == 0 else "mono",
                         prefix + line, wdt - 36, 34 if i == 0 else 30)
            d.text((cx, ly), prefix + line, font=f,
                   fill=accent if i == 0 else WHITE, anchor="mm")
            ly += 52


def draw_chips(d, stages, active):
    if not stages:
        return
    labels = [("✓ " + s["nama"]) if i < active else s["nama"]
              for i, s in enumerate(stages)]
    fnt = font("mono_bold", 38)
    widths = [max(150, d.textlength(lab, font=fnt) + 64) for lab in labels]
    gap = 24
    total = sum(widths) + gap * (len(widths) - 1)
    if total > W - 80:  # kecilkan font sampai muat
        size = 38
        while total > W - 80 and size > 22:
            size -= 2
            fnt = font("mono_bold", size)
            widths = [max(110, d.textlength(lab, font=fnt) + 48) for lab in labels]
            total = sum(widths) + gap * (len(widths) - 1)
    x, y = (W - total) / 2, 130
    for i, (lab, w) in enumerate(zip(labels, widths)):
        acc = stages[i]["aksen"]
        if i == active:
            panel_box(d, x, y, w, 84, acc, radius=42)
            d.text((x + w / 2, y + 44), lab, font=fnt, fill=(10, 16, 20), anchor="mm")
        elif i < active:
            panel_box(d, x, y, w, 84, mix((20, 28, 36), acc, 0.35),
                      radius=42, outline=acc)
            d.text((x + w / 2, y + 44), lab, font=fnt, fill=acc, anchor="mm")
        else:
            panel_box(d, x, y, w, 84, (18, 24, 32), radius=42,
                      outline=(80, 94, 112))
            d.text((x + w / 2, y + 44), lab, font=fnt, fill=(130, 145, 165),
                   anchor="mm")
        x += w + gap


def caption_chunks(text, per_chunk=6):
    words = str(text).split()
    if not words:
        return [[]]
    return [words[i:i + per_chunk] for i in range(0, len(words), per_chunk)]


def draw_caption(img, text, progress):
    """Caption karaoke: chunk ~6 kata, kata aktif putih, berikutnya abu."""
    chunks = caption_chunks(text)
    weights = [sum(len(w) + 1 for w in c) for c in chunks]
    total_w = sum(weights) or 1
    pos = clamp(progress) * total_w
    chunk, local = chunks[-1], 1.0
    acc = 0
    for c, wgt in zip(chunks, weights):
        if pos <= acc + wgt:
            chunk, local = c, (pos - acc) / wgt if wgt else 1.0
            break
        acc += wgt
    if not chunk:
        return
    d = ImageDraw.Draw(img)
    size = 56
    while size > 34:
        f = font("bold", size)
        width = sum(d.textlength(w, font=f) for w in chunk) \
            + d.textlength(" ", font=f) * (len(chunk) - 1)
        if width <= 900:
            break
        size -= 4
    widths = [d.textlength(w, font=f) for w in chunk]
    space = d.textlength(" ", font=f)
    total = sum(widths) + space * (len(chunk) - 1)
    word_weights = [len(w) + 1 for w in chunk]
    active_pos = clamp(local) * sum(word_weights)
    active, acc = len(chunk) - 1, 0
    for i, wgt in enumerate(word_weights):
        if active_pos <= acc + wgt:
            active = i
            break
        acc += wgt
    pad_x, y, h = 48, 1560, 128
    ov = Image.new("RGBA", (int(total) + pad_x * 2 + 2, h + 2), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle(
        [1, 1, int(total) + pad_x * 2, h], radius=64, fill=(0, 0, 0, 165))
    img.alpha_composite(ov, (int((W - total) / 2 - pad_x), y))
    d = ImageDraw.Draw(img)
    x = (W - total) / 2
    for i, (w, ww) in enumerate(zip(chunk, widths)):
        col = (255, 255, 255) if i == active else \
            ((205, 215, 228) if i < active else (120, 132, 150))
        d.text((x, y + h / 2), w, font=f, fill=col, anchor="lm")
        x += ww + space


def frame_diorama(job, stages, scene, scene_idx, lt, dur, t):
    stage_idx = scene_stage_index(scene, scene_idx, stages)
    accent = scene_accent(scene, stage_idx, stages)
    img = BG.copy().convert("RGBA")
    d = ImageDraw.Draw(img)
    draw_grid(d, t, accent)
    img.alpha_composite(SHADOW)
    d = ImageDraw.Draw(img)
    # Lempengan bertumpuk = tahap (maks. 4 tampil, aktif menyala).
    n = min(len(stages), 4)
    for i in range(n):
        wdt = 820 - i * 110
        cy = 1275 - i * 52
        base = mix((24, 34, 44), stages[i]["aksen"], 0.35)
        top = mix(base, stages[i]["aksen"], 0.55 if i == stage_idx else 0.12)
        iso_slab(d, W / 2, cy, wdt, 40, top, mix(base, (0, 0, 0), 0.35))
    bob = math.sin(t * 1.8) * 8
    zoom = 1.0 + 0.05 * ease_out(lt / 1.2) - 0.02 * clamp((lt - dur + 0.8) / 0.8)
    draw_laptop(d, W / 2 - 20, 1015 + bob, zoom, accent,
                screen_lines(scene), lt, dur)
    d = ImageDraw.Draw(img)
    for slot, obj in enumerate(scene_objects(scene)):
        draw_object(d, obj, slot, lt, t, accent, delay=0.4 + slot * 0.8)
    # Label teknis / hook adegan pertama.
    if scene_idx == 0 and lt < 3.0 and job.get("hook"):
        hook = str(job["hook"]).upper()
        f = fit_font(d, "bold", hook, W - 140, 72)
        alpha = int(255 * clamp(lt / 0.3) * clamp((3.0 - lt) / 0.5))
        ov = Image.new("RGBA", (W, 180), (0, 0, 0, 0))
        ImageDraw.Draw(ov).text((W / 2, 90), hook, font=f,
                                fill=(255, 255, 255, alpha), anchor="mm",
                                stroke_width=2, stroke_fill=(0, 0, 0, alpha))
        img.alpha_composite(ov, (0, 240))
        d = ImageDraw.Draw(img)
    else:
        label = f"{stage_idx + 1:02d} / {scene_label(scene, stage_idx, stages)}"
        f = fit_font(d, "mono_bold", label, W - 160, 46)
        d.text((W / 2, 330), label, font=f, fill=accent, anchor="mm")
        d.line([(W / 2 - 190, 372), (W / 2 + 190, 372)],
               fill=mix(accent, (0, 0, 0), 0.3), width=3)
    draw_chips(d, stages, stage_idx)
    wm = job.get("watermark", "@JisooExe")
    if wm:
        ov = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
        ImageDraw.Draw(ov).text((W / 2, 60), wm, font=font("bold", 52),
                                fill=(255, 255, 255, 76), anchor="mm")
        img.alpha_composite(ov, (0, 900))
    draw_caption(img, scene.get("caption") or scene.get("narasi", ""),
                 lt / max(dur, 0.1))
    img.alpha_composite(VIG)
    return img.convert("RGB")


# ---------- gaya lama "panel" (kompatibilitas) ----------
def frame_panel(job, scene, caption_text):
    img = BG.copy().convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")
    hook = job.get("hook") or job.get("judul", "")
    fnt_hook = font("bold", 76)
    lines = wrap(d, str(hook).upper(), fnt_hook, W - 150)
    y = 105
    for line in lines:
        d.text((W / 2, y), line, font=fnt_hook, fill=WHITE, anchor="ma",
               stroke_width=2, stroke_fill=(0, 0, 0))
        y += 90
    d.rectangle([W // 2 - 90, y + 14, W // 2 + 90, y + 24], fill=ACCENTS[0])
    visual = scene.get("visual") or {}
    x0, x1, y0, y1 = 70, W - 70, 430, 1210
    panel_box(d, x0, y0, x1 - x0, y1 - y0, (18, 28, 25), radius=36,
              outline=(38, 64, 55), width=3)
    yy = y0 + 96
    if visual.get("judul"):
        fnt = font("bold", 52)
        for line in wrap(d, str(visual["judul"]), fnt, x1 - x0 - 110):
            d.text((W / 2, yy), line, font=fnt, fill=ACCENTS[0], anchor="ma")
            yy += 62
        yy += 30
    fnt = font("mono" if visual.get("tipe") == "terminal" else "regular", 44)
    for line in [str(b) for b in visual.get("baris", [])][:7]:
        for sub in wrap(d, line, fnt, x1 - x0 - 130):
            d.text((W / 2, yy), sub, font=fnt, fill=WHITE, anchor="ma")
            yy += 60
        yy += 14
    if caption_text:
        draw_caption(img, caption_text, 0.5)
    wm = job.get("watermark", "@JisooExe")
    if wm:
        ov = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
        ImageDraw.Draw(ov).text((W / 2, 60), wm, font=font("bold", 54),
                                fill=(255, 255, 255, 76), anchor="mm")
        img.alpha_composite(ov, (0, H // 2 - 60))
    return img.convert("RGB")


# ---------- audio ----------
def resolve_audio(job_path, rel):
    for base in (Path.cwd(), job_path.parent, job_path.parent.parent):
        cand = base / rel
        if cand.exists():
            if cand.suffix == ".b64":
                # Audio disimpan base64 teks agar bisa di-push lewat
                # connector yang hanya menerima UTF-8.
                import base64
                import tempfile
                raw = base64.b64decode(cand.read_text(encoding="ascii"))
                tmp = Path(tempfile.mkdtemp()) / cand.name[:-4]
                tmp.write_bytes(raw)
                return tmp
            return cand
    return None


def synth_music(path, duration):
    """Pad synth lembut via ffmpeg (bukan track lisensi), volume rendah."""
    expr = ("0.16*(0.75+0.25*sin(2*PI*0.08*t))*"
            "(sin(2*PI*110*t)+sin(2*PI*164.81*t)+sin(2*PI*220*t)"
            "+sin(2*PI*261.63*t))/4")
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "lavfi",
         "-i", f"aevalsrc='{expr}':s=48000:d={duration:.3f}",
         "-af", f"afade=t=in:d=0.8,afade=t=out:st={max(0.0, duration - 1.2):.3f}:d=1.2",
         "-ac", "2", str(path)])

def build(job_path, out_path):
    job = json.loads(job_path.read_text(encoding="utf-8"))
    scenes = job.get("adegan") or []
    if not job.get("judul") or not scenes:
        raise SystemExit("Job wajib punya 'judul' dan minimal 1 'adegan'.")
    contoh = bool(job.get("contoh"))
    gaya = str(job.get("gaya", "diorama")).lower()
    stages = resolve_stages(job, scenes)

    plan = []  # (scene, durasi, audio_path|None)
    for i, scene in enumerate(scenes, 1):
        rel = scene.get("audio")
        if rel:
            audio = resolve_audio(job_path, rel)
            if audio is None:
                raise SystemExit(f"Adegan {i}: file audio tidak ada: {rel}")
            plan.append((scene, probe_duration(audio), audio))
        elif contoh:
            plan.append((scene, float(scene.get("durasi_detik", 2.0)), None))
        else:
            raise SystemExit(
                f"Adegan {i} tanpa audio. Job nyata wajib audio per adegan; "
                "mode tanpa audio hanya untuk job contoh.")
    total = sum(d for _, d, _ in plan)
    print(f"Job: {job['judul']} | gaya {gaya} | {len(plan)} adegan | "
          f"{total:.2f} detik | tahap: {[s['nama'] for s in stages]}")

    with tempfile.TemporaryDirectory(prefix="jisooexe-render-") as td:
        td = Path(td)

        # Audio narasi: gabung per adegan (hening untuk adegan contoh).
        parts = []
        for i, (_, dur, audio) in enumerate(plan):
            part = td / f"audio-{i:02d}.wav"
            if audio:
                run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(audio),
                     "-ar", "48000", "-ac", "2", str(part)])
            else:
                run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "lavfi",
                     "-i", "anullsrc=r=48000:cl=stereo",
                     "-t", f"{dur:.3f}", str(part)])
            parts.append(part)
        (td / "audio.txt").write_text(
            "".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
        narration = td / "narasi.wav"
        run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "concat", "-safe", "0",
             "-i", str(td / "audio.txt"), "-c", "copy", str(narration)])

        mixed = narration
        if job.get("musik", True):
            music = td / "musik.wav"
            synth_music(music, total)
            mixed = td / "campuran.wav"
            run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(narration),
                 "-i", str(music), "-filter_complex",
                 "[0:a][1:a]amix=inputs=2:duration=first:weights=1 0.35[a]",
                 "-map", "[a]", "-ar", "48000", "-ac", "2", str(mixed)])

        # Loudnorm dua pass ke -14 LUFS, true peak <= -1.5 dBTP.
        r = run(["ffmpeg", "-nostdin", "-i", str(mixed), "-af",
                 "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                 "-f", "null", "-"])
        start = r.stderr.rindex("{", 0, r.stderr.index('"input_i"'))
        stats, _ = json.JSONDecoder().raw_decode(r.stderr[start:])
        if not math.isfinite(float(stats["input_i"])) or not any(
                a for _, _, a in plan):
            loud = "anull"  # tanpa narasi (mode contoh): lewati loudnorm
        else:
            loud = (
                "loudnorm=I=-14:TP=-1.5:LRA=11"
                f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
                f":measured_LRA={stats['input_lra']}"
                f":measured_thresh={stats['input_thresh']}"
                f":offset={stats['target_offset']}:linear=true"
            )
        final_audio = td / "final.wav"
        run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(mixed),
             "-af", loud, "-ar", "48000", "-ac", "2", str(final_audio)])

        # Encode: frame digambar per-frame lalu di-pipe ke ffmpeg.
        out_path.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error",
               "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-i", str(final_audio),
               "-vf", "format=yuv420p",
               "-c:v", "libx264", "-preset", "medium", "-crf", "20",
               "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
               "-shortest", "-movflags", "+faststart", str(out_path)]
        print("+", " ".join(cmd), flush=True)
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        starts, acc = [], 0.0
        for _, dur, _ in plan:
            starts.append(acc)
            acc += dur
        n_frames = max(1, int(round(total * FPS)))
        try:
            for fi in range(n_frames):
                t = fi / FPS
                idx = max(i for i, s in enumerate(starts) if s <= t + 1e-9)
                scene, dur, _ = plan[idx]
                lt = t - starts[idx]
                if gaya == "panel":
                    img = frame_panel(job, scene,
                                      scene.get("caption") or scene.get("narasi", ""))
                else:
                    img = frame_diorama(job, stages, scene, idx, lt, dur, t)
                proc.stdin.write(img.tobytes())
        except BrokenPipeError:
            pass
        finally:
            if proc.stdin:
                proc.stdin.close()
        err = proc.stderr.read().decode("utf-8", "replace") if proc.stderr else ""
        if proc.wait() != 0:
            sys.stderr.write(err[-3000:] + "\n")
            raise SystemExit("Encode ffmpeg gagal.")

    print(f"Selesai: {out_path} ({probe_duration(out_path):.2f} detik)")
    return out_path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("job", help="Path file job JSON, mis. jobs/contoh.json")
    ap.add_argument("-o", "--output", help="Path MP4 keluaran (default out/<nama-job>.mp4)")
    args = ap.parse_args()
    job_path = Path(args.job)
    if not job_path.exists():
        raise SystemExit(f"File job tidak ada: {job_path}")
    out = Path(args.output) if args.output else Path("out") / (job_path.stem + ".mp4")
    build(job_path, out)


if __name__ == "__main__":
    main()
