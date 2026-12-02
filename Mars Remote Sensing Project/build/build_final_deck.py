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
    if key not in _TIGHT:
        im = Image.open(path).convert("RGB").crop(box)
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
        w, h = add_pic(s, m, MARGIN, BODY_Y, h=FIG_H)   # height; takeaways, then the legend, on the right
        x = MARGIN + w + 24 * PT
        tw = RIGHT - x
        ph = f.get("points_h", 176) * PT     # points_h (pt): more room when the takeaways run long
        lw_px, lh_px = png_size(lg)
        if f.get("legend_xy"):               # legend_xy (pt: x, y, width): the legend in the free room beside
            lx, ly, lw = [v * PT for v in f["legend_xy"]]   # frame B, the column all the tiles' (KB §69.192)
            add_pic(s, lg, lx, ly, w=lw, h=int(lw * lh_px / lw_px))
            ph = FIG_H
        if f.get("tiles"):                   # number tiles above the legend, two to a row where they fit (KB §69.192)
            cols = 2 if tw >= 300 * PT else 1
            rows = -(-len(f["tiles"]) // cols)
            stat_tiles(s, f["tiles"], x, BODY_Y, tw, cols, (ph - (rows - 1) * 12 * PT) // rows)
        else:
            bullets(s, f["points"], size=14, top=BODY_Y, height=ph, space=6, left=x, width=tw)
        if f.get("legend_xy"):
            return True
        y = BODY_Y + ph + 8 * PT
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
    lw_px, lh_px = png_size(lg)
    max_w = 300 * PT
    if lw_px > 3 * lh_px:                    # one wide row of items: regrouped to fit the room (KB §69.16)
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
    paths = [image_path(k, r) for k, r in f["images"]]
    if f.get("crop"):                        # crop: one box per image, or None to keep it whole
        paths = [cropped(p, b) if b else p for p, b in zip(paths, f["crop"])]
    if len(paths) == 1:
        px_w, px_h = png_size(paths[0])
        aspect = px_w / float(px_h)
        side_h = f.get("side_h", 0) * PT or FIG_H   # side_h (pt): a wide figure drawn left at this height
        if side_h * aspect <= SIDE_MAX_W or f.get("side_h"):   # a tall figure: figure left, takeaways right
            w, fh = add_pic(s, paths[0], MARGIN, BODY_Y, h=side_h)
            x = MARGIN + w + 24 * PT
            tw = RIGHT - x
            if f.get("tiles") or f.get("compare") or f.get("timeline"):   # beside the figure, points beneath
                y = BODY_Y                                                    # (KB §69.187)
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
                if f.get("answer"):           # the takeaway in the answer band of slides 33 and 36 (KB §69.195)
                    foot = BODY_Y + fh + (MAT if light(paths[0]) else 0)   # its foot on the figure's (or its mat's)
                    bh = min(foot - y, 84 * PT)
                    band = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, foot - bh, tw, bh, mix(TINT, BLUE, 0.55),
                                 round_=0.12)
                    say(band, f["answer"], 15, color=WHITE, align=PP_ALIGN.LEFT)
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
            add_pic(s, paths[0], MARGIN + (CONTENT_W - w) // 2, BODY_Y, w=w, h=h)
            y = BODY_Y + h + 12 * PT + (MAT if light(paths[0]) else 0)
            if f.get("tiles"):                # a row of number tiles under the chart (KB §69.187)
                tile_row(s, f["tiles"], y)
            else:
                below(s, f, y)
    elif f.get("stack"):                     # figures stacked in the left column, takeaways right (KB §69.169)
        gap = 10 * PT + (MAT if any(light(p) for p in paths) else 0)   # room for a white mat
        aspects = [png_size(p)[0] / float(png_size(p)[1]) for p in paths]
        caps = f.get("captions") or [None] * len(paths)   # captions: slide text over a picture cut free of its own
        cap_h = 18 * PT                                   # small labels (KB §69.195)
        room = FIG_H - gap * (len(paths) - 1) - cap_h * sum(1 for c in caps if c)
        w = min(f["stack"] * PT, int(room / sum(1 / a for a in aspects)))
        y = BODY_Y
        for p, c in zip(paths, caps):
            if c:
                line(s, MARGIN, y - 2 * PT, w, cap_h, c, 12, color=INK)
                y += cap_h
            _, h = add_pic(s, p, MARGIN, y, w=w)
            y += h + gap
        x = MARGIN + w + 24 * PT
        if f.get("tiles"):                   # number tiles in one column beside the stack, its height (KB §69.191)
            n = len(f["tiles"])
            stat_tiles(s, f["tiles"], x, BODY_Y, RIGHT - x, 1, (y - gap - BODY_Y - (n - 1) * 12 * PT) // n)
        else:
            bullets(s, f["points"], size=15 if RIGHT - x > 300 * PT else 14, top=BODY_Y + 8 * PT,
                    height=BOTTOM - BODY_Y - 8 * PT, space=10, left=x, width=RIGHT - x)
    else:                                    # figures side by side, takeaways beneath
        gap = 16 * PT
        w = int((CONTENT_W - gap * (len(paths) - 1)) / len(paths))
        h = 0
        for i, p in enumerate(paths):
            h = max(h, add_pic(s, p, MARGIN + i * (w + gap), BODY_Y, w=w)[1])   # the tallest, not the last
        if f.get("tiles"):                   # a row of number tiles under the figures (KB §69.191)
            tile_row(s, f["tiles"], BODY_Y + h + 12 * PT + (MAT if any(light(p) for p in paths) else 0))
        else:
            below(s, f, BODY_Y + h + 12 * PT)
    for sh in s.shapes:                      # alt text: the slide's title, not the image's file name (KB §69.9)
        if sh.shape_type == 13:
            sh._element.nvPicPr.cNvPr.set("descr", f["title"])
    return s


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
        line(s, xs(um) - 20 * PT, ax + 7 * PT, 40 * PT, 12 * PT, "%g" % um, 10, align=PP_ALIGN.CENTER, color=MUTED)
    line(s, RIGHT - 240 * PT, ax + 21 * PT, 240 * PT, 12 * PT, F.SPECTRUM["axis"], 10, align=PP_ALIGN.RIGHT,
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
        line(s, lx, base - 14 * PT, 90 * PT, 12 * PT, F.SPECTRUM["cells"], 9.5, color=MUTED)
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
            sh = shape(s, MSO_SHAPE.RECTANGLE, x0 + j * (cell + g), y, cell, cell, mix(TINT, BLUE, k))
            say(sh, ("%+.3f" % v).replace("-", MINUS), 13, bold=abs(v) < 0.2,
                color=WHITE if k > 0.55 else (SKY if abs(v) < 0.2 else INK))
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
        line(s, MARGIN, y0 + k * 4 * c - 6 * PT, 30 * PT, 12 * PT, lat, 9.5, align=PP_ALIGN.RIGHT, color=MUTED)
    for k, lon in enumerate(("180°W", "90°W", "0°", "90°E", "180°E")):
        line(s, x0 + k * 6 * c - 20 * PT, y0 + 8 * c + 3 * PT, 40 * PT, 12 * PT, lon, 9.5, align=PP_ALIGN.CENTER,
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
    line(s, mx0, BODY_Y + 24 * PT, 3 * m, 12 * PT, S["cols"] + "  →", 10, bold=True, align=PP_ALIGN.CENTER,
         color=MUTED)
    line(s, rx - 10 * PT, my0 - 20 * PT, 98 * PT, 12 * PT, S["rows"] + "  ↓", 10, bold=True, align=PP_ALIGN.RIGHT,
         color=MUTED)
    for k, name in enumerate(S["classes"]):
        line(s, mx0 + k * m, BODY_Y + 40 * PT, m, 24 * PT, name, 9.5, align=PP_ALIGN.CENTER, color=PALE)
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


def verdict_chip(s, hid):
    """The hypothesis's id and verdict on the kicker's line, right-aligned: the verdict board's chip, its colour,
    glyph and word (never colour alone), so a test slide and the board read as one."""
    kind, word, _ = F.VERDICTS[hid]
    color, glyph = STATUS[kind]
    text = "%s   %s  %s" % (hid, glyph, word)
    w = text_width(text, 11) + 30 * PT
    say(shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, RIGHT - w, KICKER_Y - 6 * PT, w, 22 * PT, color, round_=0.5), text, 11)


UNIT = re.compile(r"(?<=\d) (?=(?:m|km|km²|µm|m/km|s|tiu)\b)")   # the space between a number and its unit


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
    xs, ws = MARGIN, 150 * PT
    xg, wg = xs + ws + 40 * PT, 150 * PT
    xp, wp = xg + wg + 40 * PT, 170 * PT
    xr = xp + wp + 120 * PT
    wr = RIGHT - xr
    rule(s, xs + ws, cy[1], xg, cy[1], MUTED, 1.5, arrow=True)
    for i, r in enumerate(p["rows"]):
        rule(s, xg + wg, cy[i], xp, cy[i], MUTED, 1.5, arrow=True)
        rule(s, xp + wp, cy[i], xr, cy[i], MUTED, 1.5, arrow=True)
        tf = line(s, xp + wp + 4 * PT, cy[i] - 26 * PT, xr - xp - wp - 8 * PT, 16 * PT, r["via"], 10.5, color=MUTED)
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    node(s, xs, top, ws, full, *p["sources"])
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
    tf = line(s, mx - 60 * PT, end + 2 * PT, 120 * PT, 14 * PT, text, 9.5, color=MUTED)
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    return end + 18 * PT


def evidence_slide(prs, f):
    """Back at Athabasca Valles: the type-area figure left; right, each line of evidence as a row with its verdict
    chip and the numbers behind it as bars, the deciding one bright; the answer in a band beneath (KB §69.186)."""
    s = new(prs, f["title"], f.get("group"))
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
            tf = line(s, mx - 50 * PT, by + (nb - 1) * pitch + bh + 5 * PT, 100 * PT, 14 * PT, text, 9.5, color=MUTED)
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    band = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, MARGIN, band_y, CONTENT_W, BOTTOM - band_y, mix(TINT, BLUE, 0.55),
                 round_=0.12)
    say(band, f["answer"], 15, color=WHITE, align=PP_ALIGN.LEFT)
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
    say(band, F.ANSWER, 16, color=WHITE, align=PP_ALIGN.LEFT)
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
        line(s, x + 12 * PT, y + th - 22 * PT, iw, 14 * PT, p["where"], 9.5, color=MUTED)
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


def title_slide(prs):
    """The title slide, as the interim's (build_interim_live.py lines 401-412)."""
    s = blank(prs, dark=True)
    hero_image(s, VISIBLE, CANYON, CREDIT_VIS, GRID)
    veil(s, [(0, 97), (45, 93), (100, 38)])
    kicker(s, "Final presentation  ·  " + F.COURSE_NAME, y=152 * PT, dark=True)
    line(s, MARGIN, 170 * PT, 700 * PT, 70 * PT, F.DECK_TITLE, 54, font=HEAD, color=WHITE)
    subtitle = F.TITLE[len(F.DECK_TITLE) + 2:] if F.TITLE.startswith(F.DECK_TITLE + ": ") else F.TITLE   # not twice
    line(s, MARGIN, 246 * PT, 500 * PT, 56 * PT, subtitle, 20, color=PALE)
    line(s, MARGIN, 322 * PT, 500 * PT, 22 * PT, F.AUTHOR, 16, bold=True, color=WHITE)
    line(s, MARGIN, 344 * PT, 500 * PT, 18 * PT, F.TALK_DATE + "  ·  data frozen " + F.FREEZE_DATE, 12, color=PALE)
    credit(s, CREDIT_VIS)
    speak(s, "title")
    no_footer.append(len(prs.slides._sldIdLst))


# ------------------------------------------------------------ the final deck's own slides
KB_REF = re.compile(r"\s*\((§[^)]*)\)")      # "(§40.1, §43.2)" at the end of a limit: to the notes, off the slide
SPOKEN = set()                               # the NOTES keys used; every one must be (KB §69.162)
SCRIPT = []                                  # (slide id, NOTES key) in talk order, for the rehearsal script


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


def divider(prs, number, head, blurb, night, kick=None):
    """A part's opening: the Ius mosaic, a veil, the part's number, name and one line (the interim's results slide).
    kick replaces "Part <number>" (the appendix's, KB §69.168)."""
    s = blank(prs, dark=True)
    bg, cr = (NIGHT, CREDIT_NIGHT) if night else (VISIBLE, CREDIT_VIS)
    hero_image(s, bg, CANYON, cr, GRID)
    veil(s, [(0, 94), (60, 86), (100, 60)])
    kicker(s, kick or "Part " + number, y=112 * PT, dark=True)
    line(s, MARGIN, 130 * PT, CONTENT_W, 56 * PT, head, 44, font=HEAD, color=WHITE)
    line(s, MARGIN, 192 * PT, 620 * PT, 40 * PT, blurb, 16, color=PALE)
    credit(s, cr)
    no_footer.append(len(prs.slides._sldIdLst))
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


def outline_slide(prs):
    """The talk in six parts, the last, the original work, on a card (KB §69.168). The parts are read from FIGURES'
    sections and ORIGINAL_PART, so the outline cannot drift from the deck."""
    parts = [f["section"] for f in F.FIGURES if "section" in f] + [F.ORIGINAL_PART]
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
ty, th = BODY_Y + 26 * PT, 64 * PT
sy = ty + th + 34 * PT
for i, (limit, text) in enumerate(F.NEXT_STEPS):
    x = MARGIN + i * (cw + gap)
    outline(s, x, ty, cw, th, HAIR, 1.25)
    middle(s, x + 14 * PT, ty, cw - 28 * PT, th, limit, 13.5, color=SKY, bold=True)
    rule(s, x + cw // 2, ty + th + 6 * PT, x + cw // 2, sy - 6 * PT, SKY, 1.5, arrow=True)
    card(s, x, sy, cw, 196 * PT)
    dot(s, x + 14 * PT, sy + 14 * PT, 26 * PT, i + 1, size=12)
    line(s, x + 14 * PT, sy + 50 * PT, cw - 28 * PT, 140 * PT, text, 15, color=INK)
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
hero_image(s, VISIBLE, CANYON, CREDIT_VIS, GRID)
veil(s, [(0, 97), (45, 93), (100, 38)])
line(s, MARGIN, 170 * PT, 700 * PT, 70 * PT, "Questions?", 54, font=HEAD, color=WHITE)
line(s, MARGIN, 246 * PT, 560 * PT, 56 * PT, F.TITLE, 18, color=PALE)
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
for c, col in enumerate((F.APPENDIX[:half], F.APPENDIX[half:])):
    tf = textbox(s, MARGIN + c * (cw + gap), BODY_Y, cw, BOTTOM - BODY_Y)
    for i, f in enumerate(col):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        no_bullet(p)
        p.space_before = Emu(0 if i == 0 else 6 * PT)
        style(p.add_run(), 16, bold=True, color=SKY).text = "%d   " % (first + c * half + i)
        style(p.add_run(), 16, color=INK).text = f["title"]
speak(s, "Backup slides: contents")
for f in F.APPENDIX:
    s = figure_slide(prs, dict(f, group="Appendix"))
    notes(s, "Backup slide, for questions. " + " ".join(p.rstrip(".") + "." for p in f["points"])
          + "\n\nSources: the project's knowledge base (PROJECT-KNOWLEDGE.md) " + f["source"] + ".")

footer(prs, F.DECK_TITLE + "  ·  Final presentation", set(no_footer))
# Abbreviations, on the slide where each is first shown: in the footer band, right of the deck's name (KB §69.174)
from mars_theme import FOOT_Y                 # the footer line
ABBR_X = MARGIN + 190 * PT
by_id = {sl.slide_id: sl for sl in prs.slides}
placed = set()
for sid, key in SCRIPT:
    if key in F.ABBREVIATIONS and key not in placed:
        line(by_id[sid], ABBR_X, FOOT_Y - 3 * PT, W - MARGIN - 50 * PT - ABBR_X, 22 * PT, F.ABBREVIATIONS[key], 8.5,
             color=MUTED)
        placed.add(key)
assert placed == set(F.ABBREVIATIONS), "abbreviations for no slide: %s" % (set(F.ABBREVIATIONS) - placed)
silent = [i for i, sl in enumerate(prs.slides, 1) if not sl.notes_slide.notes_text_frame.text.strip()]
assert not silent, "slides without a speaker note: %s" % silent
unused = sorted(set(F.NOTES) - SPOKEN)
assert not unused, "speaker notes in final.NOTES that no slide uses: %s" % unused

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
print("wrote", OUT, "-", len(prs.slides._sldIdLst), "slides")
