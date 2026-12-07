# -*- coding: utf-8 -*-
"""The final presentation, in the interim's deck design (mars_theme.py, KB §69.11), from final.py (NEXT-STEPS.md §7).

D24 (the author's yes, 2026-11-03; KB §69.65): one look for both talks. Until then this drew the Presentation 1 design
(le_theme.py; git holds that version). The words are final.py's, unchanged; what changed is the look, as for the
interim on 2026-10-27: navy throughout, the figures in navy-ground copies, a dark divider over the Ius mosaic before
each part, and the KB sections behind each slide in its speaker notes rather than on it (KB §69.9).

No template or rubric exists for the final (KB §50, D2), so the deck follows the final report outline: the question,
the data and the grid, the thermal pair, the landforms, the classification, the verdicts, the limits, what next:

  <ArcGIS Pro Python> make_final_figs.py           the layouts, to final_img\\
  py -3.13 make_fig_final.py                       the charts the interim never drew, to final_img\\
  <ArcGIS Pro Python> make_final_dark.py           their navy-ground copies, to final_img\\dark\\
  py -3.13 build_final_deck.py "..\\Deliverables\\Final\\Mars Global Mosaic - Final Presentation.pptx"

The figure placement, the layout tightening and the legend handling are the interim builder's, copied below by a
script so that build_interim_live.py stays untouched.
"""
import io
import json
import math
import os
import re
import sys

import numpy as np
import segno
from lxml import etree
from PIL import Image

import final as F
from mars_theme import (deck, new, blank, line, kicker, bullets, table, note, card, dot, shape, textbox, TINT, DEEP,
                        style, no_bullet, hero_image, graticule, veil, credit, footer, pill, PT, W, H, MARGIN,
                        CONTENT_W, BODY_Y, BOTTOM, HEAD, NAVY, INK, MUTED, HAIR, BLUE, SKY, PALE, WHITE, A,
                        text_width, KICKER_Y)
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "final_img")
IIMG = os.path.join(HERE, "interim_img")     # the Ius backgrounds of the dark slides, the interim's own
OUT = sys.argv[1]

# ------------------------------------------------------------ copied from build_interim_live.py (lines 36-325),
# by a script, with the named substitutions of KB §69.65 only; that builder is left untouched
RIGHT = MARGIN + CONTENT_W                   # right edge of the content area
FIG_H = 380 * PT                             # tallest a figure may be under the title
SIDE_MAX_W = 520 * PT                        # wider than this at FIG_H, and the takeaways go below
WIDE_MAX_H = 290 * PT                        # a full-width map leaves room for four takeaways
LEGEND = PT // 2                             # a legend's size: 0.5 pt per exported pixel on every slide,
                                             # its text about 1.4 x its size in the layout (KB §69.14)
GAP_PX = 24                                  # blank bands inside a layout export close to this (pixels)
MINUS = "−"

# The backgrounds of the dark slides: Ius Chasma from layouts 01 and 02, the map frame only (pixels)
VISIBLE = os.path.join(IIMG, "01_visible.png")
NIGHT = os.path.join(IIMG, "02_night_ir.png")
CANYON = (300, 20, 1953, 950)                # the canyon and its tributaries
CREDIT_VIS = "Ius Chasma, 271–286°E: Viking MDIM 2.1 colour on this project's 100 m grid"
CREDIT_NIGHT = "Ius Chasma, 271–286°E: THEMIS night IR on this project's 100 m grid"
GRID = graticule(VISIBLE)                    # painted out of both backgrounds; the maps keep theirs


def dark(p):
    """The navy-ground copy from make_final_dark.py, if there is one (KB §69.13, §69.65)."""
    d = os.path.join(IMG, "dark", os.path.basename(p))
    return d if os.path.exists(d) else p


def _keep(used, gap):
    """Indices to keep along one axis: every used one; of each blank run inside, `gap`; of the blank
    margins, none."""
    idx = np.flatnonzero(used)
    if not len(idx):
        return np.arange(len(used))
    keep = []
    for i, j in zip(idx[:-1], idx[1:]):
        keep.append(i)
        if j - i - 1 > gap:                  # a blank run longer than gap: its two ends only
            keep.extend(range(i + 1, i + 1 + gap // 2))
            keep.extend(range(j - (gap - gap // 2), j))
        else:
            keep.extend(range(i + 1, j))
    keep.append(idx[-1])
    return np.array(keep)


_TIGHT = {}


def tight(path):
    """A layout export with its blank page margins cut and its blank bands closed to GAP_PX (KB §69.14):
    Pro places the frames on a page, and the page's empty rows (between the ±60° mosaic's two rows of
    panels, above and below the scale bars) took slide room from the maps. In memory, for the deck only.
    Returns PNG bytes and the size."""
    if path not in _TIGHT:
        a = np.asarray(Image.open(path).convert("RGB")).astype(np.int16)
        ink = np.abs(a - a[0, 0]).max(axis=2) > 24
        a = a[_keep(ink.any(axis=1), GAP_PX)][:, _keep(ink.any(axis=0), GAP_PX)]
        buf = io.BytesIO()
        Image.fromarray(a.astype(np.uint8)).save(buf, "PNG")
        _TIGHT[path] = (buf.getvalue(), (a.shape[1], a.shape[0]))
    return _TIGHT[path]


CHIP = (190, 190, 190)                       # the hillshade's grey: a swatch the navy ground would hide sits on it
ITEM_GAP = 40                                # blank columns this wide separate a legend's columns of items (px)


def _ink(a, ground):
    return np.abs(a.astype(np.int16) - ground).max(axis=2) > 24


def _runs(used, gap):
    """(start, stop) of each run of used indices, runs joined across blanks shorter than gap."""
    idx = np.flatnonzero(used)
    if not len(idx):
        return []
    cuts = np.flatnonzero(np.diff(idx) > gap)
    starts = np.r_[idx[0], idx[cuts + 1]]
    stops = np.r_[idx[cuts], idx[-1]] + 1
    return list(zip(starts, stops))


def _contrast(c1, c2):
    def lum(c):
        c = np.asarray(c, float) / 255
        c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    l1, l2 = sorted((lum(c1), lum(c2)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def _chip(seg, ground):
    """A swatch too dark for the navy ground (a contrast under 2:1) gets the map's grey behind it, so it reads as
    it does on the map; the text beside it is left alone."""
    ink = _ink(seg, ground)
    runs = _runs(ink.any(axis=0), 12)
    if len(runs) < 2:
        return seg
    c0, c1 = runs[0]                         # the swatch: the leftmost run of ink, before the label
    sw = ink[:, c0:c1]
    if _contrast(seg[:, c0:c1][sw].mean(axis=0), ground) >= 2:
        return seg
    r0, r1 = _runs(sw.any(axis=1), 2)[0]
    seg = seg.copy()
    box = (slice(max(r0 - 6, 0), r1 + 6), slice(max(c0 - 6, 0), c1 + 6))
    patch = seg[box]
    patch[~_ink(patch, ground)] = CHIP
    return seg


def restack(path, room_h, max_w):
    """A wide one-row legend (Pro lays the items out in columns across) regrouped into the columns that fit the
    room under the map at the largest scale, reframed; dark swatches on a grey chip (KB §69.16). In memory, like
    tight(); returns the key add_pic and png_size take."""
    a = np.asarray(Image.open(io.BytesIO(tight(path)[0])).convert("RGB"))
    cols, counts = np.unique(a.reshape(-1, 3), axis=0, return_counts=True)
    ground = cols[counts.argmax()].astype(np.int16)
    ink = _ink(a, ground)
    edge = np.flatnonzero(ink.mean(axis=1) > 0.9)       # the frame: rows and columns inked almost the whole way
    frame = a[edge[0], a.shape[1] // 2] if len(edge) else None
    t, b = (edge[edge < 12].max() + 1, edge[edge > a.shape[0] - 12].min()) if len(edge) else (0, a.shape[0])
    edge = np.flatnonzero(ink.mean(axis=0) > 0.9)
    l, r = (edge[edge < 12].max() + 1, edge[edge > a.shape[1] - 12].min()) if len(edge) else (0, a.shape[1])
    inner, iink = a[t:b, l:r], ink[t:b, l:r]
    segs = []
    for c0, c1 in _runs(iink.any(axis=0), ITEM_GAP):
        rr = _runs(iink[:, c0:c1].any(axis=1), 10 ** 6)[0]
        seg = np.empty((rr[1] - rr[0] + 16, c1 - c0 + 16, 3), np.uint8)   # 8 px of ground round each item,
        seg[:] = ground                                                    # so a chip clears the item's edge
        seg[8:-8, 8:-8] = inner[rr[0]:rr[1], c0:c1]
        segs.append(_chip(seg, ground))
    pad, vgap, hgap = 18, 2, ITEM_GAP - 16

    def size(groups):
        ws = [max(s.shape[1] for s in g) for g in groups]
        hs = [sum(s.shape[0] for s in g) + vgap * (len(g) - 1) for g in groups]
        return sum(ws) + hgap * (len(groups) - 1) + 2 * pad, max(hs) + 2 * pad

    best = None
    n = len(segs)
    for mask in range(2 ** max(n - 1, 0)):   # every split of the items, in order, into columns
        groups, g = [], [segs[0]]
        for j in range(1, n):
            if mask >> (j - 1) & 1:
                groups.append(g)
                g = []
            g.append(segs[j])
        groups.append(g)
        w, h = size(groups)
        scale = min(room_h / h, max_w / w, LEGEND / float(PT))
        if best is None or scale > best[0]:
            best = (scale, groups, w, h)
    _, groups, w, h = best
    out = np.empty((h, w, 3), np.uint8)
    out[:] = ground
    x = pad
    for g in groups:
        y = pad
        for sgm in g:
            out[y:y + sgm.shape[0], x:x + sgm.shape[1]] = sgm
            y += sgm.shape[0] + vgap
        x += max(sgm.shape[1] for sgm in g) + hgap
    if frame is not None:
        out[:2], out[-2:], out[:, :2], out[:, -2:] = frame, frame, frame, frame
    buf = io.BytesIO()
    Image.fromarray(out).save(buf, "PNG")
    key = path + "|stacked"
    _TIGHT[key] = (buf.getvalue(), (w, h))
    return key


def is_layout(path):
    """A navy-ground layout export: interim_img\\dark\\<two digits>_<name>[__map|__legend].png."""
    return os.path.basename(os.path.dirname(path)) == "dark" and os.path.basename(path)[:2].isdigit()


def cropped(path, box):
    """A picture cut to box (left, top, right, bottom, source pixels), in memory like tight(): a full layout sheet's
    map frame without its title and notes (KB §69.165). Returns the key add_pic and png_size take."""
    key = "%s|crop%s" % (path, box)
    if key not in _TIGHT:                    # path may itself be a crop ("|" in its key): a frame cut from it (KB
        # §69.211); a file is cut from its own pixels, never from tight()'s copy cached under its name
        im = Image.open(io.BytesIO(_TIGHT[path][0]) if "|" in path else path).convert("RGB").crop(box)
        buf = io.BytesIO()
        im.save(buf, "PNG")
        _TIGHT[key] = (buf.getvalue(), im.size)
    return key


def png_size(path):
    if path in _TIGHT or is_layout(path):
        return tight(path)[1]
    with Image.open(path) as im:
        return im.size


def image_path(kind, ref):
    p = os.path.join(IMG, ref + ".png") if kind == "layout" else os.path.join(HERE, ref)
    if not os.path.exists(p):
        sys.exit("missing image %s: run make_final_figs.py / make_fig_final.py first" % p)
    return dark(p)


def add_pic(s, path, x, y, w=None, h=None):
    """A picture at its own aspect; a layout export goes in tightened (tight())."""
    px_w, px_h = png_size(path)
    if w is None:
        w = int(h * px_w / px_h)
    if h is None:
        h = int(w * px_h / px_w)
    src = io.BytesIO(tight(path)[0]) if (path in _TIGHT or is_layout(path)) else path
    if light(path):                          # a figure left white on purpose (make_final_dark.py) sits on a white mat
        shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x - MAT, y - MAT, w + 2 * MAT, h + 2 * MAT, WHITE, round_=0.02)
    s.shapes.add_picture(src, Emu(x), Emu(y), Emu(w), Emu(h))
    return w, h


MAT = 6 * PT                                 # the white margin round a light-ground figure (KB §69.186)
_LIGHT = {}


def light(path):
    """True for a white-ground export: its corner pixel near white. Its page edge then reads as a frame, not a cut."""
    if path not in _LIGHT:
        im = Image.open(io.BytesIO(_TIGHT[path][0]) if path in _TIGHT else path)   # a crop lives in memory
        _LIGHT[path] = min(im.convert("RGB").getpixel((2, 2))) > 235
    return _LIGHT[path]


def below(s, f, y):
    """Takeaways under a picture. The KB § in f["source"] is not printed (KB §69.9)."""
    bullets(s, f["points"], size=14, top=y, height=BOTTOM - y, space=4)


CAP_LINE = 16 * PT                           # a 12 pt caption's line
SCALE_H = 24 * PT                            # scale_bar()'s height: its labels over the bar


def frame_stack(s, f, m):
    """A tall layout's frames (A over B) cut from its __map export, each under its title as a 12 pt caption, all at
    one scale, filling FIG_H (KB §69.210; the 9 pt titles were baked in). f["frames"]: (box in the export's pixels,
    caption). Returns the column's width, the last frame's box (x, y, w, h) and the slide EMU per export pixel."""
    boxes, caps = [b for b, _ in f["frames"]], [c for _, c in f["frames"]]
    wide = max(b[2] - b[0] for b in boxes)
    tall = float(sum(b[3] - b[1] for b in boxes))
    gap = 10 * PT

    def caps_h(k):
        return sum(text_lines(c, wide * k, 12) * CAP_LINE + 2 * PT for c in caps)
    k = FIG_H / tall
    for _ in range(4):                       # the captions' lines depend on the width, the width on their room
        k = (FIG_H - caps_h(k) - gap * (len(boxes) - 1)) / tall
    assert caps_h(k) + k * tall + gap * (len(boxes) - 1) <= FIG_H + PT, f["title"]
    y, last = BODY_Y, None
    for b, c in zip(boxes, caps):
        n = text_lines(c, wide * k, 12)
        line(s, MARGIN, y - 2 * PT, int(wide * k), n * CAP_LINE + 2 * PT, c, 12, color=INK)
        y += n * CAP_LINE + 2 * PT
        fw, fh = add_pic(s, cropped(m, b), MARGIN, y, w=int((b[2] - b[0]) * k))
        last = (MARGIN, y, fw, fh)
        y += fh + gap
    return int(wide * k), last, k


def frame_row(s, f, p, height):
    """A sheet's frames side by side at one scale, centred, each under its title as a 12 pt caption, all within
    `height` (KB §69.210; slide 43's 9 pt area titles were baked in). f["frames"]: (box in p's pixels, caption).
    Returns the y under the frames."""
    gap = 16 * PT
    top = CAP_LINE + 2 * PT
    k = (height - top) / float(max(b[3] - b[1] for b, _ in f["frames"]))
    k = min(k, (CONTENT_W - gap * (len(f["frames"]) - 1)) / float(sum(b[2] - b[0] for b, _ in f["frames"])))
    x = MARGIN + (CONTENT_W - k * sum(b[2] - b[0] for b, _ in f["frames"]) - gap * (len(f["frames"]) - 1)) / 2.0
    bottom = BODY_Y
    for b, c in f["frames"]:
        fw = int((b[2] - b[0]) * k)
        assert text_lines(c, fw, 12) == 1, (f["title"], c)
        line(s, int(x), BODY_Y - 2 * PT, fw, top, c, 12, color=INK)
        _, fh = add_pic(s, cropped(p, b), int(x), BODY_Y + top, w=fw)
        bottom = max(bottom, BODY_Y + top + fh)
        x += fw + gap
    return bottom


def frame_grid(s, f, p, height, centre=False):
    """A sheet's frames in a grid (f["grid_cols"] across, 2 by default) at one scale, each under its title as a
    12 pt caption, all within `height`; the sheet's key (slide text) beside the top row and its scale bar beside the
    bottom one, where it has them (KB §69.211: layout 15's 9 pt titles, drawn lAv swatch and scale bar on slides 4
    and 33; layout 20's titles and key on 41; layout 22's titles on 46). f["frames"]: (box in p's pixels, caption);
    f["grid_side"]: the key column's width, pt. A light frame keeps its white mat clear of the captions. Returns the
    width and height taken (to the last frame's foot, its mat aside)."""
    boxes = [b for b, _ in f["frames"]]
    cols = f.get("grid_cols", 2)
    rows = -(-len(boxes) // cols)
    pad = MAT if light(cropped(p, boxes[0])) else 0
    gap, top = 12 * PT + pad, CAP_LINE + 2 * PT + pad
    col_px = [max(b[2] - b[0] for b in boxes[c::cols]) for c in range(cols)]
    row_px = [max(b[3] - b[1] for b in boxes[r * cols:(r + 1) * cols]) for r in range(rows)]
    k = (height - rows * top - (rows - 1) * gap) / float(sum(row_px))
    k = min(k, (CONTENT_W - (cols - 1) * gap - 2 * pad) / float(sum(col_px)))   # never wider than the content
    x0 = MARGIN
    if centre:                               # a wide sheet across the slide, centred as a wide figure (slide 10)
        x0 += (CONTENT_W - sum(int(w * k) for w in col_px) - (cols - 1) * gap - 2 * pad) // 2
    xs = [x0 + pad + sum(int(w * k) + gap for w in col_px[:c]) for c in range(cols)]
    ys = [BODY_Y + sum(top + int(h * k) + gap for h in row_px[:r]) for r in range(rows)]
    for i, (b, c) in enumerate(f["frames"]):
        x, y = xs[i % cols], ys[i // cols]
        fw = int((b[2] - b[0]) * k)
        assert text_lines(c, fw, 12) == 1, (f["title"], c)
        line(s, x, y - 2 * PT, fw, CAP_LINE + 2 * PT, c, 12, color=INK)
        add_pic(s, cropped(p, b), x, y + top, w=fw, h=int((b[3] - b[1]) * k))
    w = xs[-1] + int(col_px[-1] * k) + pad - x0
    foot = ys[-1] + top + int(row_px[-1] * k)
    if f.get("key"):
        cx, cw = MARGIN + w + 16 * PT, f["grid_side"] * PT
        room = foot - (SCALE_H + 10 * PT if f.get("scale") else 0)
        assert map_key(s, f["key"], cx, BODY_Y + top, cw, draw=False) <= room, f["title"]
        map_key(s, f["key"], cx, BODY_Y + top, cw)
        if f.get("scale"):               # the bar serves every frame (one extent), so it has no title
            scale_bar(s, cx, foot - SCALE_H, (f["scale"]["px"][1] - f["scale"]["px"][0]) * k, f["scale"]["km"],
                      title=None)
        w = int(cx + cw - MARGIN)
    return int(w), int(foot - BODY_Y)


def scale_bar(s, x, y, length, km, size=11, title="Scale of B"):
    """A layout's scale bar as shapes (KB §69.210): `km` = (divisions, km in each) from its script, `length` the
    bar's length on the slide (its length in the export times the frame's scale); alternate divisions filled, a
    label at each division, as the export's 'Double Alternating Scale Bar' with labels at divisions; its title
    beside the bar, so it takes two lines' height (SCALE_H) and a key fits above it beside frame B."""
    n, step = km
    seg = length / float(n)
    for i in range(n + 1):
        lab = "%g" % (i * step) + (" km" if i == n else "")
        lx = x + i * seg - (0 if i == 0 else text_width("%g" % (i * step), size) / 2.0)
        line(s, int(lx), int(y), int(text_width(lab, size) + 4 * PT), 14 * PT, lab, size, color=INK)
    by = y + 16 * PT
    for i in range(n):
        seg_sh = shape(s, MSO_SHAPE.RECTANGLE, int(x + i * seg), int(by), int(seg), int(7 * PT),
                       WHITE if i % 2 == 0 else NAVY)
        seg_sh.line.color.rgb = WHITE
        seg_sh.line.width = Emu(int(1.0 * PT))
    if title:                                # none where the bar serves every frame (frame_grid's, one extent)
        line(s, int(x + length + 8 * PT), int(by - 3.5 * PT), 80 * PT, 14 * PT, title, size, bold=True, color=INK)
    return y + SCALE_H


def split_legend(s, f, path):
    """If make_interim_figs.py wrote <layout>__map.png and __legend.png, use them: the map
    across the full width, the takeaways under it on the left, the legend on the right."""
    base = os.path.join(IMG, os.path.basename(path)[:-4])
    m, lg = base + "__map.png", base + "__legend.png"
    if not (os.path.exists(m) and os.path.exists(lg)):
        return False
    m, lg = dark(m), dark(lg)
    px_w, px_h = png_size(m)
    if f.get("map_left"):                    # a tall map (16, 17: frame A over frame B): map left at full
        fb = None                            # height; takeaways, then the legend, on the right
        if f.get("frames"):                  # the frames cut free of their titles and scale bar (KB §69.210)
            w, fb, k = frame_stack(s, f, m)
            sb_y = fb[1] + fb[3] - SCALE_H   # B's scale bar beside its foot, where the export had it
            scale_bar(s, fb[0] + fb[2] + 24 * PT, sb_y, (f["scale"]["px"][1] - f["scale"]["px"][0]) * k,
                      f["scale"]["km"])
        else:
            w, h = add_pic(s, m, MARGIN, BODY_Y, h=FIG_H)
        x = MARGIN + w + 24 * PT
        tw = RIGHT - x
        ph = f.get("points_h", 176) * PT     # points_h (pt): more room when the takeaways run long
        lw_px, lh_px = png_size(lg)
        if f.get("legend_xy"):               # legend_xy (pt: x, y, width): the legend in the free room beside
            lx, ly, lw = [v * PT for v in f["legend_xy"]]   # frame B, the column all the tiles' (KB §69.192)
            if fb:                           # with frames, beside frame B's top, clear of its scale bar
                lx, ly = fb[0] + fb[2] + 24 * PT, fb[1]
                assert lx + lw <= x - 18 * PT, (f["title"], (lx + lw) / PT, x / PT)
                assert map_key(s, f["key"], lx, ly, lw, draw=False) <= sb_y - 10 * PT, f["title"]
            if f.get("key"):                 # the legend as slide text (KB §69.209)
                map_key(s, f["key"], lx, ly, lw)
            else:
                add_pic(s, lg, lx, ly, w=lw, h=int(lw * lh_px / lw_px))
            ph = FIG_H
        if f.get("tiles"):                   # number tiles above the legend, two to a row where they fit (KB §69.192)
            cols = f.get("tile_cols") or (2 if tw >= 300 * PT else 1)   # tile_cols: two tiles stacked (KB §69.215)
            rows = -(-len(f["tiles"]) // cols)
            stat_tiles(s, f["tiles"], x, BODY_Y, tw, cols, (ph - (rows - 1) * 12 * PT) // rows)
        else:
            bullets(s, f["points"], size=14, top=BODY_Y, height=ph, space=6, left=x, width=tw)
        if f.get("legend_xy"):
            return True
        y = BODY_Y + ph + 8 * PT
        if f.get("key"):                     # the legend as slide text under the tiles (KB §69.209)
            map_key(s, f["key"], x, y + 6 * PT, min(tw, f.get("key_w", 330) * PT))
            return True
        lh = BODY_Y + FIG_H - y
        lw = min(int(lh * lw_px / lh_px), tw, int(lw_px * LEGEND * 1.6))   # larger beside a tall map (KB §69.172)
        add_pic(s, lg, x, y + (lh - int(lw * lh_px / lw_px)) // 2, w=lw, h=int(lw * lh_px / lw_px))
        return True
    w = CONTENT_W
    h = int(w * px_h / px_w)
    cap = f.get("map_h", 0) * PT or WIDE_MAX_H   # map_h (pt): a lower cap, when the legend is tall
    if h > cap:
        h = cap
        w = int(h * px_w / px_h)
    if f.get("legend_beside"):               # a squarish map (09): map left, the legend in the room to its right,
        add_pic(s, m, MARGIN, BODY_Y, w=w, h=h)   # the takeaways full width beneath (KB §69.16)
        x = MARGIN + w + 24 * PT
        lw_px, lh_px = png_size(lg)
        lw = min(RIGHT - x, lw_px * LEGEND, int(h * lw_px / lh_px))
        add_pic(s, lg, x, BODY_Y, w=lw, h=int(lw * lh_px / lw_px))
        below(s, f, BODY_Y + h + 12 * PT)
        return True
    add_pic(s, m, MARGIN + (CONTENT_W - w) // 2, BODY_Y, w=w, h=h)
    y = BODY_Y + h + 12 * PT
    room = BOTTOM - y                        # height left above the footer
    if f.get("key"):                         # the legend as slide text, right of the tiles (KB §69.209)
        lw = f.get("key_w", 300) * PT
        kh = map_key(s, f["key"], RIGHT - lw, y, lw, draw=False) - y
        map_key(s, f["key"], RIGHT - lw, y + max(0, (room - kh) // 2), lw)
        assert kh <= room, (f["title"], kh / PT, room / PT)
    else:
        lw_px, lh_px = png_size(lg)
        max_w = 300 * PT
        if lw_px > 3 * lh_px:                # one wide row of items: regrouped to fit the room (KB §69.16)
            lg = restack(lg, room / float(PT), max_w / float(PT))
            lw_px, lh_px = png_size(lg)
        lw = min(int(room * lw_px / lh_px), max_w, lw_px * LEGEND)
        lh = int(lw * lh_px / lw_px)
        add_pic(s, lg, RIGHT - lw, y, w=lw, h=lh)
    if f.get("tiles"):                       # number tiles in a row left of the legend (KB §69.192)
        stat_tiles(s, f["tiles"], MARGIN, y, CONTENT_W - lw - 18 * PT, len(f["tiles"]), min(room, 150 * PT))
    else:
        bullets(s, f["points"], size=14, top=y, height=room, space=4, width=CONTENT_W - lw - 18 * PT)
    return True


def figure_slide(prs, f):
    s = new(prs, f["title"], f.get("group"))
    if f.get("verdict"):                     # the hypothesis slides: the answer on the kicker's line
        pill(s, f["verdict"])
    if f.get("hyp"):                         # a slide that tests a hypothesis wears its verdict board chip (KB §69.189)
        verdict_chip(s, f["hyp"])
    if f.get("chart"):                       # a chart drawn as shapes, not a picture of one (KB §69.203)
        return chart_slide(s, f)
    paths = [image_path(k, r) for k, r in f["images"]]
    if f.get("map_only"):                    # a layout's map without its legend (make_interim_figs.py's __map export),
        paths = [dark(os.path.join(IMG, os.path.basename(p)[:-4] + "__map.png")) if m else p   # its legend set as
                 for p, m in zip(paths, f["map_only"])]                                      # slide text (§69.209)
    if f.get("crop"):                        # crop: one box per image, or None to keep it whole
        paths = [cropped(p, b) if b else p for p, b in zip(paths, f["crop"])]
    if len(paths) == 1:
        px_w, px_h = png_size(paths[0])
        aspect = px_w / float(px_h)
        side_h = f.get("side_h", 0) * PT or FIG_H   # side_h (pt): a wide figure drawn left at this height
        if side_h * aspect <= SIDE_MAX_W or f.get("side_h"):   # a tall figure: figure left, takeaways right
            if f.get("frames"):               # a 2 × 2 sheet's frames, titles, key and scale bar as slide text (§69.211)
                w, fh = frame_grid(s, f, paths[0], side_h)
            else:
                w, fh = add_pic(s, paths[0], MARGIN, BODY_Y, h=side_h)
            x = MARGIN + w + 24 * PT
            tw = RIGHT - x
            if f.get("tiles") or f.get("compare") or f.get("timeline") or f.get("side_keys"):   # beside the
                y = BODY_Y                                                    # figure, points beneath (§69.187)
                for k in f.get("side_keys", []):   # keys at the column's head (KB §69.212)
                    y = map_key(s, k, x, y, min(tw, 330 * PT)) + 18 * PT
                if f.get("timeline"):         # a reading's history as dated steps (KB §69.194)
                    y = timeline(s, f["timeline"], x, y + 6 * PT, tw) + 10 * PT
                if f.get("tiles"):
                    cols = f.get("tile_cols", 2)   # tile_cols: 1 beside a wide figure (KB §69.192)
                    rows = -(-len(f["tiles"]) // cols)
                    alone = not f.get("compare") and not f["points"] and not f.get("timeline")
                    y = stat_tiles(s, f["tiles"], x, y, tw, cols,
                                   (fh - (rows - 1) * 12 * PT) // rows if alone else None) + 6 * PT
                if f.get("compare"):
                    y = compare_panel(s, f["compare"], x, y, tw) + 10 * PT
                for k in f.get("after_keys", []):   # a key under them: slide 46's colour scale (KB §69.212)
                    y = map_key(s, k, x, y + 8 * PT, tw) + 10 * PT
                if f.get("answer"):           # the takeaway in the answer band of slides 33 and 36 (KB §69.195)
                    foot = BODY_Y + fh + (MAT if light(paths[0]) else 0)   # its foot on the figure's (or its mat's)
                    bh = min(foot - y, 84 * PT)
                    band = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, foot - bh, tw, bh, mix(TINT, BLUE, 0.55),
                                 round_=0.12)
                    say(band, f["answer"], 15, color=WHITE, align=PP_ALIGN.CENTER)   # centred, as the author set it (KB §69.200)
                    band.text_frame.margin_left = band.text_frame.margin_right = Emu(18 * PT)
                if f["points"]:
                    bullets(s, f["points"], size=15 if tw > 300 * PT else 14, top=y, height=BOTTOM - y, space=10,
                            left=x, width=tw)
            else:
                bullets(s, f["points"], size=15 if tw > 300 * PT else 14, top=BODY_Y + 8 * PT,
                        height=320 * PT, space=12, left=x, width=tw)
        elif not f.get("whole") and split_legend(s, f, paths[0]):   # map full width; takeaways and legend beneath
            pass                             # (whole: a light-ground export placed as it is, KB §69.161)
        else:                                # a wide figure: full width, takeaways beneath
            w = CONTENT_W
            h = int(w / aspect)
            cap = f.get("map_h", 0) * PT or WIDE_MAX_H   # map_h (pt): taller, when the takeaways are few
            if h > cap:
                h = cap
                w = int(h * aspect)
            if f.get("frames") and f.get("grid_cols"):   # a 2 × 2 sheet's frames under captions (KB §69.213)
                h = frame_grid(s, f, paths[0], cap, centre=True)[1]
            elif f.get("frames"):             # frames side by side, their titles as captions (KB §69.210)
                h = frame_row(s, f, paths[0], cap) - BODY_Y
            else:
                add_pic(s, paths[0], MARGIN + (CONTENT_W - w) // 2, BODY_Y, w=w, h=h)
            y = BODY_Y + h + 12 * PT + (MAT if light(paths[0]) else 0)
            if f.get("key"):                  # its legend as slide text under it, as wide as the tiles (KB §69.209)
                y = map_key(s, f["key"], MARGIN, y - 2 * PT, CONTENT_W) + 8 * PT
            if f.get("tiles"):                # a row of number tiles under the chart (KB §69.187)
                tile_row(s, f["tiles"], y)
            else:
                below(s, f, y)
    elif f.get("grid"):                      # columns of stacked frames, each with its key, tiles beside (KB §69.209)
        cols = f["grid"]
        per = len(paths) // cols
        caps = f.get("captions") or [None] * len(paths)
        keys = f.get("col_keys") or [None] * cols
        tile_w = f.get("tile_w", 0) * PT
        gx, gap, cap_line = 24 * PT, 10 * PT, 16 * PT
        avail = CONTENT_W - (tile_w + 24 * PT if tile_w else 0)
        cw = (avail - gx * (cols - 1)) / float(cols)

        cap_n = [max(text_lines(caps[c * per + j], cw - 8 * PT, 12) if caps[c * per + j] else 0 for c in range(cols))
                 for j in range(per)]        # a caption row as tall as its longest, so the frames line up across

        def cap_lines(i):
            return cap_n[i % per]

        def col_h(c, pw):
            idx = range(c * per, (c + 1) * per)
            h = sum(pw * png_size(paths[i])[1] / float(png_size(paths[i])[0]) for i in idx)
            h += sum(cap_lines(i) * cap_line + 2 * PT for i in idx if cap_lines(i)) + gap * (per - 1)
            return h + (8 * PT + map_key(s, keys[c], 0, 0, cw, draw=False) if keys[c] else 0)
        pw = cw                              # a frame narrower than its column only if the columns would not fit
        while max(col_h(c, pw) for c in range(cols)) > BOTTOM - BODY_Y:
            pw -= 4 * PT
        for c in range(cols):
            x, y = MARGIN + c * (cw + gx), BODY_Y
            for i in range(c * per, (c + 1) * per):
                if cap_lines(i):
                    n = cap_lines(i)
                    if caps[i]:
                        line(s, x, y - 2 * PT, int(cw), n * cap_line + 2 * PT, caps[i], 12, color=INK)
                    y += n * cap_line + 2 * PT
                _, h = add_pic(s, paths[i], x, y, w=int(pw))
                y += h + gap
            if keys[c]:
                map_key(s, keys[c], x, y - gap + 8 * PT, cw)
        if f.get("tiles"):
            tx = MARGIN + avail + 24 * PT
            n = len(f["tiles"])
            stat_tiles(s, f["tiles"], tx, BODY_Y, RIGHT - tx, 1, (BOTTOM - BODY_Y - (n - 1) * 12 * PT) // n)
    elif f.get("stack"):                     # figures stacked in the left column, takeaways right (KB §69.169)
        gap = 10 * PT + (MAT if any(light(p) for p in paths) else 0)   # room for a white mat
        aspects = [png_size(p)[0] / float(png_size(p)[1]) for p in paths]
        caps = f.get("captions") or [None] * len(paths)   # captions: slide text over a picture cut free of its own
        cap_h = 18 * PT                                   # small labels (KB §69.195)
        below_key = f.get("key") and f.get("key_at") != "beside"   # a key under the stack takes from its room
        w = f["stack"] * PT
        for _ in range(3):                   # the key's height depends on the width it gets, and that on the key
            kh = (map_key(s, f["key"], 0, 0, w, draw=False) + 8 * PT) if below_key else 0
            room = FIG_H - gap * (len(paths) - 1) - cap_h * sum(1 for c in caps if c) - kh
            w = min(f["stack"] * PT, int(room / sum(1 / a for a in aspects)))
        y = BODY_Y
        for p, c in zip(paths, caps):
            if isinstance(c, tuple):         # (left, right): a colour bar's two ends, over its ends (KB §69.214)
                line(s, MARGIN, y - 2 * PT, w, cap_h, c[0], 12, color=INK)
                line(s, MARGIN, y - 2 * PT, w, cap_h, c[1], 12, color=INK, align=PP_ALIGN.RIGHT)
                y += cap_h
            elif c:
                line(s, MARGIN, y - 2 * PT, w, cap_h, c, 12, color=INK)
                y += cap_h
            _, h = add_pic(s, p, MARGIN, y, w=w)
            y += h + gap
        if below_key:                        # the last picture's legend as slide text under it (KB §69.209)
            y = map_key(s, f["key"], MARGIN, y - gap + 8 * PT, w) + gap
        x = MARGIN + w + 24 * PT
        top = BODY_Y
        if f.get("key_at") == "beside":      # the key heads the right column, the tiles under it (KB §69.209)
            top = map_key(s, f["key"], x, BODY_Y, RIGHT - x) + 14 * PT
        if f.get("tiles"):                   # number tiles in one column beside the stack, its height (KB §69.191)
            n = len(f["tiles"])
            stat_tiles(s, f["tiles"], x, top, RIGHT - x, 1, (y - gap - top - (n - 1) * 12 * PT) // n)
        else:
            bullets(s, f["points"], size=15 if RIGHT - x > 300 * PT else 14, top=BODY_Y + 8 * PT,
                    height=BOTTOM - BODY_Y - 8 * PT, space=10, left=x, width=RIGHT - x)
    else:                                    # figures side by side, takeaways beneath
        gap = 16 * PT
        w = int((CONTENT_W - gap * (len(paths) - 1)) / len(paths))
        caps = f.get("captions") or [None] * len(paths)   # captions over pictures cut free of their own (KB §69.201)
        top = BODY_Y + (18 * PT if any(caps) else 0)
        h = 0
        for i, (p, c) in enumerate(zip(paths, caps)):
            if c:
                line(s, MARGIN + i * (w + gap), BODY_Y - 2 * PT, w, 18 * PT, c, 12, color=INK)
            h = max(h, add_pic(s, p, MARGIN + i * (w + gap), top, w=w)[1])   # the tallest, not the last
        y = top + h + 12 * PT + (MAT if any(light(p) for p in paths) else 0)
        if f.get("keys"):                    # each picture's legend as slide text under it (KB §69.201)
            y = max(key(s, items, MARGIN + i * (w + gap), top + h + 8 * PT, w, cols)
                    for i, (cols, items) in enumerate(f["keys"])) + 10 * PT
        if f.get("tiles"):                   # a row of number tiles under the figures (KB §69.191)
            tile_row(s, f["tiles"], y)
        else:
            below(s, f, BODY_Y + h + 12 * PT)
    for sh in s.shapes:                      # alt text: the slide's title, not the image's file name (KB §69.9)
        if sh.shape_type == 13:
            sh._element.nvPicPr.cNvPr.set("descr", f["title"])
    return s


GROUND = RGBColor(0xC8, 0xC8, 0xC8)         # a key chip's ground: the maps' grey hillshade, so dark symbols show


def text_lines(text, width, size, bold=False):
    """How many lines text takes in a box of this width (mars_theme's text boxes have no insets; text_width matched
    the exported PDF to within 1 % on KB §69.209's key labels)."""
    return max(1, int(math.ceil(text_width(text, size, bold=bold) / float(width) - 0.02)))


def map_key(s, spec, x, y, w, draw=True, size=11):
    """A map's legend as slide text (KB §69.209), its items from the figure script (final.py's key dicts): a title,
    items in cols columns (across, or down the columns with down), each label beside one or more chips (fill;
    outline, line or dot on the map's grey ground; chip: their width, pt), a note under. Measures without drawing
    when draw is False. Returns the y under it."""
    # a number keeps its unit and "≥" its number on their line, as in the tiles (slide 43 broke "≥ 1 / km", §69.210)
    # and a hyphenated word stays whole ("lava-flow" broke at its hyphen on slide 9, §69.211)
    items = [(HYPHEN.sub("\u2011", UNIT.sub("\u00a0", GE.sub("\\1\u00a0", lab))), sw) for lab, sw in spec["items"]]
    if spec.get("iou"):                      # make_fig_map_agreement.py's legend: each class with its IoU
        iou = _log("map_agreement_v3.json")[spec["iou"]]["classes"]
        items = [("%s  %.2f" % (lab, iou[lab]["iou"] or 0) if lab in iou else lab, sw) for lab, sw in items]
    cols = spec.get("cols", 1)
    cw = w / float(cols)
    chip_w, chip_h, line_h = spec.get("chip", 22) * PT, 12 * PT, 13.5 * PT
    nsw = max(len(sw) for _, sw in items)
    lab_x = nsw * (chip_w + 4 * PT) + 4 * PT
    lab_w = cw - lab_x - 4 * PT             # the label box: its text measured against this width
    for label, _ in items:                   # no word wider than its label box (slide 26's key, set two columns in
        for word in label.split(" "):        # 186 pt, broke "Norma / l / Groun / d", KB §69.215)
            assert text_width(word, size, bold=False) <= lab_w - 2 * PT, (spec.get("title"), word, lab_w / PT)
    if spec.get("title"):
        n = text_lines(spec["title"], w - 4 * PT, size, True)
        if draw:
            line(s, x, y, w, n * line_h + 2 * PT, spec["title"], size, bold=True, color=INK)
        y += n * line_h + 4 * PT
    lines = text_lines
    nrows = -(-len(items) // cols)
    order = ([(k % nrows, k // nrows) for k in range(len(items))] if spec.get("down")
             else [(k // cols, k % cols) for k in range(len(items))])
    heights = [16 * PT] * nrows
    for (r, _), (label, _) in zip(order, items):
        heights[r] = max(heights[r], lines(label, lab_w, size) * line_h + 3 * PT)
    tops = [y + sum(heights[:r]) for r in range(nrows)]
    if draw:
        for (r, c), (label, swatches) in zip(order, items):
            cx, cy = x + c * cw, tops[r] + (min(heights[r], 16 * PT) - chip_h) / 2.0
            for j, sw in enumerate(swatches):
                if sw is None:               # no symbol of this kind for the item: its place left empty (§69.211)
                    continue
                rgb, kind = RGBColor(*sw[0]), sw[1]
                sx = int(cx + j * (chip_w + 4 * PT))
                chip = shape(s, MSO_SHAPE.RECTANGLE, sx, int(cy), int(chip_w), int(chip_h),
                             rgb if kind == "fill" else GROUND)
                chip.line.color.rgb = MUTED
                chip.line.width = Emu(int(0.5 * PT))
                wd = sw[2] if len(sw) > 2 else 1.5
                if kind == "outline":        # a polygon's edge in its colour
                    o = shape(s, MSO_SHAPE.RECTANGLE, sx + int(4 * PT), int(cy + 3 * PT), int(chip_w - 8 * PT),
                              int(chip_h - 6 * PT), None)
                    o.line.color.rgb = rgb
                    o.line.width = Emu(int(max(1.25, wd) * PT))
                elif kind == "line":         # a line's colour and weight, as the script draws it
                    rule(s, sx + 2 * PT, cy + chip_h / 2.0, sx + chip_w - 2 * PT, cy + chip_h / 2.0, rgb,
                         max(1.0, min(wd, 6.0)))
                elif kind == "dot":          # its third value, if any, the symbol's size in pt (graduated sizes)
                    d = (sw[2] if len(sw) > 2 else 5) * PT
                    shape(s, MSO_SHAPE.OVAL, int(sx + chip_w / 2 - d / 2), int(cy + chip_h / 2 - d / 2),
                          int(d), int(d), rgb)
                elif kind == "ring":         # a point drawn as a circle's edge: (rgb, "ring", width, size pt)
                    d = (sw[3] if len(sw) > 3 else 9) * PT
                    o = shape(s, MSO_SHAPE.OVAL, int(sx + chip_w / 2 - d / 2), int(cy + chip_h / 2 - d / 2),
                              int(d), int(d), None)
                    o.line.color.rgb = rgb
                    o.line.width = Emu(int(wd * PT))
            tf = textbox(s, int(cx + lab_x), int(tops[r]), int(lab_w), int(heights[r]),
                         anchor=MSO_ANCHOR.TOP)
            p = tf.paragraphs[0]
            no_bullet(p)
            p.line_spacing = 0.95
            style(p.add_run(), size, color=INK).text = label
    y = tops[-1] + heights[-1]
    if spec.get("note"):
        n = lines(spec["note"], w - 4 * PT, 10.5)
        if draw:
            line(s, x, y + 4 * PT, w, n * 13 * PT + 2 * PT, spec["note"], 10.5, color=MUTED)
        y += 6 * PT + n * 13 * PT
    return y


def key(s, items, x, y, w, cols, size=10.5):
    """A legend as slide text (KB §69.201): a swatch and its label per item, cols to a row, read across. items:
    (label, (r, g, b)), or (label, None) for no colour, an outlined swatch. Returns the y under the last row."""
    rh, sw = 15 * PT, 11 * PT
    cw = w // cols
    for k, (label, rgb) in enumerate(items):
        cx, cy = x + (k % cols) * cw, y + (k // cols) * rh
        sq = shape(s, MSO_SHAPE.RECTANGLE, cx, cy + (rh - sw) // 2, sw, sw, RGBColor(*rgb) if rgb else None)
        if rgb is None:
            sq.line.color.rgb = MUTED
            sq.line.width = Emu(int(0.75 * PT))
        middle(s, cx + sw + 6 * PT, cy, cw - sw - 10 * PT, rh, label, size, color=INK)
    return y + -(-len(items) // cols) * rh


def mix(a, b, t):
    return RGBColor(*[int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3)])


def issue_cards(s, items, cols, top, h, size):
    gap = 14 * PT
    cw = int((CONTENT_W - (cols - 1) * gap) / cols)
    for k, (label, body) in enumerate(items):
        x = MARGIN + (k % cols) * (cw + gap)
        y = top + (k // cols) * (h + gap)
        card(s, x, y, cw, h)
        tf = textbox(s, x + 16 * PT, y + 12 * PT, cw - 32 * PT, h - 20 * PT)
        p = tf.paragraphs[0]
        no_bullet(p)
        style(p.add_run(), size + 1, bold=True, color=SKY).text = label
        p = tf.add_paragraph()
        no_bullet(p)
        p.space_before = Emu(3 * PT)
        style(p.add_run(), size, color=INK).text = body


# ------------------------------------------------------------ drawn slides: a picture where a table or cards stood
# (KB §69.185). Native shapes, so they stay sharp and on the deck's palette; every word and number from final.py.
NO, YES, PART = RGBColor(0xF0, 0x7A, 0x5E), RGBColor(0x5C, 0xC5, 0x8A), RGBColor(0xE8, 0xB6, 0x4C)
STATUS = {"no": (NO, "✗"), "yes": (YES, "✓"), "part": (PART, "◐")}   # a verdict: colour, glyph and word, never colour alone
LAYER = {"vis": RGBColor(0xE3, 0xB3, 0x7A), "day": RGBColor(0xF2, 0x99, 0x4A), "night": RGBColor(0x6F, 0xA8, 0xDC),
         "dem": RGBColor(0x7C, 0xC4, 0x9A), "index": RGBColor(0xB8, 0x9B, 0xE0)}
GREY = mix(TINT, MUTED, 0.25)                # trained-on blocks: dim, so the held-out ones stand out
EMPTY = mix(NAVY, TINT, 0.45)
RAINBOW = [(0, "7F4FE0"), (20, "3D7BFF"), (45, "39C06A"), (65, "F2D53C"), (82, "F08A2C"), (100, "E0413A")]


def rule(s, x1, y1, x2, y2, color, width=1.0, dash=False, arrow=False):
    """A straight line in pt-scaled EMU; arrow: a triangle at its end."""
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Emu(int(x1)), Emu(int(y1)), Emu(int(x2)), Emu(int(y2)))
    c.line.color.rgb = color
    c.line.width = Emu(int(width * PT))
    if dash:
        c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    if arrow:
        etree.SubElement(c.line._get_or_add_ln(), "{%s}tailEnd" % A, type="triangle", w="med", len="med")
    return c


def outline(s, x, y, w, h, color, width=1.5, dash=False):
    sh = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, None, round_=0.08)
    sh.line.fill.solid()
    sh.line.fill.fore_color.rgb = color
    sh.line.width = Emu(int(width * PT))
    if dash:
        sh.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    return sh


def gradient(sh, stops, angle=0):
    """A linear gradient fill: stops are (percent, hex)."""
    spPr = sh._element.spPr
    for tag in ("noFill", "solidFill", "gradFill"):
        for el in spPr.findall("{%s}%s" % (A, tag)):
            spPr.remove(el)
    g = etree.Element("{%s}gradFill" % A, rotWithShape="1")
    lst = etree.SubElement(g, "{%s}gsLst" % A)
    for pos, hexc in stops:
        etree.SubElement(etree.SubElement(lst, "{%s}gs" % A, pos=str(int(pos * 1000))), "{%s}srgbClr" % A, val=hexc)
    etree.SubElement(g, "{%s}lin" % A, ang=str(angle * 60000), scaled="0")
    spPr.find("{%s}prstGeom" % A).addnext(g)
    return sh


def say(sh, text, size, color=NAVY, bold=True, align=PP_ALIGN.CENTER, font=None):
    """Text inside a shape, centred both ways."""
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Emu(4 * PT)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    no_bullet(p)
    style(p.add_run(), size, bold=bold, color=color, **({"font": font} if font else {})).text = text
    return sh


def middle(s, x, y, w, h, text, size, color=INK, bold=False):
    """One paragraph, vertically centred in its box."""
    tf = textbox(s, x, y, w, h, anchor=MSO_ANCHOR.MIDDLE)
    p = tf.paragraphs[0]
    no_bullet(p)
    style(p.add_run(), size, bold=bold, color=color).text = text
    return tf


def head(s, x, y, w, text):
    """A panel's letter and name, as the figures' panel titles."""
    return line(s, x, y, w, 16 * PT, text, 12, bold=True, color=SKY)


def thumb(path, box, w, h):
    """A picture cut to box and then to the aspect w:h about its centre, in memory like cropped()."""
    key = "%s|thumb%s" % (path, box)
    if key not in _TIGHT:
        im = Image.open(path).convert("RGB").crop(box)
        a, (iw, ih) = w / float(h), im.size
        if iw / float(ih) > a:
            nw = int(ih * a)
            im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
        else:
            nh = int(iw / a)
            im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
        buf = io.BytesIO()
        im.save(buf, "PNG")
        _TIGHT[key] = (buf.getvalue(), im.size)
    return key


def layers_slide(prs, group):
    """The five layers: where each sits on the spectrum, its cell to scale and what it sees."""
    title = "Five layers: two wavelengths, three cell sizes"
    s = new(prs, title, group)
    lo, hi = math.log10(0.25), math.log10(40.0)
    xs = lambda um: int(MARGIN + (math.log10(um) - lo) / (hi - lo) * CONTENT_W)
    ax, top = 214 * PT, 150 * PT
    for a, b, name in ((0.38, 0.75, "VISIBLE"), (7.0, 15.0, "THERMAL INFRARED")):
        shape(s, MSO_SHAPE.RECTANGLE, xs(a), top, xs(b) - xs(a), ax - top, TINT)
        line(s, xs(a) + 5 * PT, top + 4 * PT, xs(b) - xs(a), 12 * PT, name, 9.5, bold=True, color=MUTED, spacing=1.2)
    by, bh = 178 * PT, 24 * PT
    gradient(shape(s, MSO_SHAPE.RECTANGLE, xs(0.4), by, xs(0.7) - xs(0.4), bh, WHITE), RAINBOW)
    for k, key in enumerate(("day", "night")):
        shape(s, MSO_SHAPE.RECTANGLE, xs(12.1), by + k * bh // 2, xs(13.0) - xs(12.1), bh // 2, LAYER[key])
    line(s, xs(0.4), 124 * PT, 340 * PT, 18 * PT, F.SPECTRUM["vis"], 13, bold=True, color=WHITE)
    line(s, RIGHT - 360 * PT, 124 * PT, 360 * PT, 18 * PT, F.SPECTRUM["ir"], 13, bold=True, color=WHITE,
         align=PP_ALIGN.RIGHT)
    rule(s, MARGIN, ax, RIGHT, ax, PALE, 1.25)
    for um in (0.3, 1, 3, 10, 30):
        rule(s, xs(um), ax, xs(um), ax + 5 * PT, PALE, 1)
        line(s, xs(um) - 20 * PT, ax + 7 * PT, 40 * PT, 14 * PT, "%g" % um, 10.5, align=PP_ALIGN.CENTER, color=MUTED)
    line(s, RIGHT - 240 * PT, ax + 21 * PT, 240 * PT, 14 * PT, F.SPECTRUM["axis"], 10.5, align=PP_ALIGN.RIGHT,
         color=MUTED, italic=True)
    top, ch, gap = 258 * PT, 240 * PT, 12 * PT
    cw = (CONTENT_W - 4 * gap) // 5
    for k, (name, where, cell, sees, key) in enumerate(F.LAYERS):
        x = MARGIN + k * (cw + gap)
        card(s, x, top, cw, ch)
        shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + 14 * PT, top + 14 * PT, 36 * PT, 5 * PT, LAYER[key], round_=0.5)
        line(s, x + 14 * PT, top + 26 * PT, cw - 28 * PT, 36 * PT, name, 14, bold=True, color=WHITE)
        line(s, x + 14 * PT, top + 64 * PT, cw - 28 * PT, 14 * PT, where, 11.5, color=SKY)
        side, base = int(cell * 0.2 * PT), top + 138 * PT      # 232 m is 46 pt: the cells to scale
        sq = shape(s, MSO_SHAPE.RECTANGLE, x + 14 * PT, base - side, side, side, LAYER[key])
        if key == "vis":
            gradient(sq, RAINBOW, angle=45)
        lx = x + 14 * PT + side + 10 * PT
        line(s, lx, base - 32 * PT, 90 * PT, 16 * PT, "%d m" % cell, 14, bold=True, color=WHITE)
        line(s, lx, base - 15 * PT, 90 * PT, 14 * PT, F.SPECTRUM["cells"], 10.5, color=MUTED)
        line(s, x + 14 * PT, base + 12 * PT, cw - 28 * PT, 84 * PT, sees, 13, color=INK)
    speak(s, title, "§3, §18.3, §20, §24.1")


def dimensions_slide(prs, group):
    """The Ius correlations as a matrix, and the three dimensions they make as a graph whose lines are as thick
    as the correlation."""
    title = "Why fuse them: three independent dimensions"
    s = new(prs, title, group)
    c, D = F.CORRELATION, F.DIMENSIONS
    names = c["bands"]
    head(s, MARGIN, BODY_Y, 400 * PT, D["matrix_head"])
    cell, g = 62 * PT, 3 * PT
    x0, y0 = MARGIN + 86 * PT, BODY_Y + 48 * PT
    for j in range(4):
        line(s, x0 + j * (cell + g), y0 - 20 * PT, cell, 14 * PT, names[j], 11, bold=True, align=PP_ALIGN.CENTER,
             color=PALE)
    for i in range(1, 5):
        y = y0 + (i - 1) * (cell + g)
        line(s, MARGIN, y + cell // 2 - 8 * PT, 80 * PT, 16 * PT, names[i], 11, bold=True, align=PP_ALIGN.RIGHT,
             color=PALE)
        for j in range(i):
            v = c["r"][i][j]
            k = abs(v) ** 1.2
            fill = mix(TINT, BLUE, k)
            sh = shape(s, MSO_SHAPE.RECTANGLE, x0 + j * (cell + g), y, cell, cell, fill)
            say(sh, ("%+.3f" % v).replace("-", MINUS), 13, bold=abs(v) < 0.2,
                color=ink_on(fill) if k > 0.55 else (SKY if abs(v) < 0.2 else INK))
    note(s, "Brighter cells: the two bands repeat each other.", y0 + 4 * (cell + g) + 4 * PT, size=11, w=360 * PT)
    head(s, 470 * PT, BODY_Y, 400 * PT, D["graph_head"])
    pos = [(580, 215, 128), (830, 215, 100), (700, 385, 100)]   # centre x, y and diameter (pt): colour, day, night
    for (a, b), (text, r) in zip(((0, 1), (0, 2), (1, 2)), D["edges"]):
        (x1, y1, _), (x2, y2, _) = pos[a], pos[b]
        rule(s, x1 * PT, y1 * PT, x2 * PT, y2 * PT, PALE, max(1.25, 16 * r))
        mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
        say(shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, int((mx - 40) * PT), int((my - 10) * PT), 80 * PT, 20 * PT, NAVY,
                  round_=0.5), text, 11, color=PALE)
    for (cx, cy, d), key, (name, _) in zip(pos, ("vis", "day", "night"), D["nodes"]):
        say(shape(s, MSO_SHAPE.OVAL, int((cx - d / 2.0) * PT), int((cy - d / 2.0) * PT), d * PT, d * PT, LAYER[key]),
            name, 13, color=NAVY)
    subs = [n[1] for n in D["nodes"]]
    line(s, 470 * PT, 288 * PT, 128 * PT, 34 * PT, subs[0], 11.5, align=PP_ALIGN.RIGHT, color=MUTED)
    line(s, 770 * PT, 272 * PT, 120 * PT, 16 * PT, subs[1], 11.5, align=PP_ALIGN.CENTER, color=MUTED)
    line(s, 760 * PT, 370 * PT, RIGHT - 760 * PT, 34 * PT, subs[2], 11.5, color=MUTED)
    note(s, c["takeaway"], 462 * PT, size=14)
    speak(s, title, "§18.3, §28.10")


def data_slides(prs, group):
    """The bands and their correlations, drawn (KB §69.185; the interim's two tables until then)."""
    layers_slide(prs, group)
    dimensions_slide(prs, group)


def scoring_slide(prs, group):
    """How every score in the classification part is read: the block split as a map, the scores as a confusion
    matrix read by row and by column, four terms beneath (KB §69.162, drawn since KB §69.185)."""
    S = F.SCORING
    s = new(prs, "How the maps are scored", group)
    split = json.load(open(os.path.join(HERE, "logs", "block_split.json"), encoding="utf-8"))["v2"]
    test, train = set(split["test_blocks"]), set(split["train_blocks"])
    head(s, MARGIN, BODY_Y, 440 * PT, S["blocks_head"])
    c, g = int(17.5 * PT), int(1.2 * PT)
    x0, y0 = MARGIN + 34 * PT, BODY_Y + 28 * PT
    for i in range(-12, 12):                 # block "i_j": floor(lon / 15), floor(lat / 15), lon -180..180
        for j in range(-4, 4):
            b = "%d_%d" % (i, j)
            fill = SKY if b in test else (GREY if b in train else EMPTY)
            shape(s, MSO_SHAPE.RECTANGLE, x0 + (i + 12) * c + g, y0 + (3 - j) * c + g, c - 2 * g, c - 2 * g, fill)
    for k, lat in enumerate(("60°N", "0°", "60°S")):
        line(s, MARGIN, y0 + k * 4 * c - 7 * PT, 30 * PT, 14 * PT, lat, 10.5, align=PP_ALIGN.RIGHT, color=MUTED)
    for k, lon in enumerate(("180°W", "90°W", "0°", "90°E", "180°E")):
        line(s, x0 + k * 6 * c - 22 * PT, y0 + 8 * c + 3 * PT, 44 * PT, 14 * PT, lon, 10.5, align=PP_ALIGN.CENTER,
             color=MUTED)
    ly = y0 + 8 * c + 22 * PT
    for k, (fill, text) in enumerate(((SKY, S["test"]), (GREY, S["train"]))):
        x = x0 + k * 210 * PT
        shape(s, MSO_SHAPE.RECTANGLE, x, ly + 1 * PT, 12 * PT, 12 * PT, fill)
        line(s, x + 18 * PT, ly, 190 * PT, 14 * PT, text, 11, color=INK)
    line(s, x0, ly + 24 * PT, 24 * c, 40 * PT, S["blocks_note"], 13, color=INK)

    rx, m = 548 * PT, 46 * PT
    head(s, rx, BODY_Y, RIGHT - rx, S["matrix_head"])
    mx0, my0 = rx + 92 * PT, BODY_Y + 66 * PT
    line(s, mx0, BODY_Y + 23 * PT, 3 * m, 14 * PT, S["cols"] + "  →", 10.5, bold=True, align=PP_ALIGN.CENTER,
         color=MUTED)
    line(s, rx - 10 * PT, my0 - 21 * PT, 98 * PT, 14 * PT, S["rows"] + "  ↓", 10.5, bold=True, align=PP_ALIGN.RIGHT,
         color=MUTED)
    for k, name in enumerate(S["classes"]):
        line(s, mx0 + k * m, BODY_Y + 39 * PT, m, 26 * PT, name, 10.5, align=PP_ALIGN.CENTER, color=PALE)
        line(s, rx - 18 * PT, my0 + k * m + m // 2 - 7 * PT, 98 * PT, 14 * PT, name, 10.5, align=PP_ALIGN.RIGHT,
             color=PALE)
        for j in range(3):
            sh = shape(s, MSO_SHAPE.RECTANGLE, mx0 + j * m + 2 * PT, my0 + k * m + 2 * PT, m - 4 * PT, m - 4 * PT,
                       BLUE if j == k else TINT)
            if j == k:
                say(sh, "✓", 14, color=WHITE)
    outline(s, mx0 - 3 * PT, my0 - 1 * PT, 3 * m + 6 * PT, m + 2 * PT, SKY, 2)
    outline(s, mx0 - 1 * PT, my0 - 5 * PT, m + 2 * PT, 3 * m + 10 * PT, PALE, 1.75, dash=True)
    line(s, mx0 + 3 * m + 12 * PT, my0 - 2 * PT, RIGHT - (mx0 + 3 * m + 12 * PT), 60 * PT, S["producer"], 11.5,
         bold=True, color=SKY)
    line(s, mx0 - 1 * PT, my0 + 3 * m + 12 * PT, RIGHT - mx0, 34 * PT, S["user"], 11.5, bold=True, color=PALE)

    ty, gap = 394 * PT, 12 * PT
    tw = (CONTENT_W - 3 * gap) // 4
    for k, (term, text) in enumerate(S["terms"]):
        x = MARGIN + k * (tw + gap)
        card(s, x, ty, tw, 54 * PT)
        line(s, x + 14 * PT, ty + 8 * PT, tw - 28 * PT, 18 * PT, term, 14, bold=True, color=SKY)
        line(s, x + 14 * PT, ty + 29 * PT, tw - 28 * PT, 18 * PT, text, 12.5, color=INK)
    note(s, S["rules"], ty + 68 * PT, size=13)
    speak(s, "How the maps are scored", "§31.3, §55.3, §57, §69.18, §69.41, §69.44")


def verdict_slide(prs, group):
    """The hypotheses and tests as a board: the claim, the verdict as a coloured chip with its glyph and word, and
    the number behind it (KB §69.185; a table until then)."""
    title = "The hypotheses and tests: the verdicts"
    s = new(prs, title, group)
    n, gap = len(F.HYPOTHESES), 6 * PT
    rh = int((BOTTOM - 8 * PT - BODY_Y - (n - 1) * gap) / n)
    # the evidence drawn: one or two bars on the row's own scale (a bar with a low end is a range), a dashed mark for
    # chance where there is one, and a short note (a sentence of numbers until KB §69.198)
    ex, lab_w, trk_w, val_w = MARGIN + 446 * PT, 96 * PT, 128 * PT, 78 * PT
    nx = ex + lab_w + trk_w + 6 * PT + val_w
    bh, pitch = 9 * PT, 16 * PT
    for k, (hid, claim, _, _) in enumerate(F.HYPOTHESES):
        kind, word, (bars, mark, note) = F.VERDICTS[hid]
        color, glyph = STATUS[kind]
        y = BODY_Y + k * (rh + gap)
        card(s, MARGIN, y, CONTENT_W, rh)
        dot(s, MARGIN + 12 * PT, y + (rh - 30 * PT) // 2, 30 * PT, hid, fill=color, size=10.5)
        middle(s, MARGIN + 56 * PT, y, 238 * PT, rh, claim, 13.5, color=WHITE)
        say(shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN + 306 * PT, y + (rh - 26 * PT) // 2, 124 * PT, 26 * PT,
                  color, round_=0.5), glyph + "  " + word, 12)
        by = y + (rh - (len(bars) - 1) * pitch - bh) // 2
        tx = ex + lab_w
        for j, bar in enumerate(bars):
            label, v, top, text = bar[:4]
            lo = bar[4] if len(bar) > 4 else 0
            yy = by + j * pitch
            middle(s, ex, yy - 4 * PT, lab_w - 6 * PT, bh + 8 * PT, label, 10.5, color=MUTED)
            shape(s, MSO_SHAPE.RECTANGLE, tx, yy, trk_w, bh, mix(TINT, NAVY, 0.55))
            x0 = tx + int(trk_w * lo / top)
            shape(s, MSO_SHAPE.RECTANGLE, x0, yy, max(tx + int(trk_w * v / top) - x0, 2 * PT), bh,
                  SKY if j == 0 else GREY)
            middle(s, tx + trk_w + 6 * PT, yy - 4 * PT, val_w, bh + 8 * PT, text, 11, color=WHITE if j == 0 else INK,
                   bold=j == 0)
        if mark is not None:
            mx = tx + int(trk_w * mark / bars[0][2])
            rule(s, mx, by - 4 * PT, mx, by + (len(bars) - 1) * pitch + bh + 4 * PT, PALE, 1.0, dash=True)
        middle(s, nx, y, RIGHT - 10 * PT - nx, rh, note, 10.5, color=MUTED)
    speak(s, title, "; ".join("%s %s" % (r[0], r[3]) for r in F.HYPOTHESES))


def questions_slide(prs, group):
    """The prospectus's six questions as a board after the verdicts, one card each: the question, the answer as a chip
    (neutral: an answer, not a verdict), and the fact that settles it (KB §69.205)."""
    title = "The prospectus's six questions, answered"
    s = new(prs, title, group)
    n, gap = len(F.QUESTIONS), 8 * PT
    rh = int((BOTTOM - 8 * PT - BODY_Y - (n - 1) * gap) / n)
    fx = MARGIN + 474 * PT
    for k, (qid, question, answer, fact, _) in enumerate(F.QUESTIONS):
        y = BODY_Y + k * (rh + gap)
        card(s, MARGIN, y, CONTENT_W, rh)
        dot(s, MARGIN + 12 * PT, y + (rh - 30 * PT) // 2, 30 * PT, qid, fill=SKY, size=10.5)
        question, fact = UNIT.sub("\u00a0", question), UNIT.sub("\u00a0", fact)   # a number keeps its unit
        middle(s, MARGIN + 56 * PT, y, 250 * PT, rh, question, 13.5, color=WHITE)
        say(shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN + 318 * PT, y + (rh - 26 * PT) // 2, 142 * PT, 26 * PT,
                  mix(TINT, BLUE, 0.55), round_=0.5), answer, 12, color=WHITE)
        middle(s, fx, y, RIGHT - 14 * PT - fx, rh, fact, 12, color=INK)
    speak(s, title, "; ".join("%s %s" % (r[0], r[4]) for r in F.QUESTIONS))


def verdict_chip(s, hid):
    """The hypothesis's id and verdict on the kicker's line, right-aligned: the verdict board's chip, its colour,
    glyph and word (never colour alone), so a test slide and the board read as one."""
    kind, word, _ = F.VERDICTS[hid]
    color, glyph = STATUS[kind]
    text = "%s   %s  %s" % (hid, glyph, word)
    w = text_width(text, 11) + 30 * PT
    say(shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, RIGHT - w, KICKER_Y - 6 * PT, w, 22 * PT, color, round_=0.5), text, 11)


UNIT = re.compile(r"(?<=\d) (?=(?:m|km|km²|µm|m/km|s|tiu)\b)")   # the space between a number and its unit
KAPPA = re.compile(r"κ (?=[\d−-])")   # and the space after κ, before its value (KB §69.206)
GE = re.compile(r"([≥≤]) (?=\d)")       # and a bound its number (KB §69.210)
HYPHEN = re.compile(r"(?<=[a-z])-(?=[a-z])")   # a word joined by a hyphen, in a map key (KB §69.211)


def stat_tiles(s, items, x, y, w, cols, th=None):
    """Number tiles: each a number large and one line on what it counts. Returns the y under the last row."""
    gap = 12 * PT
    tw = (w - (cols - 1) * gap) // cols
    th = th or 104 * PT
    big = 30 if th >= 140 * PT else 26 if th >= 100 * PT else 22
    cap = 14 if th >= 140 * PT else 12.5
    # one size for every number, the longest fitting its tile (0.9: Cambria runs wider than the Calibri measured)
    size = min(big, int(2 * min(0.9 * big * (tw - 32 * PT) / text_width(n, big) for n, _ in items)) / 2.0)
    # the number and its caption centred in the tile as a block, at one offset for all, so the numbers line up
    lines = max(math.ceil(1.05 * text_width(t, cap, bold=False) / float(tw - 32 * PT)) for _, t in items)
    off = max(10 * PT, int(th - (big * 1.4 + 4) * PT - lines * cap * 1.2 * PT) // 2)
    for k, (num, text) in enumerate(items):
        text = UNIT.sub(" ", text)        # a number keeps its unit on its line (KB §69.191)
        text = KAPPA.sub("κ\u00a0", text)       # and κ its value (KB §69.206)
        tx, ty = x + (k % cols) * (tw + gap), y + (k // cols) * (th + gap)
        card(s, tx, ty, tw, th)
        line(s, tx + 16 * PT, ty + off, tw - 32 * PT, big * 1.4 * PT, num, size, font=HEAD, color=SKY)
        line(s, tx + 16 * PT, ty + off + (big * 1.4 + 4) * PT, tw - 32 * PT, th - off - (big * 1.4 + 8) * PT, text,
             cap, color=INK)
    return y + -(-len(items) // cols) * (th + gap) - gap


def timeline(s, items, x, y, w):
    """Dated steps down a rail: (when, who, what); the last, the present, in the accent. Returns the y under it."""
    rh, d = 70 * PT, 14 * PT
    rule(s, x + d // 2, y + 12 * PT, x + d // 2, y + (len(items) - 1) * rh + 12 * PT, MUTED, 1.5)
    for i, (when, who, what) in enumerate(items):
        yy, now = y + i * rh, i == len(items) - 1
        shape(s, MSO_SHAPE.OVAL, x, yy + 5 * PT, d, d, SKY if now else MUTED)
        line(s, x + 28 * PT, yy - 4 * PT, 70 * PT, 26 * PT, when, 20, font=HEAD, color=SKY if now else WHITE)
        line(s, x + 98 * PT, yy + 3 * PT, w - 98 * PT, 18 * PT, who, 11.5, color=MUTED)
        line(s, x + 28 * PT, yy + 24 * PT, w - 28 * PT, 40 * PT, what, 14, color=WHITE if now else INK,
             bold=now)
    return y + len(items) * rh - 14 * PT


def node(s, x, y, w, h, name, lines, accent=False, tag=None):
    """One box of a drawn diagram: an optional tag, its name, then its lines; the accent (one per diagram) outlined."""
    sh = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, mix(TINT, SKY, 0.18) if accent else TINT, round_=0.06)
    if accent:
        sh.line.fill.solid()
        sh.line.fill.fore_color.rgb = SKY
        sh.line.width = Emu(int(1.5 * PT))
    tf = textbox(s, x + 14 * PT, y + 8 * PT, w - 28 * PT, h - 16 * PT)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    first = True
    for text, size, kw in ([(tag, 9.5, dict(bold=True, color=SKY, spacing=1.2))] if tag else []) + \
            [(name, 20 if accent else 15, dict(bold=not accent, color=WHITE, **({"font": HEAD} if accent else {})))] + \
            [(t, 12, dict(color=INK)) for t in lines]:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        no_bullet(p)
        p.space_before = Emu(0 if first else 3 * PT)
        style(p.add_run(), size, **kw).text = text
        first = False
    return sh


def sources_node(s, x, y, w, h, name, items):
    """The diagram's source box with each mosaic beside a chip in its layer colour, the colours slide 7's cards wear
    (LAYER), so the two slides read as one key (KB §69.216); an item without a key is a plain line under them."""
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, TINT, round_=0.06)
    name_h, gap, pitch, chip = 24 * PT, 6 * PT, 20 * PT, 10 * PT
    total = name_h + gap + len(items) * pitch
    yy = y + (h - total) // 2
    line(s, x + 14 * PT, yy, w - 28 * PT, name_h, name, 15, bold=True, color=WHITE)
    yy += name_h + gap
    tx = x + 14 * PT + chip + 6 * PT
    for it in items:
        text, key = it if isinstance(it, tuple) else (it, None)
        lx = tx if key else x + 14 * PT
        assert text_width(text, 12, bold=False) <= x + w - 14 * PT - lx - 2 * PT, text
        if key:
            sh = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + 14 * PT, int(yy + 3 * PT), chip, chip, LAYER[key],
                       round_=0.2)
        line(s, lx, yy, x + w - 14 * PT - lx, pitch, text, 12, color=INK)
        yy += pitch


def pipeline_slide(prs, f):
    """The project as a data flow, drawn in the deck's colours (a white figure with 15 boxes until KB §69.196): the
    sources onto one grid, three products from it, each by its own path to the result the talk reaches. Arrows run
    straight and level, drawn before the boxes; the one grid is the single accent."""
    s = new(prs, f["title"], f.get("group"))
    p = f["pipeline"]
    rh, rg = 96 * PT, 28 * PT
    full = 3 * rh + 2 * rg
    top = BODY_Y + (BOTTOM - BODY_Y - full) // 2
    cy = [top + i * (rh + rg) + rh // 2 for i in range(3)]
    xs, ws = MARGIN, 166 * PT                # wider, for the layer chips (KB §69.216)
    xg, wg = xs + ws + 32 * PT, 150 * PT
    xp, wp = xg + wg + 40 * PT, 170 * PT
    xr = xp + wp + 120 * PT
    wr = RIGHT - xr
    rule(s, xs + ws, cy[1], xg, cy[1], MUTED, 1.5, arrow=True)
    for i, r in enumerate(p["rows"]):
        rule(s, xg + wg, cy[i], xp, cy[i], MUTED, 1.5, arrow=True)
        rule(s, xp + wp, cy[i], xr, cy[i], MUTED, 1.5, arrow=True)
        tf = line(s, xp + wp + 4 * PT, cy[i] - 26 * PT, xr - xp - wp - 8 * PT, 16 * PT, r["via"], 10.5, color=MUTED)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    sources_node(s, xs, top, ws, full, *p["sources"])
    node(s, xg, top, wg, full, *p["grid"], accent=True)
    for i, r in enumerate(p["rows"]):
        node(s, xp, cy[i] - rh // 2, wp, rh, *r["product"])
        node(s, xr, cy[i] - rh // 2, wr, rh, *r["result"], tag=r["part"])
    return s


def tile_row(s, items, y):
    """One row of number tiles across the slide from y, as tall as the room allows up to 150 pt: a short picture
    leaves its room to the tiles, not to an empty band above the footer (KB §69.191)."""
    stat_tiles(s, items, MARGIN, y + 4 * PT, CONTENT_W, len(items), min(BOTTOM - y - 4 * PT, 150 * PT))


def compare_panel(s, c, x, y, w):
    """Two measures of the same runs side by side, as bars on their own scales: the first scaled to its largest, the
    second to 100 with a dashed reference line. Returns the y under it."""
    head(s, x, y, w, c["head"])
    y += 30 * PT
    lab_w, colgap, vw = 142 * PT, 22 * PT, 44 * PT
    cw = (w - lab_w - colgap) // 2
    lx, rx = x + lab_w, x + lab_w + cw + colgap
    for cx, (title, _) in ((lx, c["left"]), (rx, c["right"])):
        line(s, cx, y, cw, 32 * PT, title, 11.5, color=MUTED)
    y += 22 * PT
    rh, bh = 42 * PT, 14 * PT
    lmax = max(c["left"][1])
    for i, label in enumerate(c["rows"]):
        yy = y + i * rh
        middle(s, x, yy, lab_w - 12 * PT, rh, label, 12.5, color=WHITE)
        for cx, v, scale in ((lx, c["left"][1][i], lmax), (rx, c["right"][1][i], 100.0)):
            bl = int((cw - vw) * v / scale)
            shape(s, MSO_SHAPE.RECTANGLE, cx, yy + (rh - bh) // 2, bl, bh, SKY if cx == lx else GREY)
            vx = cx + bl if cx == lx else cx + cw - vw   # the second's values in a column, clear of its line
            middle(s, vx + 5 * PT, yy, vw, rh, "%.1f%%" % v, 11.5, color=WHITE, bold=cx == lx)
    v, text = c["ref"]
    mx = rx + int((cw - vw) * v / 100.0)
    end = y + len(c["rows"]) * rh
    rule(s, mx, y + 4 * PT, mx, end, MUTED, 1.0, dash=True)
    tf = line(s, mx - 60 * PT, end + 2 * PT, 120 * PT, 14 * PT, text, 10.5, color=MUTED)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    return end + 18 * PT


# ------------------------------------------------------------ charts as slide shapes (KB §69.203, §69.204): the values
# read from the logs or the record exactly as the scripts that drew them as pictures read them (never retyped), the
# wordings final.py's. A reader returns one entry per panel: a list of rows, values[row] = [(series, value, low, high
# [, label]), ...] (low and high None without an interval), or a dict holding that as "values" with, optionally, "rows"
# and "series_names" (names the record gives, which must equal final.py's), "bands" and "notes" per row (dot charts),
# or "lines", "refs" and "xticks" (line charts).
ORANGE = RGBColor(0xE0, 0x7B, 0x39)          # the second series and the third, with BLUE checked on the navy ground by
GREEN = RGBColor(0x2F, 0xA3, 0x6B)           # the dataviz validator (KB §69.204); green apart from orange only with a
SERIES = {"blue": BLUE, "orange": ORANGE, "green": GREEN, "ink": INK,    # second cue, so it always has its own marker;
          "muted": MUTED, "pale": PALE}                                                 # muted: a chance line, dashed
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def _log(*name):
    return json.load(open(os.path.join(HERE, "logs", *name), encoding="utf-8"))


def signed(v, digits=1):
    """+0.1 / −0.2 / 0, with the true minus."""
    return "0" if v == 0 else ("%+.*f" % (digits, v)).replace("-", MINUS)


def tick_label(t):
    """A signed axis tick: +0.2, −10, and 0 bare."""
    return "0" if t == 0 else ("%+g" % t).replace("-", MINUS)


def svm_windows_values():
    """make_fig_final.svm_windows(): the SVM stand-in by how much ground it sees, beside the U-Net v3."""
    r = _log("svm_label_cap_thermsplit.json")
    out = []
    for ts in ("v2", "v3"):
        sc = r["test"][ts]["scores"]
        rows = [[(j, 100 * sc["sk_%s_%s" % (ls, k)]["accuracy"], None, None) for j, ls in enumerate(("v2", "v3"))]
                for k in ("pixel", "context", "wide", "wide_xy")]
        rows.append([(2, 100 * sc["pro_unet_v3"]["accuracy"], None, None)])
        out.append(rows)
    return out


def r2_values():
    """make_fig_final.r2_sample(): each map's probability-sample estimate (95 % interval) and held-out score."""
    r = _log("r2", "r2_agent_waived_result.json")
    r["overall"].update({k: v for k, v in _log("r2", "r2_v3_result.json")["overall"].items() if k.endswith("_v3")})
    rows = []
    for key, check in (("unet_v3", "global60_landforms_unet_v3_200m_seamfix_on_v2_labels"),
                       ("svm_v3", "v3_200m_mode11_on_v2_labels"), ("svm4", "200m_mode11"),
                       ("unet4", "global60_landforms_unet_200m_seamfix"), ("svm7", "v2_200m_mode11"),
                       ("unet7", "global60_landforms_unet_v2_200m_seamfix")):
        e = {k: 100 * v for k, v in r["overall"][key].items()}
        h = 100 * _log("global60_classification_check_%s.json" % check)["held_out"]["accuracy"]
        rows.append([(0, e["est"], e["lo"], e["hi"]), (1, h, None, None)])
    return [rows]


def extra_runs_values():
    """make_fig_final.extra_runs(): each U-Net window map on both held-out sets, with block-bootstrap intervals."""
    r = _log("v3_extras.json")
    keys = ["unet_v2", "cut", "add", "base", "noth", "rep"]
    for k, name in (("edf", "v3_edf.json"), ("edf2", "v3_edf2.json")):   # the edifice retrainings, once scored
        if os.path.exists(os.path.join(HERE, "logs", name)):
            e = _log(name)
            for s in ("v2_polygons", "v3_polygons"):
                r[s]["full"][k] = e[s]["full"]["edf"]
                r[s]["block_bootstrap"][k] = e[s]["block_bootstrap"]["edf"]
            keys.append(k)
    keys = [k for k in keys if k in r["v2_polygons"]["full"]]
    out = []
    for metric in ("accuracy", "balanced"):
        rows = []
        for k in keys:
            row = []
            for j, s in enumerate(("v2_polygons", "v3_polygons")):
                lo, hi = (100 * x for x in r[s]["block_bootstrap"][k][metric + "_ci95"])
                row.append((j, 100 * r[s]["full"][k][metric], lo, hi))
            rows.append(row)
        out.append(rows)
    return out


def thermal_values():
    """make_fig_global60.py's two panels, from KB §28.10 by that script's own reader and self-check (which stops the
    build if the record disagrees with itself): A the index by province, B the sources' DN in four provinces."""
    import make_fig_global60 as G                 # matplotlib is imported, not used: the script draws only from main()
    index, groups, prov, recorded = G.read_record()
    names, kinds = G.check(index, groups, prov, recorded)
    a = dict(rows=["%s (%s)" % (n, k) for n, k, _, _ in index],
             values=[[(0 if k == "dusty" else 1, m, m - sd, m + sd, "%s ± %.3f" % (signed(m, 4), sd))]
                     for _, k, m, sd in index])
    whole = prov[next(n for n in prov if n.startswith("whole mosaic"))]
    b = dict(series_names=["%s (%s)" % (n, kinds[n]) for n in names],
             values=[[(i, prov[n][j][0], prov[n][j][0] - prov[n][j][1], prov[n][j][0] + prov[n][j][1])
                      for i, n in enumerate(names)] for j in range(3)],
             bands=[(whole[j][0] - whole[j][1], whole[j][0] + whole[j][1], whole[j][0]) if whole[j] else None
                    for j in range(3)],
             notes=["%s DN" % signed(groups["difference"][j], 2) for j in range(3)])
    return [a, b]


def depressions_values():
    """make_fig_final.depressions(): precision and recall by minimum diameter, beside the shifted-crater chance."""
    c = _log("crater_recall_by_state.json")["curve_one_side_cut"]
    keys = sorted(c, key=float)
    return [dict(lines=[(0, [(i, 100 * c[k][what + "_uncut"]) for i, k in enumerate(keys)]),
                        (1, [(i, 100 * c[k]["baseline_%s_uncut" % what]) for i, k in enumerate(keys)])],
                 xticks=[(i, "≥ " + k) for i, k in enumerate(keys)])
            for what in ("precision", "recall")]


def sfd_values():
    """make_fig_crater_sfd.py: craters at least D across per km², the catalogue, the depressions and the accepts."""
    R = _log("crater_sfd.json")
    out = []
    for key in ("±60°", "Ius Chasma", "Athabasca Valles"):
        w = R["windows"][key]
        out.append(dict(lines=[(j, sorted((float(D), v["per_km2"]) for D, v in w[name].items() if v["n"] > 0))
                               for j, name in enumerate(("robbins", "candidates", "accepted")) if name in w]))
    return out


def baselines_values():
    """make_fig_baselines.py: the SVM map's held-out scores as the mode filter widens, against flat references (the
    U-Net, the nearest training polygon, elevation and latitude only, one class everywhere)."""
    mc, eb = _log("mode_curve.json"), _log("elevation_baseline.json")
    near = {"svm4": _log("spatial_baseline_nearest.json")["held_out"],
            "svm7": _log("spatial_baseline_nearest_v2.json")["held_out"]}
    km = mc["sizes_km"]
    out = []
    for key, which in (("svm4", "four"), ("svm7", "seven")):
        by = mc["maps"][key]["by_size"]
        sizes = [str(s) for s in mc["sizes_px_400m"]]
        out.append(dict(lines=[(0, [(i, 100 * by[s]["accuracy"]) for i, s in enumerate(sizes)]),
                               (1, [(i, 100 * by[s]["balanced"]) for i, s in enumerate(sizes)])],
                        refs=[100 * mc["maps"][key]["unet_accuracy"], 100 * near[key]["accuracy"],
                              100 * eb["sets"][which]["accuracy"], 100 * near[key]["one_class_everywhere"]],
                        xticks=[(0, "raw 400 m")] + [(i, "%g km" % k) for i, k in enumerate(km[1:], 1)]))
    return out


def tes_values():
    """make_fig_tes.py: each layer against calibrated TES inertia, r across ±60° and the median within 15° blocks with
    its middle half."""
    R = _log("tes_global_check.json")["nightside"]
    rows = []
    for name in ("Viking red", "THEMIS night DN", "diurnal-contrast index", "THEMIS day DN", "slope"):
        d = R[name]
        lo, hi = d["r_within_blocks_p25_p75"]
        rows.append([(0, d["r_global"], None, None, signed(d["r_global"], 2)),
                     (1, d["r_within_blocks_median"], lo, hi, signed(d["r_within_blocks_median"], 2))])
    return [rows]


def t1_values():
    """make_fig_t1_pro.py: what each left-out band group adds to Pro's SVM, in points, with its paired-bootstrap 95 %
    interval; series 0 where the interval clears 0 (resolved), 1 where it does not."""
    rows = []
    for f in ("t1_bootstrap_200m_vs_nothermal_200m.json", "t1_bootstrap_400m_vs_nothermal_400m.json",
              "t1_bootstrap_400m_vs_novisible_400m.json", "t1_bootstrap_400m_vs_terrain_400m.json"):
        r = _log(f)
        d = -100 * r["diff_acc"]                     # the json holds B - A
        lo, hi = sorted(-100 * x for x in r["diff_acc_ci95"])
        rows.append([(0 if lo > 0 or hi < 0 else 1, d, lo, hi,
                      "%s  [%s, %s]" % (signed(d, 2), signed(lo, 2), signed(hi, 2)))])
    return [rows]


def t5_values():
    """make_fig_t5_traced.py: the share of profiles each band separates across the geologic map's lAv contacts and
    across the margins traced on CTX, with 95 % intervals; the two sets named from their logs."""
    m = _log("t5_flow_margins.json")["sets"]["lAv contacts"]
    t = _log("t5_flow_margins_traced.json")["sets"]["lAv contacts"]
    rows = []
    for key in ("viking_r", "viking_g", "viking_b", "day_ir", "night_ir", "contrast_index"):
        row = []
        for j, st in enumerate((m, t)):
            b = st["bands"][key]
            lo, hi = (100 * v for v in b["ci95"])
            row.append((j, 100 * b["separates"], lo, hi, "%.1f%%" % (100 * b["separates"])))
        rows.append(row)
    return [dict(values=rows, series_names=[
        "geologic-map contacts, 1:20 M (%d profiles, %d contacts)" % (m["profiles"], m["contacts"]),
        "lava margins traced on CTX (%d profiles, %d margins)" % (t["profiles"], t["contacts"])])]


def material_values():
    """make_fig_material.thermal_gain_deck(): the thermal gain on calibrated material labels, one row per label set,
    maximum likelihood and boosted trees as the series, coloured by the decision rule (helps; does not; with map
    coordinates)."""
    t12, t15, t16 = _log("t12_label_robustness.json"), _log("t15_coords_control.json"), _log("t16_dust_cover_labels.json")
    names, rows = [], []

    def runs(v, coords):
        out = []
        for j, c in enumerate(("ML", "GBT")):
            g = v["runs"]["block " + c]["thermal_gain"]
            out.append((j, 100 * g["accuracy"], 100 * g["accuracy_ci95"][0], 100 * g["accuracy_ci95"][1], None,
                        "orange" if g["thermal_helps"] else ("pale" if coords else "blue")))
        return out
    for v in t12["variants"]:
        e = v["edges"]
        names.append(("inertia classes %d/%d tiu" % tuple(e)) if v["kind"] == "TI3" else
                     ("units %d tiu, albedo %.2f" % (e[0], e[1])))
        rows.append(runs(v, False))
    g = t16["splits"]["block"]["sets"]["without thermal (no night, day)"]["gain_from_full_stack"]
    names.append("dust cover classes")
    rows.append([(0, 100 * g["accuracy"], 100 * g["accuracy_ci95"][0], 100 * g["accuracy_ci95"][1], None,
                  "orange" if t16["splits"]["block"]["thermal_helps"] else "blue")])
    for v in t15["variants"]:
        names.append(("inertia 150/350" if v["kind"] == "TI3" else "units 150, 0.20") + " + map coordinates")
        rows.append(runs(v, True))
    return [dict(values=rows, rows=names)]


def t4_values():
    """make_fig_t4.py: A the median channel gradient in each window, all candidates and order ≥ 2 (log axis); B how
    well each variable tells the windows apart, cross-validated AUC as bars from chance."""
    d = _log("t4_channel_h2.json")
    a, b = d["stage1_all"], d["stage1_order2"]
    grad = [[(0, r["grad_median_a"], None, None), (1, r["grad_median_b"], None, None)] for r in (a, b)]
    auc = [[(0, a[k], None, None), (1, b[k], None, None)] for k in ("auc_gradient", "auc_thermal", "auc_both")]
    return [grad, auc]


FOUR = ["Crater", "steep/windy hills", "lava tube", "Normal Ground"]
SEVEN = FOUR + ["volcanic edifice", "apron", "fluvial channel"]


def class_bars(svm_check, unet_check, classes):
    """make_fig_final.svm_unet() and svm_unet_v2(): producer's and user's accuracy per class of an SVM and a U-Net
    map under one scorer, from their classification checks."""
    maps = [_log("global60_classification_check_%s.json" % k)["held_out"] for k in (svm_check, unet_check)]
    return [[[(j, 100 * h[what][c], None, None, "%.0f" % (100 * h[what][c])) for j, h in enumerate(maps)]
             for c in classes] for what in ("producers", "users")]


def seven_values():
    """svm_unet_v2("v3"): the seven-class maps on the v3 labels, on the 237 v2 held-out polygons."""
    return class_bars("v3_200m_mode11_on_v2_labels", "global60_landforms_unet_v3_200m_seamfix_on_v2_labels", SEVEN)


def four_values():
    """svm_unet(): the four-class SVM (200 m, 11 x 11) and the two-pass U-Net on the 183 held-out polygons."""
    return class_bars("200m_mode11", "global60_landforms_unet_200m_seamfix", FOUR)


def seven_v2_values():
    """svm_unet_v2(): the seven-class maps on the reviewed (v2) labels, the 237 held-out polygons."""
    return class_bars("v2_200m_mode11", "global60_landforms_unet_v2_200m_seamfix", SEVEN)


def t6_values():
    """make_fig_tests567.py, T6 (H3): each input's stability (ARI, west- against east-trained Iso Cluster maps) and
    coherence; series 1 for the composites."""
    t6 = _log("t6_composite_stability.json")["inputs"]
    names = ["Viking RGB", "day IR", "night IR", "4-band composite", "5-band composite"]
    return [dict(rows=names, values=[[(1 if "composite" in n else 0, t6[n][key], None, None)] for n in names])
            for key in ("stability_ari", "coherence")]


def t7_values():
    """make_fig_tests567.py, T7 (Q5): the highest Strahler order and the share of first-order cells on slopes >= 2
    degrees, by channel threshold; the decision rule (half on real slopes) as B's reference."""
    t7 = _log("t7_order_sweep.json")["thresholds"]
    return [dict(lines=[(0, [(v["km2"], v["max_order"]) for v in t7.values()])]),
            dict(lines=[(0, [(v["km2"], 100 * v["order1_steep_share"]) for v in t7.values()])], refs=[50])]


def t13_values():
    """make_fig_material.maps_on_units() (T13): each lead map class's enrichment in each thermophysical unit (the
    unit's share in the class over its share overall), U-Net v3 and SVM v3, with each class's share of the map."""
    t = _log("t13_maps_on_units.json")
    out = []
    for name in ("U-Net v3", "SVM v3"):
        M = t["maps"][name]["classes"]
        out.append(dict(rows=t["classes"], cols=t["units"], areas=[M[c]["area_share"] for c in t["classes"]],
                        values=[[M[c]["enrichment"][u] for u in t["units"]] for c in t["classes"]]))
    return out


def t8_values():
    """make_fig_t8.py (T8): each geologic unit group's enrichment in each class of the four-class map, P(class |
    group) / P(class), with the group's share of the area; its groups in its order."""
    d = _log("geomap_check.json")["groups"]
    groups = [("v", "Volcanic"), ("ve", "Volcanic edifice"), ("vf", "Volcanic field"), ("h", "Highland"),
              ("hm", "Highland massif"), ("hu", "Highland undivided"), ("i", "Impact"), ("a", "Apron"),
              ("t", "Transition"), ("tu", "Transition undivided"), ("l", "Lowland"), ("p", "Polar")]
    return [dict(rows=["%s (%s)" % (n, k) for k, n in groups], areas=[d[k]["area_share"] for k, _ in groups],
                 values=[[d[k]["classes"][c]["enrichment"] for c in FOUR] for k, _ in groups])]


def held_out_values():
    """make_fig_checks.py, accuracy_200m.png: A the published map's area-weighted held-out confusion, each row a
    hand-drawn class as shares of that class's area (producer's on the diagonal), user's accuracy under each column;
    B held-out accuracy by majority window for the 200 m and 400 m maps, one class everywhere, the published map."""
    h = _log("global60_classification_check_200m_mode11.json")["held_out"]
    cm = h["confusion_area_weighted"]                    # rows: hand-drawn class; columns: map class
    sums = [sum(r) for r in cm]
    assert abs(sums[0] - h["one_class_everywhere"]) < 0.002          # as the script checks: rows are the labels
    assert abs(cm[0][0] / sums[0] - h["producers"]["Crater"]) < 0.002
    a = dict(rows=FOUR, values=[[v / sums[i] for v in r] for i, r in enumerate(cm)], row_notes=sums,
             col_notes=[h["users"][c] for c in FOUR])
    lines = []
    for k, (cell, sizes) in enumerate(((200, (None, 3, 5, 7, 9, 11)), (400, (None, 3, 5, 7, 9)))):
        lines.append((k, [(1 if n is None else n, 100 * _log("global60_classification_check_%dm%s.json" % (
            cell, "" if n is None else "_mode%d" % n))["held_out"]["accuracy"]) for n in sizes]))
    b = dict(lines=lines, refs=[100 * h["one_class_everywhere"]], mark=(11, 100 * h["accuracy"]),
             xticks=[(1, "raw")] + [(n, "%d×%d" % (n, n)) for n in (3, 5, 7, 9, 11)])
    return [a, b]


CHARTS = {"svm_windows": svm_windows_values, "r2": r2_values, "extra_runs": extra_runs_values,
          "thermal": thermal_values, "depressions": depressions_values, "sfd": sfd_values,
          "baselines": baselines_values, "tes": tes_values, "t1": t1_values, "t5": t5_values,
          "material": material_values, "t4": t4_values, "seven": seven_values, "four": four_values,
          "seven_v2": seven_v2_values, "t6": t6_values, "t7": t7_values, "t13": t13_values, "t8": t8_values,
          "held_out": held_out_values}
_READ = {}


def chart_values(c):
    """The panels of chart c, each a dict (read once per build; `part` picks one panel)."""
    if c["data"] not in _READ:
        _READ[c["data"]] = [p if isinstance(p, dict) else dict(values=p) for p in CHARTS[c["data"]]()]
    out = _READ[c["data"]]
    return [out[c["part"]]] if "part" in c else out


def marker(s, cx, cy, kind, colour, d=10 * PT):
    """A chart's point: a disc or a square, filled, or open (ring, box) with the navy showing through."""
    m = shape(s, MSO_SHAPE.RECTANGLE if kind in ("square", "box") else MSO_SHAPE.OVAL, int(cx - d / 2),
              int(cy - d / 2), int(d), int(d), NAVY if kind in ("ring", "box") else colour)
    if kind in ("ring", "box"):
        m.line.fill.solid()
        m.line.fill.fore_color.rgb = colour
        m.line.width = Emu(int(2 * PT))
    return m


def chart_key(s, items, x, y, w, size=11):
    """A key in rows from (x, y): items are (name, colour, kind) with kind a marker, "band" (the shaded reference
    span), "swatch" (a square of the colour) or, with a fourth element, a short line through the marker. Returns the
    number of rows used."""
    kx, rows = x, 1
    for item in items:
        name, colour, kind = item[:3]
        tw = text_width(name, size) + 6 * PT
        sw = 24 * PT if len(item) > 3 else 12 * PT
        if kx > x and kx + sw + tw > x + w:
            kx, rows, y = x, rows + 1, y + 17 * PT
        if kind in ("band", "swatch"):
            shape(s, MSO_SHAPE.RECTANGLE, kx, y + 2 * PT, 12 * PT, 12 * PT,
                  mix(TINT, PALE, 0.22) if kind == "band" else SERIES[colour])
        else:
            if len(item) > 3:
                rule(s, kx, y + 8 * PT, kx + sw, y + 8 * PT, SERIES[colour], 2, dash=item[3] == "dash")
            marker(s, kx + sw / 2, y + 8 * PT, kind, SERIES[colour], 8 * PT if len(item) > 3 else 10 * PT)
        line(s, kx + sw + 4 * PT, y + 1 * PT, tw, 15 * PT, name, size, color=INK)
        kx += sw + 4 * PT + tw + 16 * PT
    return rows


def dot_chart(s, c, x, y, w, h):
    """Rows of points (or bars) on a shared scale, one panel per measure, in the deck's type: c is a FIGURES entry's
    `chart`, rows and panels named in final.py, values from its reader. A row's points sit on one line with a rule
    between them (same_line), their labels outside the pair, or one above the other, each label to its right, or
    (label_col) in a column at the panel's right; bands shade a reference span behind a row, notes stand in the
    column. A point may carry its own label and colour (5th and 6th elements); bars run from `base`; `log` sets a
    log scale (its `ticks` given); `ref_line` (value, name) marks chance."""
    data = chart_values(c)
    panels, rows = c.get("panels") or [None], c["rows"]
    assert len(data) == len(panels) and all(len(p["values"]) == len(rows) for p in data), c["data"]
    for p in data:                           # names the record gives must be final.py's, in its order
        for got, want in ((p.get("rows"), rows), (p.get("series_names"), [n for n, _, _ in c["series"]])):
            assert got is None or list(got) == list(want), (c["data"], got, want)
    lo, hi, step, axis = c["axis"]
    f = math.log10 if c.get("log") else (lambda v: v)
    lab_w, gap, vs = c.get("label_w", 170) * PT, 30 * PT, 11.5
    col = c.get("label_col", 0) * PT         # a column right of the plot for labels or notes
    pw = (w - lab_w - gap * (len(panels) - 1)) // len(panels)
    keys = (c["series"] + [(name, colour, "swatch") for name, colour in c.get("colour_key", [])]
            + ([(c["band_key"], None, "band")] if c.get("band_key") else []))
    kx = x if c.get("key_left") else x + lab_w   # key_left: a long key starts over the row names
    chart_key(s, keys, kx, y, x + w - kx)
    top = y + (c.get("key_rows", 1) * 17 + 9) * PT
    if panels[0]:
        for i, title in enumerate(panels):
            if len(panels) == 1:              # one panel: its title from the row names to the plot's end
                head(s, x, top, w - (c.get("label_col", 0) + 10) * PT, title)
            else:
                head(s, x + lab_w + i * (pw + gap), top, pw, title)
        top += 22 * PT
    if c.get("ref_line"):
        top += 14 * PT                       # room for the reference's name above the plot
    bottom = y + h - (34 + (18 if c.get("note") else 0)) * PT
    rh = (bottom - top) / float(len(rows))
    pad_l = 34 * PT if c.get("same_line") else 6 * PT     # room for the value labels inside each panel
    pad_r = col + 10 * PT if col else 34 * PT
    ticks = c.get("ticks")
    if not ticks:
        ticks, t = [], lo
        while t <= hi + 1e-9:
            ticks.append(round(t, 9))
            t += step
    for i, p in enumerate(data):
        x0 = x + lab_w + i * (pw + gap) + pad_l
        x1 = x + lab_w + i * (pw + gap) + pw - pad_r

        def at(v):
            return x0 + (f(v) - f(lo)) / float(f(hi) - f(lo)) * (x1 - x0)
        for t in ticks:
            rule(s, at(t), top, at(t), bottom, HAIR, 0.75)
            ls = c.get("label_step")
            if c.get("ticks") or not ls or abs(t / ls - round(t / ls)) < 1e-6:   # a narrow panel names every other
                tf = line(s, int(at(t) - 20 * PT), int(bottom + 4 * PT), 40 * PT, 14 * PT,
                          tick_label(t) if c.get("signed") else ("%g" % t).replace("-", MINUS), 10.5, color=MUTED)
                tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        if c.get("zero"):                    # the no-difference line
            rule(s, at(0), top, at(0), bottom, INK, 1.25)
        if c.get("ref_line"):                # chance, named above the plot
            v, name = c["ref_line"]
            rule(s, at(v), top, at(v), bottom, INK, 1.25, dash=True)
            tf = line(s, int(at(v) - 50 * PT), int(top - 15 * PT), 100 * PT, 14 * PT, name, 10.5, color=MUTED)
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        tf = line(s, int(x0 - 30 * PT), int(bottom + 19 * PT), int(x1 - x0 + 60 * PT), 14 * PT, axis, 10.5,
                  color=MUTED)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        if c.get("col_head"):
            line(s, int(x1 + 10 * PT), int(top - 16 * PT), col, 14 * PT, c["col_head"], 10.5, color=MUTED)
        for r, row in enumerate(p["values"]):
            cy = top + (r + 0.5) * rh
            band = (p.get("bands") or [None] * len(rows))[r]
            if band:
                shape(s, MSO_SHAPE.RECTANGLE, int(at(band[0])), int(cy - 0.4 * rh), int(at(band[1]) - at(band[0])),
                      int(0.8 * rh), mix(TINT, PALE, 0.22))
                rule(s, at(band[2]), cy - 0.4 * rh, at(band[2]), cy + 0.4 * rh, MUTED, 1, dash=True)
            if p.get("notes"):
                middle(s, int(x1 + 10 * PT), int(cy - 10 * PT), col, 20 * PT, p["notes"][r], 13, color=WHITE,
                       bold=True)
            if c.get("same_line"):
                ends = [e for q in row for e in q[1:4] if e is not None]
                rule(s, at(min(ends)), cy, at(max(ends)), cy, HAIR, 1.5)
            sp = min(15 * PT, rh / (len(row) + 0.5))
            for j, pt in enumerate(row):
                k, v, a, b = pt[:4]
                dy = 0 if c.get("same_line") else (j - (len(row) - 1) / 2.0) * sp
                colour = SERIES[pt[5] if len(pt) > 5 and pt[5] else c["series"][k][1]]
                if c.get("bars"):            # a bar from the base, as thick as the row allows
                    base = c.get("base", lo)
                    bt = min(14 * PT, 0.8 * sp)
                    shape(s, MSO_SHAPE.RECTANGLE, int(at(min(base, v))), int(cy + dy - bt / 2),
                          max(int(abs(at(v) - at(base))), int(2 * PT)), int(bt), colour)
                else:
                    if a is not None:
                        rule(s, at(a), cy + dy, at(b), cy + dy, mix(colour, NAVY, 0.3), 3)
                    marker(s, at(v), cy + dy, c["series"][k][2], colour)
                if c.get("value_labels") is False:
                    continue
                text = pt[4] if len(pt) > 4 and pt[4] else c.get("fmt", "%.1f") % v
                if col:                      # in the column, clear of every interval
                    middle(s, int(x1 + 10 * PT), int(cy + dy - 8 * PT), col, 16 * PT, text, vs, color=WHITE)
                    continue
                if c.get("same_line"):       # the lower value's label left of the pair, the higher's right of it
                    left = v == min(q[1] for q in row)
                    edge = min(ends) if left else max(ends)
                else:
                    left, edge = False, max(v, b if b is not None else v, c.get("base", v) if c.get("bars") else v)
                lx = at(edge) - 40 * PT - 8 * PT if left else at(edge) + 8 * PT
                tf = middle(s, int(lx), int(cy + dy - 8 * PT), 40 * PT, 16 * PT, text, vs, color=WHITE)
                tf.paragraphs[0].alignment = PP_ALIGN.RIGHT if left else PP_ALIGN.LEFT
    for r, label in enumerate(rows):         # row names, right-aligned against the first panel
        tf = middle(s, x, int(top + r * rh), lab_w - 14 * PT, int(rh), label, c.get("label_size", 12.5), color=INK)
        tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
    if c.get("note"):
        line(s, x, int(bottom + 38 * PT), w, 14 * PT, c["note"], 10.5, color=MUTED)


def polyline(s, pts, colour, width=2.0, dash=False):
    """A line through pts (EMU), as one freeform shape."""
    fb = s.shapes.build_freeform(int(pts[0][0]), int(pts[0][1]), scale=1.0)
    fb.add_line_segments([(int(a), int(b)) for a, b in pts[1:]], close=False)
    sh = fb.convert_to_shape()
    sh.fill.background()
    sh.line.color.rgb = colour
    sh.line.width = Emu(int(width * PT))
    if dash:
        sh.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    sh.shadow.inherit = False
    return sh


def line_chart(s, c, x, y, w, h):
    """Lines on one or more panels in a grid (cols across), log or linear axes, the key above, optional point labels
    (point_labels: the series labelled at every point) and dashed reference lines named in a column at the right
    (refs: their names, the reader their values)."""
    data = chart_values(c)
    panels = c.get("panels") or [None] * len(data)
    assert len(panels) == len(data), c["data"]
    cols = c.get("cols", len(panels))
    nrows = -(-len(panels) // cols)
    chart_key(s, [tuple(sr) + (sr[3] if len(sr) > 3 else "solid",) for sr in c["series"]], x + c.get("tick_w", 30) * PT,
              y, w - c.get("tick_w", 30) * PT)
    if c.get("ylabel_key"):                  # the y name at the key row's right end, clear of the panel titles
        tf = line(s, x, y + 1 * PT, w, 15 * PT, c["ylabel"], 10.5, color=MUTED)
        tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
    if c.get("note"):                        # a line under the panels
        line(s, x, int(y + h - 14 * PT), w, 14 * PT, c["note"], 10.5, color=MUTED)
        h -= 18 * PT
    key_h = (c.get("key_rows", 1) * 17 + 7) * PT
    y, h = y + key_h, h - key_h
    gap, tick_w, ref_w = 18 * PT, c.get("tick_w", 30) * PT, c.get("ref_w", 0) * PT
    pw = (w - gap * (cols - 1)) / float(cols)
    ph = (h - 10 * PT * (nrows - 1)) / float(nrows)
    xlog, ylog = c.get("xlog"), c.get("ylog")
    f = (lambda v: math.log10(v)) if ylog else (lambda v: v)
    g = (lambda v: math.log10(v)) if xlog else (lambda v: v)
    for i, (title, p) in enumerate(zip(panels, data)):
        px, py = x + (i % cols) * (pw + gap), y + (i // cols) * (ph + 10 * PT)
        top = py + (20 * PT if title else 6 * PT)
        if title:
            head(s, px + tick_w, py, pw - tick_w, title)
        bottom = py + ph - (30 if c.get("xlabel") else 16) * PT
        x0, x1 = px + tick_w, px + pw - ref_w - 6 * PT
        xs = [a for _, pts in p["lines"] for a, _ in pts]
        xlo, xhi = c.get("xlim") or (min(xs) - 0.4, max(xs) + 0.4)
        ylo, yhi = c["ylims"][i] if "ylims" in c else c["ylim"]   # ylims: one scale per panel

        def X(v):
            return x0 + (g(v) - g(xlo)) / (g(xhi) - g(xlo)) * (x1 - x0)

        def Y(v):
            return bottom - (f(v) - f(ylo)) / (f(yhi) - f(ylo)) * (bottom - top)
        for t in (c["yticks_by"][i] if "yticks_by" in c else c["yticks"]):
            rule(s, x0, Y(t), x1, Y(t), HAIR, 0.75)
            if i % cols == 0 or not c.get("sharey"):
                label = ("10" + str(int(round(math.log10(t)))).translate(SUP)) if ylog else ("%g" % t).replace("-", MINUS)
                tf = middle(s, int(px - 4 * PT), int(Y(t) - 8 * PT), int(tick_w - 2 * PT), 16 * PT, label, 10.5,
                            color=MUTED)
                tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
        for t, label in (p.get("xticks") or [(t, ("%g" % t).replace("-", MINUS)) for t in c["xticks"]]):
            if xlog:
                rule(s, X(t), top, X(t), bottom, HAIR, 0.75)
            tf = line(s, int(X(t) - 30 * PT), int(bottom + 3 * PT), 60 * PT, 14 * PT, label, 10.5, color=MUTED)
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        if c.get("xlabel"):
            tf = line(s, int(x0), int(bottom + 16 * PT), int(x1 - x0), 14 * PT, c["xlabel"], 10.5, color=MUTED)
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        if c.get("ylabel") and not c.get("ylabel_key") and (i % cols == 0 or not c.get("sharey")):
            line(s, int(px), int(top - 16 * PT), int(tick_w + 120 * PT), 14 * PT, c["ylabel"], 10.5, color=MUTED)
        if p.get("refs"):                    # dashed references, their names pushed apart in the right column
            ys = [Y(v) for v in p["refs"]]
            order = sorted(range(len(ys)), key=lambda k: ys[k])
            ly = list(ys)
            for a, b in zip(order, order[1:]):
                ly[b] = max(ly[b], ly[a] + 14 * PT)
            for v, yy, lyy, name in zip(p["refs"], ys, ly, c["refs"]):
                rule(s, x0, yy, x1, yy, MUTED if not c.get("ref_plain") else INK, 1, dash=not c.get("ref_plain"))
                if c.get("ref_plain"):       # the name on the line, at its left end (ref_value: its value too)
                    line(s, int(x0 + 4 * PT), int(yy - 16 * PT), int(x1 - x0), 14 * PT,
                         "%s: %.1f%%" % (name, v) if c.get("ref_value") else name, 10.5, color=MUTED)
                else:
                    middle(s, int(x1 + 8 * PT), int(lyy - 8 * PT), int(ref_w - 8 * PT), 16 * PT,
                           "%s  %.1f%%" % (name, v), 10.5, color=INK)
        for k, pts in sorted(p["lines"], key=lambda q: c.get("draw_order", list(range(9))).index(q[0])):
            name, colour, kind = c["series"][k][:3]
            dash = len(c["series"][k]) > 3 and c["series"][k][3] == "dash"
            xy = [(X(a), Y(b)) for a, b in pts]
            if i in c.get("step_panels", ()):   # a count: level, stepping half way between points
                path = [xy[0]]
                for (ax_, ay), (bx, by) in zip(xy, xy[1:]):
                    path += [((ax_ + bx) / 2, ay), ((ax_ + bx) / 2, by)]
                polyline(s, path + [xy[-1]], SERIES[colour], 2.25)
            else:
                polyline(s, xy, SERIES[colour], 1.5 if dash else 2.25, dash)
            for (a, b), (cx, cy) in zip(pts, xy):
                marker(s, cx, cy, kind, SERIES[colour], 6 * PT if dash else c.get("marker", 7.5) * PT)
                if k in c.get("point_labels", ()):
                    # a point's label clear of the panel's title (KB §69.211)
                    assert not title or cy - 19 * PT >= py + 16 * PT, (c["data"], title, b)
                    tf = line(s,int(cx - 20 * PT), int(cy - 19 * PT), 40 * PT, 14 * PT, (c["point_fmts"][i] if "point_fmts" in c else c.get("point_fmt", "%.1f")) % b, 10.5,
                              color=WHITE)
                    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        if p.get("mark"):                    # one point ringed and named (mark_label, its value formatted in)
            mx, my = p["mark"]
            marker(s, X(mx), Y(my), "ring", INK, 17 * PT).fill.background()
            dx, dy = c.get("mark_at", (-12, 10))
            tf = line(s, int(X(mx) + dx * PT - 230 * PT), int(Y(my) + dy * PT), 230 * PT, 16 * PT,
                      c["mark_label"] % my, 11, color=WHITE)
            tf.paragraphs[0].alignment = PP_ALIGN.RIGHT


# The enrichment scale of the heat tables (slides "Material information..." and "The landform classes against..."):
# five bins of share-in-group over share-overall, as make_fig_t8.py's, on the deck's validated pair (KB §69.204):
# blue for under-represented, orange for over, a grey-navy midpoint; equal steps on each arm.
HEAT_MID = mix(NAVY, MUTED, 0.30)
ENRICH = [(0, 0.5, BLUE), (0.5, 0.8, mix(HEAT_MID, BLUE, 0.5)), (0.8, 1.25, HEAT_MID),
          (1.25, 2, mix(HEAT_MID, ORANGE, 0.5)), (2, float("inf"), ORANGE)]


def _lum(c):
    ch = [v / 255.0 for v in c]
    ch = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in ch]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


CELL_INK = RGBColor(0x01, 0x06, 0x0E)   # near-black navy: reaches 4.5:1 on any fill where white falls short


def ink_on(fill):
    """White or navy, whichever reads better on the fill. On the mid blues neither reaches WCAG's 4.5:1 for small
    text, so those cells take CELL_INK, which does (KB §69.222)."""
    best = WHITE if contrast(WHITE, fill) >= contrast(NAVY, fill) else NAVY
    if contrast(best, fill) >= 4.5:
        return best
    assert contrast(CELL_INK, fill) >= 4.5, fill
    return CELL_INK


def bin_label(lo, hi):
    return ("under ×%g" % hi if lo == 0 else "over ×%g" % lo if hi == float("inf") else "×%g–%g" % (lo, hi))


def heat_fill(scale, v):
    if scale == "enrich":
        return next(col for lo, hi, col in ENRICH if lo <= v < hi)
    v = max(0.0, min(1.0, v))                # a share 0-1: one hue, navy-dark to sky (magnitude, dark ground)
    return mix(TINT, BLUE, 2 * v) if v < 0.5 else mix(BLUE, SKY, 2 * v - 1)


def heat_table(s, c, x, y, w, h):
    """Cells coloured by value with the value in each, one panel per map side by side sharing the row names: rows
    and panels named in final.py (rows checked against the record), values from the reader. scale "enrich" uses the
    five bins above with their key; any other a 0-1 share on one hue. Optional per panel: an area column (areas),
    a second line under each row name (row_notes, row_note its wording), a line under each column (col_notes,
    col_note; col_flag: values under it in bold white), the diagonal bold (diag)."""
    data = chart_values(c)
    panels = c.get("panels") or [None] * len(data)
    rows, cols = c["rows"], c["cols"]
    for p in data:                           # the record's row names must be final.py's, in its order
        assert list(p["rows"]) == list(rows), (c["data"], p["rows"], rows)
        assert len(p["values"]) == len(rows) and all(len(r) == len(cols) for r in p["values"]), c["data"]
        assert "cols" not in p or len(p["cols"]) == len(cols), c["data"]
    lab_w, area_w, gap = c.get("label_w", 150) * PT, c.get("area_w", 0) * PT, c.get("gap", 26) * PT
    pw = (w - lab_w - gap * (len(panels) - 1)) / float(len(panels))
    cw = (pw - area_w) / float(len(cols))
    top = y
    if c.get("scale") == "enrich":           # the key: its name, then the five bins
        tf = middle(s, x, top, lab_w + area_w - 10 * PT, 18 * PT, c["key_label"], 11, color=MUTED)
        tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
        kx = x + lab_w + area_w
        for lo, hi, col in ENRICH:
            shape(s, MSO_SHAPE.RECTANGLE, kx, top + 3 * PT, 12 * PT, 12 * PT, col)
            label = bin_label(lo, hi)
            middle(s, kx + 16 * PT, top, text_width(label, 11) + 4 * PT, 18 * PT, label, 11, color=INK)
            kx += 16 * PT + text_width(label, 11) + 18 * PT
        top += 28 * PT
    if panels[0]:
        for i, title in enumerate(panels):
            head(s, x + lab_w + i * (pw + gap), top, pw, title)
        top += 22 * PT
    hh = c.get("head_h", 32) * PT
    for i in range(len(panels)):
        px = x + lab_w + i * (pw + gap)
        if area_w:
            tf = textbox(s, px, top, area_w - 8 * PT, hh, anchor=MSO_ANCHOR.BOTTOM)
            no_bullet(tf.paragraphs[0])
            tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
            style(tf.paragraphs[0].add_run(), 10.5, color=MUTED).text = c.get("area_head", "area")
        for j, name in enumerate(cols):
            tf = textbox(s, px + area_w + j * cw, top, cw, hh, anchor=MSO_ANCHOR.BOTTOM)
            no_bullet(tf.paragraphs[0])
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
            style(tf.paragraphs[0].add_run(), 11.5, bold=True, color=INK).text = name
    top += hh + 4 * PT
    bottom = y + h - (20 * PT if c.get("col_note") else 0)
    rh = (bottom - top) / float(len(rows))
    size = c.get("cell_size", 12)
    for i, p in enumerate(data):
        px = x + lab_w + i * (pw + gap)
        for r, vals in enumerate(p["values"]):
            cy = top + r * rh
            if area_w:
                a = p["areas"][r]
                middle(s, int(px), int(cy), int(area_w - 8 * PT), int(rh), "%.1f%%" % (100 * a) if a >= 0.0005
                       else "< 0.1%", 11, color=MUTED).paragraphs[0].alignment = PP_ALIGN.RIGHT
            for j, v in enumerate(vals):
                fill = heat_fill(c.get("scale"), v)
                cell = shape(s, MSO_SHAPE.RECTANGLE, int(px + area_w + j * cw + 1 * PT), int(cy + 1 * PT),
                             int(cw - 2 * PT), int(rh - 2 * PT), fill)   # a 2 pt ground gap between cells
                say(cell, c["fmt"] % (100 * v if c.get("percent") else v), size, color=ink_on(fill),
                    bold=bool(c.get("diag")) and r == j)
        if c.get("col_note"):
            for j, v in enumerate(p["col_notes"]):
                flag = v < c.get("col_flag", -1)
                tf = line(s, int(px + area_w + j * cw), int(bottom + 4 * PT), int(cw), 14 * PT,
                          c["col_note"] % (100 * v), 10.5, color=WHITE if flag else MUTED, bold=flag)
                tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    notes = data[0].get("row_notes") if c.get("row_note") else None
    for r, label in enumerate(rows):         # row names, right-aligned against the first panel
        tf = textbox(s, x, int(top + r * rh), int(lab_w - 12 * PT), int(rh), anchor=MSO_ANCHOR.MIDDLE)
        p0 = tf.paragraphs[0]
        no_bullet(p0)
        p0.alignment = PP_ALIGN.RIGHT
        style(p0.add_run(), c.get("label_size", 12), color=INK).text = label
        if notes:
            p1 = tf.add_paragraph()
            no_bullet(p1)
            p1.alignment = PP_ALIGN.RIGHT
            style(p1.add_run(), 10.5, color=MUTED).text = c["row_note"] % (100 * notes[r])
    if c.get("corner"):                      # what the rows and the columns are, over the row names (a list: lines)
        tf = textbox(s, x, int(top - hh - 4 * PT), int(lab_w - 12 * PT), hh, anchor=MSO_ANCHOR.BOTTOM)
        for k, text in enumerate([c["corner"]] if isinstance(c["corner"], str) else c["corner"]):
            p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
            no_bullet(p)
            p.alignment = PP_ALIGN.RIGHT
            style(p.add_run(), 10.5, color=MUTED).text = text


def chart_slide(s, f):
    """A FIGURES entry with a `chart`: the chart drawn as shapes, its tiles beneath or, where the chart has a width or
    tile_cols is set, beside it in tile_cols columns (1 by default). A list of charts places each in its `box` (x, y,
    w, h in pt from the content's top left)."""
    specs = f["chart"] if isinstance(f["chart"], list) else [f["chart"]]
    beside = bool(f.get("tile_cols")) or any("w" in c and "box" not in c for c in specs)
    right, foot = MARGIN, BODY_Y
    for c in specs:
        if "box" in c:
            bx, by, bw, bh = (v * PT for v in c["box"])
        elif beside:
            bx, by, bw, bh = 0, 0, c["w"] * PT, BOTTOM - BODY_Y
        else:
            bx, by, bw, bh = 0, 0, CONTENT_W, c["h"] * PT
        {"lines": line_chart, "heat": heat_table}.get(c.get("kind"), dot_chart)(s, c, MARGIN + bx, BODY_Y + by, bw, bh)
        right, foot = max(right, MARGIN + bx + bw), max(foot, BODY_Y + by + bh)
    if beside:
        x, cols = right + 24 * PT, f.get("tile_cols", 1)
        n = -(-len(f["tiles"]) // cols)
        stat_tiles(s, f["tiles"], x, BODY_Y, RIGHT - x, cols, (BOTTOM - BODY_Y - (n - 1) * 12 * PT) // n)
    else:
        tile_row(s, f["tiles"], foot + 12 * PT)
    return s


def evidence_slide(prs, f):
    """Back at Athabasca Valles: the type-area figure left; right, each line of evidence as a row with its verdict
    chip and the numbers behind it as bars, the deciding one bright; the answer in a band beneath (KB §69.186)."""
    s = new(prs, f["title"], f.get("group"))
    if f.get("frames"):                      # the sheet's frames, titles, key and scale bar as slide text (§69.211)
        w, h = frame_grid(s, f, image_path(*f["images"][0]), f["side_h"] * PT)
    else:
        w, h = add_pic(s, image_path(*f["images"][0]), MARGIN, BODY_Y, h=f["side_h"] * PT)
    x0 = MARGIN + w + 24 * PT
    cw = RIGHT - x0
    band_y = BODY_Y + h + 16 * PT
    n, gap = len(f["rows"]), 8 * PT
    rh = int((band_y - 16 * PT - BODY_Y - (n - 1) * gap) / n)
    nw, lw, vw = 116 * PT, 80 * PT, 46 * PT  # name column, bar labels, room for the value past the longest bar
    for k, r in enumerate(f["rows"]):
        color, glyph = STATUS[r["kind"]]
        y = BODY_Y + k * (rh + gap)
        card(s, x0, y, cw, rh)
        say(shape(s, MSO_SHAPE.OVAL, x0 + 12 * PT, y + 11 * PT, 22 * PT, 22 * PT, color), glyph, 11.5)
        line(s, x0 + 42 * PT, y + 12 * PT, nw, 18 * PT, r["name"], 14, bold=True, color=WHITE)
        line(s, x0 + 12 * PT, y + 38 * PT, nw + 30 * PT, rh - 42 * PT, r["what"], 10.5, color=MUTED)
        bx = x0 + 12 * PT + nw + 38 * PT
        bar_x = bx + lw
        bar_w = RIGHT - 12 * PT - vw - bar_x
        top = max(v for _, v, _ in r["bars"])
        bh, pitch = 11 * PT, 18 * PT
        nb = len(r["bars"])
        by = y + (rh - (nb - 1) * pitch - bh) // 2 - (5 * PT if r.get("mark") else 0)
        for j, (label, v, text) in enumerate(r["bars"]):
            yy = by + j * pitch
            bl = max(int(2 * PT), int(bar_w * v / top))
            tf = middle(s, bx, yy - 4 * PT, lw - 8 * PT, bh + 8 * PT, label, 10.5, color=INK)
            tf.paragraphs[0].alignment = PP_ALIGN.RIGHT
            shape(s, MSO_SHAPE.RECTANGLE, bar_x, yy, bl, bh, SKY if j == 0 else GREY)
            middle(s, bar_x + bl + 5 * PT, yy - 4 * PT, vw, bh + 8 * PT, text, 10.5, color=WHITE if j == 0 else INK,
                   bold=j == 0)
        if r.get("mark"):                     # a reference value: a dashed line through the bars, named under them
            v, text = r["mark"]
            mx = bar_x + int(bar_w * v / top)
            rule(s, mx, by - 4 * PT, mx, by + (nb - 1) * pitch + bh + 4 * PT, MUTED, 1.0, dash=True)
            tf = line(s, mx - 50 * PT, by + (nb - 1) * pitch + bh + 5 * PT, 100 * PT, 14 * PT, text, 10.5, color=MUTED)
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    band = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN, band_y, CONTENT_W, BOTTOM - band_y, mix(TINT, BLUE, 0.55),
                 round_=0.12)
    say(band, f["answer"], 15, color=WHITE, align=PP_ALIGN.CENTER)   # centred, as the author set it (KB §69.200)
    band.text_frame.margin_left = band.text_frame.margin_right = Emu(22 * PT)
    return s


def limits_slide(prs, group):
    """Six limits, each card led by the number that sets it (KB §69.185; text cards until then)."""
    s = new(prs, "Limits", group)
    gap = 14 * PT
    cw, ch = (CONTENT_W - gap) // 2, int((BOTTOM - BODY_Y - 2 * gap) / 3)
    # each limit drawn: its head, its number as a bar on its own scale (two bars where the limit is a drop), one
    # short line (a number and two or three sentences until KB §69.197)
    lab_w, val_w, bh, pitch = 132 * PT, 92 * PT, 11 * PT, 19 * PT
    for k, (h, bars, body) in enumerate(F.LIMITS):
        x, y = MARGIN + (k % 2) * (cw + gap), BODY_Y + (k // 2) * (ch + gap)
        card(s, x, y, cw, ch)
        ix, iw = x + 18 * PT, cw - 36 * PT
        line(s, ix, y + 10 * PT, iw, 22 * PT, h, 15, bold=True, color=SKY)
        track_x, track_w = ix + lab_w, iw - lab_w - val_w
        by = y + 40 * PT + (2 - len(bars)) * pitch // 2
        for j, (label, v, top, text) in enumerate(bars):
            yy = by + j * pitch
            middle(s, ix, yy - 4 * PT, lab_w - 8 * PT, bh + 8 * PT, label, 11.5, color=MUTED)
            shape(s, MSO_SHAPE.RECTANGLE, track_x, yy, track_w, bh, mix(TINT, NAVY, 0.55))
            shape(s, MSO_SHAPE.RECTANGLE, track_x, yy, max(int(track_w * v / top), 2 * PT), bh, SKY)
            middle(s, track_x + track_w + 8 * PT, yy - 4 * PT, val_w - 8 * PT, bh + 8 * PT, text, 12, color=WHITE,
                   bold=True)
        line(s, ix, y + ch - 30 * PT, iw, 20 * PT, KB_REF.sub("", body).strip().rstrip("."), 12.5, color=INK)
    speak(s, "Limits", "; ".join("%s %s" % (h, ", ".join(KB_REF.findall(body))) for h, _, body in F.LIMITS))


def conclusions_slide(prs, group):
    """The conclusions as six numbers, each with what it says, and the answer beneath (KB §69.185)."""
    s = speak(new(prs, "Conclusions", group), "Conclusions", "§69.151 and the paper's Conclusions")
    # the question's answer as a scorecard: what it asks about, the verdict as the board's chip, what decided it
    # (six number tiles until KB §69.198)
    head(s, MARGIN, BODY_Y, CONTENT_W, "Can the mosaic tell them apart?")
    gap, top, n = 10 * PT, BODY_Y + 26 * PT, len(F.CONCLUSIONS)
    ay = BOTTOM - 64 * PT
    rh = (ay - 14 * PT - top - (n - 1) * gap) // n
    for k, (what, kind, word, why) in enumerate(F.CONCLUSIONS):
        color, glyph = STATUS[kind]
        y = top + k * (rh + gap)
        card(s, MARGIN, y, CONTENT_W, rh)
        middle(s, MARGIN + 22 * PT, y, 190 * PT, rh, what, 20, color=WHITE).paragraphs[0].runs[0].font.name = HEAD
        say(shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN + 216 * PT, y + (rh - 28 * PT) // 2, 150 * PT, 28 * PT,
                  color, round_=0.5), glyph + "  " + word, 13)
        middle(s, MARGIN + 388 * PT, y, CONTENT_W - 404 * PT, rh, why, 15, color=INK)
    band = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN, ay, CONTENT_W, BOTTOM - ay, mix(TINT, BLUE, 0.55),
                 round_=0.12)
    say(band, F.ANSWER, 16, color=WHITE, align=PP_ALIGN.CENTER)   # centred like the other answer bands (KB §69.200)
    band.text_frame.margin_left = band.text_frame.margin_right = Emu(22 * PT)


def catalogue_slide(prs, kick):
    """The original products as a catalogue: a picture, the product, its number, who it is for, its limit and where
    it is (KB §69.164, §69.167; one slide for the table and the audiences' cards since KB §69.185)."""
    title = "Original work: five products, and who each is for"
    s = new(prs, title, kick)
    n, gap = len(F.ORIGINAL_WORK), 12 * PT
    tw, th = (CONTENT_W - (n - 1) * gap) // n, 360 * PT
    ih = th - 166 * PT                       # the picture takes the room the limit line left (tw * 0.9 until KB §69.197)
    for k, p in enumerate(F.ORIGINAL_WORK):
        x, y = MARGIN + k * (tw + gap), BODY_Y
        card(s, x, y, tw, th)
        path, box = p["thumb"]
        add_pic(s, thumb(os.path.join(HERE, path), box, tw, ih), x, y, w=tw, h=ih)
        yy, iw = y + ih + 10 * PT, tw - 24 * PT
        line(s, x + 12 * PT, yy, iw, 34 * PT, p["product"], 13, bold=True, color=WHITE)
        line(s, x + 12 * PT, yy + 38 * PT, iw, 40 * PT, p["hero"], 16, font=HEAD, color=SKY)
        line(s, x + 12 * PT, yy + 82 * PT, iw, 32 * PT, "For: " + p["user"], 12, color=INK)
        # each product's limit was a line here until KB §69.197: the limits slide draws them
        line(s, x + 12 * PT, y + th - 22 * PT, iw, 14 * PT, p["where"], 10.5, color=MUTED)
    for sh in s.shapes:
        if sh.shape_type == 13:
            sh._element.nvPicPr.cNvPr.set("descr", title)
    note(s, F.NOT_ORIGINAL, BODY_Y + th + 10 * PT, size=11)
    speak(s, title, "; ".join("%s %s (%s)" % (p["product"], p["kb"], p["where"]) for p in F.ORIGINAL_WORK)
          + "; §69.167")


def get_it_slide(prs, kick):
    """Where the work is (a QR code to the repository), how to read and reuse it, and how its numbers can be checked
    (KB §69.167; one slide for two of cards since KB §69.185)."""
    G = F.GET_IT
    title = "Get it, read it, check it"
    s = new(prs, title, kick)
    buf = io.BytesIO()
    segno.make(G["url"], error="m").save(buf, kind="png", scale=12, border=2, dark="#0E2841", light="#FFFFFF")
    q = 150 * PT
    s.shapes.add_picture(io.BytesIO(buf.getvalue()), Emu(MARGIN), Emu(BODY_Y), Emu(q), Emu(q))
    s.shapes[-1]._element.nvPicPr.cNvPr.set("descr", "QR code: " + G["url_text"])
    x = MARGIN + q + 24 * PT
    line(s, x, BODY_Y + 4 * PT, RIGHT - x, 20 * PT, "Get it", 16, bold=True, color=SKY)
    line(s, x, BODY_Y + 28 * PT, RIGHT - x, 18 * PT, G["url_text"], 15, color=WHITE)
    cx = x
    for r in G["releases"]:
        w = text_width(r, 12) + 26 * PT
        say(shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx, BODY_Y + 62 * PT, w, 26 * PT, TINT, round_=0.5), r, 12,
            color=INK)
        cx += w + 10 * PT
    line(s, x, BODY_Y + 100 * PT, RIGHT - x, 18 * PT, G["restore"], 13, italic=True, color=MUTED)
    fy = BODY_Y + 166 * PT
    issue_cards(s, G["facts"], 3, fy, 92 * PT, 13)
    ry = fy + 106 * PT
    head(s, MARGIN, ry, 400 * PT, G["record_head"])
    n, ag = len(G["record"]), 24 * PT
    nw, ny, nh = (CONTENT_W - (n - 1) * ag) // n, ry + 20 * PT, BOTTOM - ry - 20 * PT
    for k, (h, text) in enumerate(G["record"]):
        nx = MARGIN + k * (nw + ag)
        card(s, nx, ny, nw, nh)
        line(s, nx + 12 * PT, ny + 9 * PT, nw - 24 * PT, 18 * PT, h, 13, bold=True, color=WHITE)
        line(s, nx + 12 * PT, ny + 29 * PT, nw - 24 * PT, nh - 32 * PT, text, 11.5, color=INK)
        if k:
            rule(s, nx - ag + 5 * PT, ny + nh // 2, nx - 5 * PT, ny + nh // 2, SKY, 1.75, arrow=True)
    speak(s, title, "§45, §57.4, §69.3, §69.42, §69.130, §69.150; README.md, docs/backup.md, CITATION.cff, "
                    "docs/scripts.md, build/logs/, .github/workflows/")


def balanced(s, x, y, w, h, text, size, **kw):
    """Text in two lines broken at the ", " that best balances them (KB §69.214: the title's subtitle wrapped to
    leave "Visible and Infrared" alone on slide 1, and broke "Impact / Craters" on slide 51)."""
    cuts = [i for i in range(len(text)) if text.startswith(", ", i)]
    cut = min(cuts, key=lambda i: abs(text_width(text[:i + 1], size, bold=False) - text_width(text[i + 2:], size,
                                                                                               bold=False)))
    a, b = text[:cut + 1], text[cut + 2:]
    assert max(text_width(a, size, bold=False), text_width(b, size, bold=False)) <= w - 14 * PT, (a, b)
    tf = line(s, x, y, w, h, a, size, **kw)
    p = tf.paragraphs[0]
    p.add_line_break()
    style(p.add_run(), size, **kw).text = b
    return tf


def title_slide(prs):
    """The title slide, as the interim's (build_interim_live.py lines 401-412)."""
    s = blank(prs, dark=True)
    hero_image(s, VISIBLE, CANYON, CREDIT_VIS, GRID)
    veil(s, [(0, 97), (45, 93), (100, 38)])
    kicker(s, "Final presentation  ·  " + F.COURSE_NAME, y=152 * PT, dark=True)
    line(s, MARGIN, 170 * PT, 700 * PT, 70 * PT, F.DECK_TITLE, 54, font=HEAD, color=WHITE)
    subtitle = F.TITLE[len(F.DECK_TITLE) + 2:] if F.TITLE.startswith(F.DECK_TITLE + ": ") else F.TITLE   # not twice
    balanced(s, MARGIN, 246 * PT, 500 * PT, 56 * PT, subtitle, 20, color=PALE)
    line(s, MARGIN, 322 * PT, 500 * PT, 22 * PT, F.AUTHOR, 16, bold=True, color=WHITE)
    line(s, MARGIN, 344 * PT, 500 * PT, 18 * PT, F.TALK_DATE + "  ·  data frozen " + F.FREEZE_DATE, 12, color=PALE)
    credit(s, CREDIT_VIS)
    speak(s, "title")
    no_footer.append(len(prs.slides._sldIdLst))


# ------------------------------------------------------------ the final deck's own slides
KB_REF = re.compile(r"\s*\((§[^)]*)\)")      # "(§40.1, §43.2)" at the end of a limit: to the notes, off the slide
SPOKEN = set()                               # the NOTES keys used; every one must be (KB §69.162)
SCRIPT = []                                  # (slide id, NOTES key) in talk order, for the rehearsal script
SECTION_STARTS = []                          # (name, slide id): PowerPoint's sections, set before the save (§69.219)


def notes(s, text):
    """Speaker notes set as given (the bibliography's, which counts its own entries)."""
    s.notes_slide.notes_text_frame.text = text
    return s


def speak(s, key, sources=None):
    """Speaker notes from final.NOTES[key], the talking points, then the KB sections behind the slide (KB §69.9: no
    KB reference on a slide). A slide with no note fails the build (KB §69.162)."""
    if key not in F.NOTES:
        sys.exit("no speaker note in final.NOTES for %r" % key)
    SPOKEN.add(key)
    SCRIPT.append((s.slide_id, key))
    text = F.NOTES[key]
    if sources:
        text += "\n\nSources: the project's knowledge base (PROJECT-KNOWLEDGE.md) " + sources + "."
    return notes(s, text)


def talk_parts():
    """The talk's six parts, (name, line), read from FIGURES' sections and ORIGINAL_PART (the outline's and the
    dividers' one source)."""
    return [f["section"] for f in F.FIGURES if "section" in f] + [F.ORIGINAL_PART]


def part_tracker(s, n, y=272 * PT):
    """Where a part sits in the talk (KB §69.217): the outline's six numbered dots on a rule, each part's name under
    its dot, the part opening in the deck's accent, the others dim; the dividers had only "Part 0n"."""
    parts = talk_parts()
    pitch, d = 104 * PT, 26 * PT
    rule(s, MARGIN + d // 2, y + d // 2, MARGIN + (len(parts) - 1) * pitch + d // 2, y + d // 2, MUTED, 1.0)
    for i, (head, _) in enumerate(parts):
        x = MARGIN + i * pitch
        now = i + 1 == n
        dot(s, x, y, d, "%02d" % (i + 1), fill=SKY if now else TINT, color=NAVY if now else MUTED, size=11)
        assert text_lines(head, pitch - 10 * PT, 10.5, bold=True) <= 2, head
        line(s, x, y + d + 6 * PT, pitch - 10 * PT, 30 * PT, head, 10.5, bold=now, color=WHITE if now else MUTED)


def divider(prs, number, head, blurb, night, kick=None):
    """A part's opening: the Ius mosaic, a veil, the part's number, name and one line (the interim's results slide).
    kick replaces "Part <number>" (the appendix's, KB §69.168); a numbered part shows where it sits (§69.217)."""
    s = blank(prs, dark=True)
    bg, cr = (NIGHT, CREDIT_NIGHT) if night else (VISIBLE, CREDIT_VIS)
    hero_image(s, bg, CANYON, cr, GRID)
    veil(s, [(0, 94), (60, 86), (100, 60)])
    kicker(s, kick or "Part " + number, y=112 * PT, dark=True)
    line(s, MARGIN, 130 * PT, CONTENT_W, 56 * PT, head, 44, font=HEAD, color=WHITE)
    line(s, MARGIN, 192 * PT, 620 * PT, 40 * PT, blurb, 16, color=PALE)
    if number:
        part_tracker(s, int(number))
    credit(s, cr)
    no_footer.append(len(prs.slides._sldIdLst))
    SECTION_STARTS.append((head, s.slide_id))
    return speak(s, "Part: " + head)


def contribution_slides(prs, kick):
    """The part on what the project leaves: the products as a catalogue, a slide for each product shown, the two
    findings with their pictures, and how to get and check it all (KB §69.163–§69.167; condensed, KB §69.185)."""
    catalogue_slide(prs, kick)
    for f in F.ORIGINAL_SLIDES + F.FINDING_SLIDES:
        speak(figure_slide(prs, dict(f, group=kick)), f["title"], f["source"])
    get_it_slide(prs, kick)


def question_slide(prs, group):
    """The question and the four goals, as the interim's goals slide."""
    s = speak(new(prs, "The question and the goals", group), "The question and the goals", "§14.4")
    line(s, MARGIN, BODY_Y, CONTENT_W, 90 * PT, F.QUESTION, 23, font=HEAD, italic=True, color=WHITE)   # 19 pt until the history left it (KB §69.197)
    gap = 16 * PT
    cw = int((CONTENT_W - 3 * gap) / 4)
    for i, (h, g) in enumerate(F.GOALS):     # a word or two large, one line beneath (KB §69.185)
        x = MARGIN + i * (cw + gap)
        card(s, x, 216 * PT, cw, 236 * PT)
        dot(s, x + 18 * PT, 236 * PT, 32 * PT, i + 1, size=14)
        line(s, x + 18 * PT, 284 * PT, cw - 36 * PT, 30 * PT, h, 21, font=HEAD, color=WHITE)
        line(s, x + 18 * PT, 322 * PT, cw - 36 * PT, 124 * PT, g, 15, color=INK)


prs = deck()
no_footer = []                               # slide numbers that carry no footer
title_slide(prs)
SECTION_STARTS.append(("Opening", prs.slides[0].slide_id))


def outline_slide(prs):
    """The talk in six parts, the last, the original work, on a card (KB §69.168). The parts are read from FIGURES'
    sections and ORIGINAL_PART, so the outline cannot drift from the deck."""
    parts = talk_parts()
    s = new(prs, "The talk in six parts", "Outline")
    row = 60 * PT
    for i, (head, blurb) in enumerate(parts):
        y = BODY_Y + i * (row + 4 * PT)
        if i == len(parts) - 1:
            card(s, MARGIN - 10 * PT, y - 8 * PT, CONTENT_W + 20 * PT, row)
        dot(s, MARGIN, y, 30 * PT, "%02d" % (i + 1), size=11)
        line(s, MARGIN + 46 * PT, y, 290 * PT, 30 * PT, head, 20, font=HEAD, color=WHITE)
        line(s, MARGIN + 346 * PT, y + 4 * PT, CONTENT_W - 346 * PT, 40 * PT, blurb, 15, color=PALE)
    assert len(parts) == 6, "the outline's title says six parts"
    speak(s, "The talk in six parts")


outline_slide(prs)
part, group = 0, None
for f in F.FIGURES:
    if "section" in f:
        part += 1
        group = f["section"][0]
        divider(prs, "%02d" % part, f["section"][0], f["section"][1], night=part % 2 == 0)
    elif "group" in f:                       # a part with no divider (the opening question, KB §69.161)
        group = f["group"]
    if f.get("special") == "question":
        question_slide(prs, group)
    elif f.get("special") == "bands":
        data_slides(prs, group)              # two slides, each with its note
    elif f.get("special") == "correlation":
        pass                                 # drawn with the bands table by data_slides
    elif f.get("special") == "scoring":
        scoring_slide(prs, group)
    elif f.get("special") == "evidence":
        speak(evidence_slide(prs, dict(f, group=group)), f["title"], f["source"])
    elif f.get("special") == "pipeline":
        speak(pipeline_slide(prs, dict(f, group=group)), f["title"], f["source"])
    else:
        speak(figure_slide(prs, dict(f, group=group)), f["title"], f["source"])

# ------------------------------------------------------------ verdicts, limits, conclusions, next: in the last part,
# "The answer", whose divider opens FIGURES' last entry (one divider, not two, since KB §69.161)

verdict_slide(prs, group)
questions_slide(prs, group)    # the prospectus's questions (KB §69.205)
limits_slide(prs, group)
conclusions_slide(prs, group)

# ------------------------------------------------------------ the last part: what the project leaves (KB §69.165),
# then what next, which builds on it
part += 1
divider(prs, "%02d" % part, F.ORIGINAL_PART[0], F.ORIGINAL_PART[1], night=part % 2 == 0)
group = F.ORIGINAL_PART[0]
contribution_slides(prs, group)

s = speak(new(prs, "What next", group), "What next", "NEXT-STEPS.md §12.4 W6 and §14")
gap = 14 * PT
n = len(F.NEXT_STEPS)
cw = int((CONTENT_W - (n - 1) * gap) / n)
head(s, MARGIN, BODY_Y, CONTENT_W, "A limit, and the step that answers it")
# the limits as outlined tiles, named as on the limits slide (KB §69.186; led by the limits' numbers, which the limits
# slide repeated, until KB §69.197)
ty, th = BODY_Y + 26 * PT, 72 * PT
sy = ty + th + 40 * PT
for i, (limit, text) in enumerate(F.NEXT_STEPS):
    x = MARGIN + i * (cw + gap)
    outline(s, x, ty, cw, th, HAIR, 1.25)
    middle(s, x + 14 * PT, ty, cw - 28 * PT, th, limit, 14, color=SKY, bold=True)
    rule(s, x + cw // 2, ty + th + 8 * PT, x + cw // 2, sy - 8 * PT, SKY, 1.5, arrow=True)
    card(s, x, sy, cw, BOTTOM - sy)     # the cards down to the content's foot (196 pt, the foot empty, until KB §69.202)
    dot(s, x + 14 * PT, sy + 14 * PT, 26 * PT, i + 1, size=12)
    step = line(s, x + 14 * PT, sy + 52 * PT, cw - 28 * PT, BOTTOM - sy - 64 * PT, text, 16, color=INK)
    step.paragraphs[0].line_spacing = 1.2   # 16 pt, opened up, fills the card; 17 pt broke unevenly (KB §69.202)
# the repository line that closed this slide is the "Get it" slide now (KB §69.185)


# ------------------------------------------------------------ the bibliography, from the paper's own references.bib
BIB = os.path.join(os.path.dirname(HERE), "Deliverables", "Final", "paper", "references.bib")
JOURNALS = {"Journal of Geophysical Research (Planets)": "J. Geophys. Res. Planets",
            "Journal of Geophysical Research": "J. Geophys. Res.",
            "Transactions, American Geophysical Union": "Trans. AGU",
            "Photogrammetric Engineering and Remote Sensing": "Photogramm. Eng. Remote Sens.",
            "Computer Vision, Graphics, and Image Processing": "Comput. Vis. Graph. Image Process.",
            "IEEE Transactions on Pattern Analysis and Machine Intelligence": "IEEE Trans. PAMI",
            "Remote Sensing of Environment": "Remote Sens. Environ.",
            "Space Science Reviews": "Space Sci. Rev.",
            "Planetary and Space Science": "Planet. Space Sci.",
            "Earth and Space Science": "Earth Space Sci."}


def _bibfields(body):
    """name = {braced value} or name = number, braces nested up to three deep."""
    out = {}
    for m in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|\d+)", body):
        out[m.group(1).lower()] = m.group(2)
    return out


def _plain(tex):
    """A BibTeX value as slide text: accents, ≥, & and spacing made plain, braces gone."""
    for a, b in [(r"{\'a}", "á"), (r"{\"u}", "ü"), (r"{\"o}", "ö"), (r"$\geq$", "≥"), (r"\&", "&"), ("~", " "),
                 ("--", "–")]:
        tex = tex.replace(a, b)
    return re.sub(r"\s+", " ", tex.replace("{", "").replace("}", "")).strip()


def _authors(raw):
    names = [n.strip() for n in re.split(r"\s+and\s+", raw.strip()[1:-1])]
    sur = [_plain(n.split(",")[0]) for n in names]
    if len(names) == 1:
        return sur[0]
    if len(names) == 2 and names[1] != "others":
        return sur[0] + " & " + sur[1]
    return sur[0] + " et al."


def bibliography(keys):
    """(lead, rest) per key in alphabetical order: lead 'Robbins & Hynek 2012', rest the title and where it appeared."""
    text = open(BIB, encoding="utf-8").read()
    entries = {m.group(2): (m.group(1).lower(), _bibfields(m.group(3)))
               for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", text, re.S)}
    missing = [k for k in keys if k not in entries]
    assert not missing, "BIBLIOGRAPHY keys not in references.bib: %s" % missing
    out = []
    for k in keys:
        kind, f = entries[k]
        val = lambda n: _plain(f[n][1:-1] if f[n].startswith("{") else f[n]) if n in f else ""
        where = JOURNALS.get(val("journal"), val("journal")) or val("booktitle") or val("publisher")
        if kind == "article":
            where += ", " + val("volume") + ", " + val("pages")
        elif kind == "inproceedings" and val("pages"):
            where += ", " + val("pages")
        elif kind == "misc" and val("url"):
            where += ", " + val("url").replace("https://", "")
        out.append((_authors(f["author"]) + " " + val("year"), val("title").rstrip(".") + ". " + where + "."))
    return sorted(out, key=lambda e: e[0].lower())


total = len(F.BIBLIOGRAPHY)
for title, keys in F.BIBLIOGRAPHY_SLIDES:                # two slides, each in two balanced columns (KB §69.173)
    s = new(prs, title, "Sources")
    if title == F.BIBLIOGRAPHY_SLIDES[0][0]:
        SECTION_STARTS.append(("Sources", s.slide_id))
    refs = bibliography(keys)
    gap = 24 * PT
    cw = (CONTENT_W - gap) // 2
    # an entry's height in lines, measured (characters until KB §69.195), plus its paragraph space
    size = [math.ceil(1.05 * text_width(a + ".  " + b, 11.5, bold=False) / float(cw - 8 * PT)) + 0.25
            for a, b in refs]
    half = min(range(1, len(refs)), key=lambda k: abs(sum(size[:k]) - sum(size[k:])))   # columns of equal length
    for c, col in enumerate((refs[:half], refs[half:])):
        tf = textbox(s, MARGIN + c * (cw + gap), BODY_Y - 4 * PT, cw, BOTTOM - BODY_Y + 4 * PT)
        for i, (lead, rest) in enumerate(col):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            no_bullet(p)
            p.space_before = Emu(0 if i == 0 else 4 * PT)
            style(p.add_run(), 11.5, bold=True, color=SKY).text = lead + ".  "   # 10.5 until the split of KB §69.195
            style(p.add_run(), 11.5, color=INK).text = rest
    notes(s, "The works behind the slides, %d of them over two slides, drawn from the paper's references.bib; the "
             "paper cites more (KB §69.161, §69.173)." % total)

# ------------------------------------------------------------ the close, after the bibliography
s = blank(prs, dark=True)
SECTION_STARTS.append(("Questions", s.slide_id))
hero_image(s, VISIBLE, CANYON, CREDIT_VIS, GRID)
veil(s, [(0, 97), (45, 93), (100, 38)])
line(s, MARGIN, 170 * PT, 700 * PT, 70 * PT, "Questions?", 54, font=HEAD, color=WHITE)
balanced(s, MARGIN, 246 * PT, 560 * PT, 56 * PT, F.TITLE, 18, color=PALE)
line(s, MARGIN, 322 * PT, 560 * PT, 22 * PT, F.AUTHOR + "  ·  " + F.COURSE_NAME, 14, color=WHITE)
credit(s, CREDIT_VIS)
speak(s, "Questions")
no_footer.append(len(prs.slides._sldIdLst))


# ------------------------------------------------------------ the appendix: backup slides for questions (KB §69.168)
divider(prs, None, "Backup slides", "Shown only if asked: the detail behind the talk", night=True, kick="Appendix")
s = new(prs, "Backup slides: contents", "Appendix")
first = len(prs.slides._sldIdLst) + 1          # the number the first backup slide will get
half = (len(F.APPENDIX) + 1) // 2
gap = 24 * PT
cw = (CONTENT_W - gap) // 2
contents, entries, backups = s, [], []      # each entry its own box, a link to its slide (KB §69.218)
for c, col in enumerate((F.APPENDIX[:half], F.APPENDIX[half:])):
    for i, f in enumerate(col):
        tf = textbox(s, MARGIN + c * (cw + gap), BODY_Y + i * 25.2 * PT, cw, 22 * PT)
        p = tf.paragraphs[0]
        no_bullet(p)
        num = "%d   " % (first + c * half + i)
        assert text_width(num + f["title"], 16, bold=False) <= cw - 4 * PT, f["title"]
        style(p.add_run(), 16, bold=True, color=SKY).text = num
        style(p.add_run(), 16, color=INK).text = f["title"]
        entries.append((tf._parent, first + c * half + i))
speak(s, "Backup slides: contents")
for f in F.APPENDIX:
    s = figure_slide(prs, dict(f, group="Appendix"))
    backups.append(s)
    # say: what the notes tell when the slide shows it rather than writes it (slide 58's key, KB §69.212)
    notes(s, "Backup slide, for questions. " + " ".join(p.rstrip(".") + "." for p in f.get("say") or f["points"])
          + "\n\nSources: the project's knowledge base (PROJECT-KNOWLEDGE.md) " + f["source"] + ".")

footer(prs, F.DECK_TITLE + "  ·  Final presentation", set(no_footer))
# Abbreviations, on the slide where each is first shown: in the footer band, right of the deck's name (KB §69.174)
from mars_theme import FOOT_Y                 # the footer line
ABBR_X = MARGIN + 190 * PT
by_id = {sl.slide_id: sl for sl in prs.slides}
placed, abbr_ids = set(), set()
for sid, key in SCRIPT:
    if key in F.ABBREVIATIONS and key not in placed:
        line(by_id[sid], ABBR_X, FOOT_Y - 3 * PT, W - MARGIN - 50 * PT - ABBR_X, 22 * PT, F.ABBREVIATIONS[key], 8.5,
             color=MUTED)
        placed.add(key)
        abbr_ids.add(sid)
assert placed == set(F.ABBREVIATIONS), "abbreviations for no slide: %s" % (set(F.ABBREVIATIONS) - placed)
# In questions, the backup slides are reached by a click (KB §69.218): each contents entry jumps to its slide, and
# each backup slide's footer band carries a link back, left of its number, where no abbreviation sits
def link(box, target):
    """A jump to a slide on an empty, unfilled rectangle over the text: a text box's own click action exports to
    PDF with a hidden 1.2 pt black copy of its text, a run's link underlined (both tried, KB §69.218)."""
    ov = shape(box.part.slide, MSO_SHAPE.RECTANGLE, box.left, box.top, box.width, box.height, None)
    ov.click_action.target_slide = target


assert len(entries) == len(backups) == len(F.APPENDIX)
for (box, number), sl in zip(entries, backups):
    assert prs.slides.index(sl) + 1 == number, (number, prs.slides.index(sl) + 1)
    link(box, sl)
    assert sl.slide_id not in abbr_ids, number   # the footer band's middle is the abbreviations' place
    tf = line(sl, W - MARGIN - 150 * PT, FOOT_Y - 2 * PT, 120 * PT, 14 * PT, "\u2190 Contents", 10.5, bold=True,
              align=PP_ALIGN.RIGHT, color=SKY)
    link(tf._parent, contents)
silent = [i for i, sl in enumerate(prs.slides, 1) if not sl.notes_slide.notes_text_frame.text.strip()]
assert not silent, "slides without a speaker note: %s" % silent
unused = sorted(set(F.NOTES) - SPOKEN)
assert not unused, "speaker notes in final.NOTES that no slide uses: %s" % unused



def tie_last_words(shapes):
    """No one-word last line (KB §69.202): a paragraph of three words or more has its last two words joined by a
    no-break space, so a wrap carries both down. Only where the pair takes under 0.55 of the box's width
    (text_width runs short): at 0.75 a wide pair left the word before it alone on a middle line (slide 14), and a
    narrow label could be forced past its box. Returns the count tied."""
    n = 0
    for sh in shapes:
        if sh.shape_type == 6:                # a group: its shapes
            n += tie_last_words(sh.shapes)
            continue
        if not sh.has_text_frame:
            continue
        tf = sh.text_frame
        inner = sh.width - (tf.margin_left or 0) - (tf.margin_right or 0)
        for p in tf.paragraphs:
            for r in p.runs:                  # a name never split at its hyphen: "U-" / "Net's" (KB §69.202)
                if "U-Net" in r.text:
                    r.text = r.text.replace("U-Net", "U\u2011Net")
            words = p.text.split(" ")
            runs = [r for r in p.runs if r.text]
            if len(words) < 3 or not runs or " " not in runs[-1].text.rstrip():
                continue
            r = runs[-1]
            if r.font.size is None or text_width(" ".join(words[-2:]), r.font.size.pt, bold=bool(r.font.bold)) \
                    > 0.55 * inner:
                continue
            body = r.text.rstrip()
            k = body.rfind(" ")
            r.text = body[:k] + "\u00a0" + body[k + 1:] + r.text[len(body):]
            n += 1
    return n


def alt_texts(prs):
    """Each picture's alt text names what it shows (KB §69.219): the slide's title, then the picture's own caption,
    the slide text set just above it (or, failing that, just below), so slide 4's four maps no longer share one
    description and slide 33's say more than 'image.png'. A picture that already names itself (the photographs'
    credits, the QR code) keeps its text."""
    from mars_theme import TITLE_Y
    clean = lambda x: re.sub(r"\s+", " ", x.replace("\u00a0", " ").replace("\u2011", "-")).strip()
    out = []
    for n, sl in enumerate(prs.slides, 1):
        texts = [sh for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip() and sh.shape_type != 13]
        heads = [clean(sh.text_frame.text) for sh in texts if sh.top == TITLE_Y and sh.left == MARGIN]
        title = heads[0] if heads else None   # new()'s title box; a divider or the close has none
        for pic in [sh for sh in sl.shapes if sh.shape_type == 13]:
            el = pic._element.nvPicPr.cNvPr
            d = el.get("descr") or ""
            if d and d != title and not re.search(r"\.(png|jpe?g)$", d):
                continue
            def near(tx, below):
                ov = min(tx.left + tx.width, pic.left + pic.width) - max(tx.left, pic.left)
                if ov < 0.5 * min(tx.width, pic.width) or clean(tx.text_frame.text) == title:
                    return False
                if below:
                    return pic.top + pic.height - 3 * PT <= tx.top <= pic.top + pic.height + 16 * PT
                return pic.top - 30 * PT <= tx.top + tx.height <= pic.top + 3 * PT
            assert title, (n, d)                  # a picture to describe sits on a titled slide
            cap = [tx for tx in texts if near(tx, False)] or [tx for tx in texts if near(tx, True)]
            # two captions over one picture are a scale's ends (slide 18's colour bar): read as a range
            cap = " – ".join(clean(tx.text_frame.text) for tx in sorted(cap, key=lambda tx: tx.left))
            el.set("descr", title + ((" " if title[-1] in "?!." else ". ") + cap if cap else ""))
            out.append((n, el.get("descr")))
    return out


ALT = alt_texts(prs)
assert not any(re.search(r"\.(png|jpe?g)$", d) for _, d in ALT), ALT


def sections(prs):
    """PowerPoint's sections (KB §69.219): the opening, each part from its divider, the sources, the close and the
    backup slides, so the slide sorter and the thumbnails group the 67 slides as the talk does. Ids are fixed
    (uuid5 of the name) so a rebuild repeats the file."""
    import uuid
    from lxml import etree
    P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
    P = "http://schemas.openxmlformats.org/presentationml/2006/main"
    order = [sl.slide_id for sl in prs.slides]
    starts = sorted(SECTION_STARTS, key=lambda ns: order.index(ns[1]))
    assert starts[0][1] == order[0] and len({n for n, _ in starts}) == len(starts), starts
    root = prs.part._element
    ext_lst = root.find("{%s}extLst" % P)
    if ext_lst is None:
        ext_lst = etree.SubElement(root, "{%s}extLst" % P)
    ext = etree.Element("{%s}ext" % P, uri="{521415D9-36F7-43E2-AB2F-B90AF26B5E84}")
    lst = etree.SubElement(ext, "{%s}sectionLst" % P14, nsmap={"p14": P14})
    bounds = [order.index(sid) for _, sid in starts] + [len(order)]
    for (name, _), a, b in zip(starts, bounds, bounds[1:]):
        sec = etree.SubElement(lst, "{%s}section" % P14, name=name,
                               id="{%s}" % str(uuid.uuid5(uuid.NAMESPACE_URL, "mars-final-deck/" + name)).upper())
        ids = etree.SubElement(sec, "{%s}sldIdLst" % P14)
        for sid in order[a:b]:
            etree.SubElement(ids, "{%s}sldId" % P14, id=str(sid))
    ext_lst.insert(0, ext)
    return [(name, b - a) for (name, _), a, b in zip(starts, bounds, bounds[1:])]


SECTIONS = sections(prs)


def slide_titles(prs):
    """Each slide's title box marked as its title placeholder (KB §69.222), so PowerPoint's slide list and "go to
    slide", the PDF's bookmarks and a screen reader name the slide rather than "Slide 14". The box is new()'s at
    TITLE_Y (or, on the title, divider and closing slides, which have none, the largest type on the slide). Its
    text, place and look are unchanged: every property the master's title style would give is set on the box."""
    from mars_theme import TITLE_Y
    P = "http://schemas.openxmlformats.org/presentationml/2006/main"
    out = []
    for n, sl in enumerate(prs.slides, 1):
        texts = [sh for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip() and sh.shape_type != 13]
        heads = [sh for sh in texts if sh.top == TITLE_Y and sh.left == MARGIN]
        if not heads:
            size = lambda sh: max((r.font.size or 0) for p in sh.text_frame.paragraphs for r in p.runs)
            top = max(size(sh) for sh in texts)
            heads = [sh for sh in texts if size(sh) == top]
        assert len(heads) == 1, (n, [sh.text_frame.text for sh in heads])
        sp = heads[0]._element
        assert sp.tag == "{%s}sp" % P and not sp.xpath("./p:nvSpPr/p:nvPr/p:ph"), n
        sp.nvSpPr.cNvPr.set("name", "Title %d" % sp.nvSpPr.cNvPr.id)
        sp.nvSpPr.cNvSpPr.attrib.pop("txBox", None)
        sp.nvSpPr.nvPr.insert(0, etree.SubElement(sp.nvSpPr.nvPr, "{%s}ph" % P, type="title"))
        out.append((n, heads[0].text_frame.text))
    return out


TITLES = slide_titles(prs)
assert len(TITLES) == len(prs.slides)
assert sum(k for _, k in SECTIONS) == len(prs.slides), SECTIONS
tied = sum(tie_last_words(sl.shapes) for sl in prs.slides)

cp = prs.core_properties                      # python-pptx's defaults name its own author (KB §69.9)
cp.author = cp.last_modified_by = F.AUTHOR
cp.title, cp.subject, cp.comments, cp.keywords = F.TITLE, "Final presentation", "", ""
cp.revision = 1
prs.save(OUT)


def write_script(path):
    """The talk as a rehearsal script (KB §69.170): every spoken slide's note, numbered as in the deck, grouped by
    part, with each part's length at 140 words a minute. Written beside the deck from the same NOTES, so the two
    cannot disagree; the backup slides are left out."""
    number = {sl.slide_id: i for i, sl in enumerate(prs.slides, 1)}
    parts, cur = [], ["Opening", []]
    for sid, key in SCRIPT:
        if key == "Part: Backup slides":       # the appendix: not part of the talk
            break
        if key.startswith("Part: "):
            parts.append(cur)
            cur = [key[6:], []]
        cur[1].append((number[sid], key, F.NOTES[key]))
    parts.append(cur)
    words = lambda items: sum(len(t.split()) for _, _, t in items)
    total = sum(words(p[1]) for p in parts)
    out = ["# %s: the talk, slide by slide" % F.DECK_TITLE, "",
           "Speaker notes for the final presentation of %s, %s. Written by `build/build_final_deck.py` from "
           "`build/final.py` each time the deck is built; edit `final.py`, not this file. About %d words, %.0f minutes "
           "spoken at 140 words a minute, plus time on the figures. The backup slides after the bibliography are "
           "not included." % (F.TALK_DATE, F.COURSE_NAME, total, total / 140.0), "",
           "| Part | Slides | Minutes spoken |", "|---|---|---|"]
    for name, items in parts:
        out.append("| %s | %d–%d | %.1f |" % (name, items[0][0], items[-1][0], words(items) / 140.0))
    for name, items in parts:
        out += ["", "## " + name]
        for n, key, text in items:
            title = key[6:] if key.startswith("Part: ") else ("Title" if key == "title" else key)
            out += ["", "**%d. %s**" % (n, title), "", text]
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("wrote", path)


write_script(os.path.splitext(OUT)[0] + " - Speaker Notes.md")
print("wrote", OUT, "-", len(prs.slides._sldIdLst), "slides;", tied, "paragraphs' last words tied")
