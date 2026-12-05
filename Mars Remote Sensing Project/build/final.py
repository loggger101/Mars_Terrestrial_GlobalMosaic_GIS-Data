# -*- coding: utf-8 -*-
"""The final presentation's content: the single source for build_final_deck.py (NEXT-STEPS.md §7).

Built on the interim's pattern (interim.py): every word and number on the slides and in the speaker notes is here,
each slide with its KB §, and a number changes here only after it changes in PROJECT-KNOWLEDGE.md
(verify_interim.py final.py checks them all). The slides follow the final report outline of NEXT-STEPS.md §7:
question and hook, data and the ±60° grid, the thermal pair, craters, channels, lava flows, classification and
accuracy, the answer, limits, what next. The paper (Deliverables\\Final\\paper) tells the same story at length; the two
must not disagree.

Condensed after the freeze (KB §69.161): 53 slides became 37 for a talk of about 20–25 minutes; the slides cut live
on as one line each on the slide nearest them, and in full in the paper. Finalised on 11-28 (KB §69.162): every title
in sentence case, the test labels the hypotheses table does not define (T7, T8, T17) and the internal shorthand
("numpy", "Pro SVM", "user's" alone, "the rule", "registered range") taken off the slides, a slide defining the
scores (SCORING), and speaker notes for every slide (NOTES, keyed by slide title; the build fails on a slide without
one or a note no slide uses). The bibliography is drawn from the paper's references.bib (BIBLIOGRAPHY, keys only).

No rubric or template exists for the final (KB §50, D2): the deck uses the interim's design (mars_theme.py, D24).
Slide text is written in a neutral, impersonal voice.
"""
from content import DECK_TITLE, COURSE, TITLE                # unchanged since the prospectus
from interim import BANDS, CORRELATION                         # the data slides are the interim's, unchanged
import ast as _ast
import json as _json
import os as _os


def _figure_constant(script, name):
    """A constant of a figure script, read from its source: the script itself needs arcpy, and its colours and
    labels stay the one authority for a legend the deck draws as slide text (KB §69.201)."""
    with open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), script), encoding="utf-8") as fh:
        for node in _ast.parse(fh.read()).body:
            if isinstance(node, _ast.Assign) and any(getattr(t, "id", None) == name for t in node.targets):
                return _ast.literal_eval(node.value)
    raise KeyError("%s not in %s" % (name, script))


def _figure_tree(script):
    with open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), script), encoding="utf-8") as fh:
        return _ast.parse(fh.read())


def _ev(node, env):
    """A node's value from literals and the module's constants: names, subscripts of them, tuples and lists; a
    %-formatted string gives its template. None where it cannot be told without running the script."""
    if isinstance(node, _ast.Constant):
        return node.value
    if isinstance(node, (_ast.Tuple, _ast.List)):
        return (tuple if isinstance(node, _ast.Tuple) else list)(_ev(e, env) for e in node.elts)
    if isinstance(node, _ast.Dict):
        return {_ev(k, env): _ev(v, env) for k, v in zip(node.keys, node.values)}
    if isinstance(node, _ast.Name):
        return env.get(node.id)
    if isinstance(node, _ast.Subscript):
        base, idx = _ev(node.value, env), _ev(node.slice, env)
        try:
            return base[idx]
        except (TypeError, KeyError, IndexError):
            return None
    if isinstance(node, _ast.BinOp) and isinstance(node.op, _ast.Mod) and isinstance(node.left, _ast.Constant):
        return node.left.value
    if isinstance(node, _ast.UnaryOp) and isinstance(node.op, _ast.USub):
        v = _ev(node.operand, env)
        return -v if isinstance(v, (int, float)) else None
    return None


def _figure_env(script):
    """A figure script's module-level constants, single or tuple targets, as far as _ev can read them."""
    env = {}
    for node in _figure_tree(script).body:
        if isinstance(node, _ast.Assign):
            for t in node.targets:
                if isinstance(t, _ast.Name):
                    env[t.id] = _ev(node.value, env)
                elif isinstance(t, _ast.Tuple) and isinstance(node.value, _ast.Tuple):
                    for n, v in zip(t.elts, node.value.elts):
                        if isinstance(n, _ast.Name):
                            env[n.id] = _ev(v, env)
    return env


def _figure_calls(script, func):
    """Every call of func in a figure script, as (args, keywords), each read by _ev (KB §69.209): the colours and
    names a layout passes to ArcGIS inline, so a slide-text legend keeps the script as its one authority."""
    env, out = _figure_env(script), []
    for node in _ast.walk(_figure_tree(script)):
        if isinstance(node, _ast.Call) and getattr(node.func, "id", getattr(node.func, "attr", None)) == func:
            out.append(([_ev(a, env) for a in node.args], {k.arg: _ev(k.value, env) for k in node.keywords}))
    return out


def _figure_local(script, function, name):
    """A list or value assigned inside one function of a figure script (its legend rows), read by _ev; name may be
    an attribute target as written (`sym.renderer.symbol.color`, KB §69.211): the first such assignment."""
    env = _figure_env(script)
    for node in _figure_tree(script).body:
        if isinstance(node, _ast.FunctionDef) and node.name == function:
            for sub in _ast.walk(node):
                if isinstance(sub, _ast.Assign) and any(_ast.unparse(t) == name for t in sub.targets):
                    return _ev(sub.value, env)
    raise KeyError("%s.%s not in %s" % (function, name, script))


def _figure_layers(script, function):
    """The layers one function of a figure script adds, by the variable each is bound to (`ta = add(m, fc,
    "Type areas")`): {variable: (args, keywords)}, read by _ev (KB §69.211)."""
    env, out = _figure_env(script), {}
    for node in _figure_tree(script).body:
        if isinstance(node, _ast.FunctionDef) and node.name == function:
            for sub in _ast.walk(node):
                if (isinstance(sub, _ast.Assign) and isinstance(sub.targets[0], _ast.Name)
                        and isinstance(sub.value, _ast.Call) and getattr(sub.value.func, "id", None) == "add"):
                    out[sub.targets[0].id] = ([_ev(a, env) for a in sub.value.args],
                                              {k.arg: _ev(k.value, env) for k in sub.value.keywords})
    return out


def _figure_layer_calls(script, function, func):
    """The calls of func inside one function whose first argument is a layer variable (`outline(ta, (255, 255, 0),
    2.2)`): {variable: (the other args, keywords)}, read by _ev (KB §69.211)."""
    env, out = _figure_env(script), {}
    for node in _figure_tree(script).body:
        if isinstance(node, _ast.FunctionDef) and node.name == function:
            for sub in _ast.walk(node):
                if (isinstance(sub, _ast.Call) and getattr(sub.func, "id", None) == func and sub.args
                        and isinstance(sub.args[0], _ast.Name)):
                    out[sub.args[0].id] = ([_ev(a, env) for a in sub.args[1:]],
                                           {k.arg: _ev(k.value, env) for k in sub.keywords})
    return out


def _figure_scalebar(script):
    """A layout's scale bar as the script sets it (`d.divisions, d.subdivisions, d.division = 2, 0, 100.0`): its
    divisions and the km in each, so a bar drawn as slide shapes keeps the script's labels (KB §69.210)."""
    for node in _ast.walk(_figure_tree(script)):
        if isinstance(node, _ast.Assign) and isinstance(node.targets[0], _ast.Tuple):
            names = [getattr(t, "attr", None) for t in node.targets[0].elts]
            if "divisions" in names and "division" in names:
                vals = _ev(node.value, {})
                return int(vals[names.index("divisions")]), vals[names.index("division")]
    raise KeyError("no scale bar divisions in %s" % script)


# Map legends as slide text (KB §69.209): a key is dict(title, cols, chip, down, items: (label,
# [(rgb, kind[, width pt])]), note); kind fill, outline, line or dot, drawn on a chip of the map's grey ground.
_COLOURS = _figure_constant("labelsets.py", "COLOURS")                      # the class colours, in class order
_CLASSES = list(_COLOURS)
assert all(_figure_constant("make_global60_maps.py", "CLASS_COLOURS")[n] == _COLOURS[n] for n in _CLASSES[:4])


def _seen(rgb, transparency):
    """A layer colour as its ArcGIS legend draws it: at the layer's transparency, over white."""
    return tuple(int(round(c + (255 - c) * transparency / 100.0)) for c in rgb)


def _landform_key(script, layer, n, title, held_out, cols=None, exact=False):
    """A landform map's key: each class's fill at the transparency the script gives the layer whose name starts
    with `layer` (is `layer`, with exact), and with held_out the held-out label's outline in the class colour
    beside it."""
    t = [kw["transparency"] for a, kw in _figure_calls(script, "add")
         if len(a) > 2 and isinstance(a[2], str) and (a[2] == layer if exact else a[2].startswith(layer))]
    assert len(t) == 1, (script, layer, t)
    return dict(title=title, cols=cols or (2 if held_out else 1),
                items=[(c, [(_seen(_COLOURS[c], t[0]), "fill")] + ([(_COLOURS[c], "outline")] if held_out else []))
                       for c in _CLASSES[:n]])


def _review_key():
    """Layout 14's legend as slide text (KB §69.209): make_validation_sheet.py's layers paired by review state, the
    channel's line beside the rim's or depression's box, named as the export names them (make_final_figs.py drops
    the review-field note); a layer with no partner (the traced lava margins) alone; the Robbins craters' dots."""
    states, alone = {}, []
    for a, _ in _figure_calls("make_validation_sheet.py", "lyr"):
        name, rgb, w, is_line = a[1].replace(" (MappedBy says who)", ""), a[3], a[4], a[5]
        kind, state = name.split(": ", 1)
        states.setdefault(state, []).append((name, (rgb, "line" if is_line else "outline", w)))
    items = []
    for state, sws in states.items():
        if len(sws) == 2:
            items.append((state, [sw for _, sw in sorted(sws, key=lambda q: q[1][1] != "line")]))
        else:
            alone += [(name, [sw]) for name, sw in sws]
    rob = [a[2] for a, _ in _figure_calls("make_validation_sheet.py", "add")
           if len(a) > 2 and isinstance(a[2], str) and a[2].startswith("Robbins")]
    # the review's four outcomes on the key's first row, then what was drawn by hand and the references (KB §69.214;
    # in the script's order the lava margins sat under "accepted")
    outcomes = ("accepted", "rejected", "unsure", "not reviewed")
    items.sort(key=lambda it: outcomes.index(it[0]) if it[0] in outcomes else len(outcomes))
    assert [it[0] for it in items[:4]] == list(outcomes), [it[0] for it in items]
    return dict(title="Each review state: the channel as a line, the crater rim or depression as a box", cols=4,
                items=items + alone + [(rob[0], [(_figure_env("make_validation_sheet.py")["COL"]["robbins"], "dot")])])


def _box_key():
    """Layout 16's legend as slide text (KB §69.211): make_dl_map.py's by_class_field calls, the RetinaNet boxes
    outlined and the held-out labels filled at their opacity, in the class colours; a class has a box chip only
    if the detector named it, as logs/dl_sheet.json (the layout's own numbers) counts its boxes."""
    (box, _), (lab, lab_kw) = _figure_calls("make_dl_map.py", "by_class_field")
    assert box[1] == "Class" and lab[1] == "Classname", (box, lab)
    with open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "logs", "dl_sheet.json"),
              encoding="utf-8") as fh:
        boxed = _json.load(fh)["boxes_by_class"]
    return dict(title="The boxes outlined, the held-out labels filled faintly", cols=1,
                items=[(c, [(_COLOURS[c], "outline", box[2]) if c in boxed else None,
                            (_seen(_COLOURS[c], 100 - lab_kw["fill"]), "fill")]) for c in _CLASSES[:4]])


def _locator_key():
    """Layout 10's legend as slide text (KB §69.211): make_reference_maps.py's type-area outline and volcanic
    units' fill at their layer's transparency, named as the script adds them (the export's legend shows these
    two; the extent's outline is the map's edge)."""
    s, fn = "make_reference_maps.py", "build_locator"
    lay, out = _figure_layers(s, fn), _figure_layer_calls(s, fn, "outline")
    fill = _figure_local(s, fn, "sym.renderer.symbol.color")["RGB"][:3]
    return dict(cols=1, items=[(lay["ta"][0][2], [(out["ta"][0][0], "outline", out["ta"][0][1])]),
                               (lay["v"][0][2], [(_seen(fill, lay["v"][1]["transparency"]), "fill")])])


_LARGEST_BASIN_KM = 2697                     # Hellas, the largest basin candidate: the fifth size class's top (§28.11)


def _basin_key():
    """Layout 07's legend as slide text (KB §69.211): make_candidate_maps.py's graduated basin sizes (its
    breakCount, minimum and maximum symbol sizes, spaced evenly as ArcGIS grades them; BASIN_BREAKS labelled as the
    script labels them) and the IAU craters' ring."""
    s, fn = "make_candidate_maps.py", "main"
    lay = _figure_layers(s, fn)
    n = _figure_local(s, fn, "sym.renderer.breakCount")
    lo, hi = _figure_local(s, fn, "sym.renderer.minimumSymbolSize"), _figure_local(s, fn, "sym.renderer.maximumSymbolSize")
    bounds = [_figure_local(s, fn, "lo")] + _figure_constant(s, "BASIN_BREAKS") + [_LARGEST_BASIN_KM]
    assert len(bounds) == n + 1, bounds
    rgb = tuple(_figure_local(s, fn, "br.symbol.color")["RGB"][:3])
    ring = (tuple(_figure_local(s, fn, "sym.renderer.symbol.outlineColor")["RGB"][:3]), "ring",
            _figure_local(s, fn, "sym.renderer.symbol.outlineWidth"), _figure_local(s, fn, "sym.renderer.symbol.size"))
    return dict(title=lay["bas"][0][2], cols=1,
                items=[("{:,.0f}–{:,.0f} km".format(a, b), [(rgb, "dot", lo + i * (hi - lo) / (n - 1.0))])
                       for i, (a, b) in enumerate(zip(bounds, bounds[1:]))] + [(lay["iau"][0][2], [ring])])


_LAV = [a for a, _ in _figure_calls("make_athabasca_layout.py", "outline")]
assert len(_LAV) == 1, _LAV
# Layout 15 on slides 4 and 33 (KB §69.211): its four frames cut free of their 9 pt titles, the titles as captions
# (shortened to fit one line over a frame), its drawn lAv swatch as a key and its scale bar as shapes, from
# make_athabasca_layout.py; boxes and the bar's length in the export's pixels
_ATHABASCA = dict(frames=[((12, 55, 616, 559), "A  Viking MDIM 2.1 colour"),
                          ((676, 55, 1280, 559), "B  THEMIS night IR"),
                          ((12, 661, 616, 1165), "C  THEMIS day IR"),
                          ((676, 661, 1280, 1165), "D  HRSC/MOLA DEM")],
                  scale=dict(px=(1312, 1484), km=_figure_scalebar("make_athabasca_layout.py")),
                  key=dict(cols=1, items=[(_figure_constant("make_athabasca_layout.py", "LAV"),
                                           [(_LAV[0][1], "outline", _LAV[0][2])])]),
                  grid_side=120)


def _labels_key():
    """Layout 20's legend as slide text (KB §69.211): make_v3_label_layout.py's legend(), its title and label
    template from its text calls, the class fills from labelsets.COLOURS as the layout draws them (opaque), and the
    held-out polygons' black outline from its rect call."""
    s = "make_v3_label_layout.py"
    texts = {a[4]: a[2] for a, _ in _figure_calls(s, "text") if len(a) > 4}
    held = {a[4]: kw for a, kw in _figure_calls(s, "rect") if len(a) > 4}["key_held"]
    return dict(title=texts["key_title"], cols=1,
                items=[(texts["key_lab%d"] % (i + 1, c), [(_COLOURS[c], "fill")]) for i, c in enumerate(_CLASSES[:7])]
                + [(texts["key_held_lab"], [(held["stroke"], "outline", held["stroke_w"])])])


def _figure_styled(script, function):
    """The layers one function of a figure script draws, in its order: (group variable, layer name, visible, style
    function, its other args) for each line_style() or outline() call, paired with the name its variable last took
    from add() (KB §69.212: digitising() binds one variable to three layers in turn)."""
    env, names, out = _figure_env(script), {}, []
    fn = next(n for n in _figure_tree(script).body if isinstance(n, _ast.FunctionDef) and n.name == function)
    for st in fn.body:
        c = st.value if isinstance(st, (_ast.Assign, _ast.Expr)) else None
        if not isinstance(c, _ast.Call):
            continue
        name = getattr(c.func, "id", None)
        if isinstance(st, _ast.Assign) and name == "add":
            a = c.args
            names[st.targets[0].id] = (getattr(a[4], "id", None) if len(a) > 4 else None, _ev(a[2], env),
                                       _ev(a[3], env) if len(a) > 3 else True)
        elif isinstance(st, _ast.Assign) and name == "group":
            names[st.targets[0].id] = _ev(c.args[1], env)
        elif isinstance(st, _ast.Expr) and name in ("line_style", "outline"):
            grp, layer, visible = names[c.args[0].id]
            out.append((names.get(grp), layer, visible, name, [_ev(a, env) for a in c.args[1:]]))
    return out


def _digitising_keys(counts):
    """Layout 09's legend, which slide 58's crop leaves out, as two slide-text keys (KB §69.212): the visible layers
    of make_candidate_maps.py's digitising() in its order, their colours and widths as its line_style() and
    outline() calls set them, one key per group named as the script names it (its KB citation dropped, as every
    slide's). A layer name's %s is the Athabasca prompt's short name (PROMPT); its %d the count arcpy takes at
    export, `counts` here from the KB's table (§42.1)."""
    import re
    short = _figure_env("make_candidate_maps.py")["PROMPT"]["ath"][1]
    keys = {}
    for grp, layer, visible, how, a in _figure_styled("make_candidate_maps.py", "digitising"):
        if not visible:
            continue
        if "%d" in layer:
            layer = layer.replace("%s", short).replace("%d", "{:,}".format(counts[layer.split(" ")[0]]))
        keys.setdefault(grp, []).append((layer, [(tuple(a[0]), "line" if how == "line_style" else "outline", a[1])]))
    return [dict(title=re.sub(r" \(KB [^)]*\)", "", g), cols=1, items=items) for g, items in keys.items()]


_SHARE = _figure_constant("make_thermal_change_layout.py", "SHARE")          # (bound, label, rgb)
_KINDS = _figure_constant("make_thermal_change_layout.py", "KINDS")          # (code, label, rgb or None)
_GROUP_KEY = _figure_constant("make_thermal_change_layout.py", "GROUP_KEY")  # code -> short label

AUTHOR = "Logan M Edwards"                                     # the public name, as the sheets' footers (KB §63)
COURSE_NAME = "OCN 4704 Remote Sensing, Fall 2026"             # as the Deliverables README gives it
STATUS_DATE = "12 November 2026"                              # the content's cut, before the 22 Nov freeze
TALK_DATE = "8 December 2026"                                  # the final's date (NEXT-STEPS.md)
FREEZE_DATE = "22 November 2026"

QUESTION = (   # the question alone: Athabasca's history is slide 4's timeline since KB §69.197
    "Can a co-registered visible and thermal-infrared mosaic tell lava, water and impact landforms apart, "
    "and how far does the thermal infrared carry the answer?")                               # §14.4

GOALS = [   # (head, one line): one card each, the head large (KB §14.4; shortened 12-01, KB §69.185)
    ("One grid", "Viking colour, THEMIS day and night IR and HRSC/MOLA topography over ±60°"),
    ("Three landforms", "Lava flows, fluvial channels and impact craters, mapped from that grid"),
    ("One test", "Does thermal infrared separate surfaces that visible light cannot?"),
    ("Honest scores", "Every product against something it never saw: held-out labels, Robbins craters, the geologic "
                      "map, TES inertia"),
]

HYPOTHESES = [   # (id, claim, verdict, KB)
    ("H1", "Day IR shows lava-flow margins that Viking misses",
     "Not supported on the map's contacts or on margins traced on CTX: day IR 19.7%, Viking red 14.8%, chance 10%; "
     "the difference's interval includes 0",
     "§47.2, §69.52"),
    ("H2", "Fluvial and volcanic channels separate on gradient and thermal response",
     "Not supported at stages 1, 1b and 2: on the geologic map's own rilles, steeper by median (8.70 against "
     "5.45 m/km) but unresolved in all nine settings tried; thermal d −0.49, short of 0.5",
     "§51.1, §69.50, §69.133, §69.137"),
    ("H3", "The composite gives more stable classes than any single input",
     "Not supported: the composites are the least reproducible inputs (ARI 0.40 against 0.61–0.89)", "§47.3"),
    ("H4", "Image-brightness gradients recover the rims of large IAU craters",
     "Supported, largely through topography: image gradients find 104 of 109 rims (chance 4.7%), night IR 38; "
     "fill depth 68%", "§28.11, §69.132"),
    ("T1", "Thermal IR improves the landform classification",
     "Yes, a little, in overall accuracy: +1.3 to +1.97 points in two implementations, every interval above 0; "
     "none by balanced accuracy; the seven-class U-Net loses 6.4–7.6 points without it, not resolved by block",
     "§40.1, §56, §69.18, §69.86"),
    ("T3", "The THEMIS pair tracks calibrated thermal inertia",
     "Weakly and only locally (|r| ≈ 0.1 within 15° blocks); Viking colour carries the regional signal (r −0.36)",
     "§43.1"),
]

QUESTIONS = [   # the prospectus's six questions, answered (the paper's table 2, KB §69.205; Q6 was on the verdict board
    # until then): (id, the question, the answer in a word or two, the fact that settles it, KB)
    ("Q1", "Does projecting the DEM change its slope?", "Yes",
     "On its degree grid Slope gave percent rise (WARNING 000869); every slope here is in degrees, projected first",
     "§7, §20"),
    ("Q2", "Does Composite Bands complete once the frames agree?", "Yes, bounded",
     "Four runs failed on the global extent; on one harmonised grid the type area takes 8.8 s", "§18, §29.1"),
    ("Q3", "How far does the 8-bit depth limit separating units?", "Overtaken",
     "The mosaics' stretch region by region limits more than their depth", "§28.10"),
    ("Q4", "Is the night mosaic needed beside the day one?", "Yes",
     "Night IR is the band least like any other: |r| ≤ 0.12 at Ius Chasma", "§18.3"),
    ("Q5", "How many tributary orders does 100 m resolve?", "None the DEM supports",
     "The highest order follows the area threshold, from 5 at 1 km² to 2 at 500 km²", "§47.4"),
    ("Q6", "Do image gradients show unit contacts beyond one source?", "Faintly",
     "AUC 0.545 for the composite against 0.531–0.538 for single bands; chance 0.5", "§69.132"),
]

VERDICTS = {   # id -> (kind, the verdict in a word or two, the evidence): the verdict board (KB §69.185). The evidence is
    # drawn since KB §69.198 (a sentence until then): (bars, chance mark or None, a short note); a bar is (label, value,
    # scale top, value as shown[, low end of a range]), the first bar the one that decides
    "H1": ("no", "Not supported", ([("day IR", 19.7, 30, "19.7%"), ("Viking red", 14.8, 30, "14.8%")], 10,
                                   "chance 10%; gap not resolved")),
    "H2": ("no", "Not supported", ([("volcanic rilles", 8.70, 12, "8.70 m/km"),
                                    ("fluvial channels", 5.45, 12, "5.45 m/km")], None, "unresolved in all nine settings")),
    "H3": ("no", "Not supported", ([("4-band composite", 0.40, 1, "ARI 0.40"),
                                    ("single inputs", 0.89, 1, "0.61–0.89", 0.61)], None, "the least reproducible input")),
    "H4": ("yes", "Supported", ([("rims found", 95.4, 100, "104 of 109")], 4.7, "chance 4.7%; largely topography")),
    "T1": ("part", "A little", ([("overall", 1.97, 3, "+1.3 to +1.97", 1.3), ("balanced", 0, 3, "none")], None,
                                "points; every interval above 0")),
    "T3": ("part", "Weakly", ([("night IR", 0.1, 1, "|r| ≈ 0.1"), ("Viking colour", 0.36, 1, "r −0.36")], None,
                              "only inside 15° blocks")),
}

LAYERS = [   # the five layers drawn (KB §3, §18.3, §20, §24.1; a picture since KB §69.185):
    # (name, where on the spectrum, cell in m, what it sees, colour key)
    ("Viking MDIM 2.1", "R, G, B: 0.4–0.7 µm", 232,
     "Colour and shading: bright dust, dark basalt; an uncalibrated blend", "vis"),
    ("THEMIS day IR", "thermal IR, 12.57 µm", 100,
     "Daytime temperature: bright ground stays cooler by day (r −0.49 at Ius)", "day"),
    ("THEMIS night IR", "thermal IR, 12.57 µm", 100,
     "Night temperature: rock holds heat; the band least like the others", "night"),
    ("HRSC/MOLA DEM", "laser altimetry + stereo", 200,
     "Slope, local relief, hillshade, flow routing, closed depressions", "dem"),
    ("Diurnal-contrast index", "day − night, relative", 100,
     "Separates materials inside one area; not thermal inertia", "index"),
]
SPECTRUM = {"vis": "Viking: reflected sunlight, 0.4–0.7 µm",
            "ir": "THEMIS day and night: emitted heat, 12.57 µm",
            "axis": "wavelength (µm, log scale)",
            "cells": "cell, to scale"}

DIMENSIONS = {   # the three dimensions the correlations show, Ius Chasma (KB §18.3)
    "matrix_head": "A   Correlation, Ius Chasma (r)",
    "graph_head": "B   Three dimensions",
    "nodes": [("Visible colour", "Viking R, G, B: r 0.93–0.99, one dimension"),
              ("Day IR", "a second"),
              ("Night IR", "a third: |r| ≤ 0.12 with every band")],
    "edges": [("r ≈ −0.49", 0.49), ("|r| ≤ 0.12", 0.12), ("r +0.105", 0.105)],   # colour–day, colour–night, day–night
}

SCORING = {   # the classification part's vocabulary, drawn (KB §69.162; as a diagram since KB §69.185)
    "blocks_head": "A   14 whole 15° blocks held out",
    "blocks_note": "A map is scored only in blocks it never trained in, so a neighbouring training polygon cannot give "
                   "the answer away. A block is 889 km north to south, about the size of Texas near the equator.",
    "train": "trained on",
    "test": "held out: never trained on",
    "matrix_head": "B   Reading the scores",
    "rows": "held-out label",
    "cols": "map class",
    "classes": ["Crater", "hills", "Normal Ground"],
    "producer": "Producer's: share of a class's held-out area the map finds",
    "user": "User's: share of the map's class that is correct",
    "terms": [("Overall", "share of held-out area right"),
              ("Balanced", "mean of per-class recalls"),
              ("κ", "0 is chance, 1 is perfect"),
              ("Resolved", "95% interval excludes 0")],
    "rules": "Every run's prediction and keep-or-reject rule was written before it was scored.",
}

# ------------------------------------------------------------------ figures, in talk order
# images: ("layout", <layout name in the .aprx>, exported to final_img\ by make_final_figs.py)
#      or ("file", <path under build\>)
# section: a divider slide before this entry; group: a part with no divider; special: a text or table slide of
# build_final_deck.py instead of a figure; side_h (pt): a wide figure drawn left at this height, its takeaways right;
# map_h (pt): a lower cap on a wide figure; whole: a light-ground export placed as it is
FIGURES = [
    dict(group="The question", special="question"),
    dict(title="Athabasca Valles: lava or water?",
         images=[("layout", "15_athabasca_type_area")], side_h=330, **_ATHABASCA,
         # the two readings and this project's question as a timeline, the type area as a tile; the crater density
         # and the Viking correlation were bullets here until KB §69.194, and are slide 33's evidence
         timeline=[("2002", "Burr et al.", "a water-carved outflow channel"),
                   ("2007", "Jaeger et al.", "a channel draped by flood lava"),
                   ("2026", "this project", "can visible and thermal infrared tell them apart?")],
         tiles=[("150–162°E · 4–14°N", "the type area; outlined, the geologic map's unit lAv, Late Amazonian "
                 "volcanic")], tile_cols=1,
         points=[],
         source="§14.4, §42, §63"),
    dict(section=("Building the mosaic", "Four datasets, three coordinate frames, one grid"),
         title="What was built: from four sources to the results",
         # drawn as a data flow of 8 boxes in the deck's colours (pipeline.png, white, 15 boxes, until KB §69.196):
         # each box (name, lines); the results' numbers left it, as later slides show them
         special="pipeline",
         pipeline=dict(
             # each mosaic with its layer key: a chip in the colour slide 7's card wears (KB §69.216)
             sources=("4 mosaics", [("Viking MDIM 2.1 colour", "vis"), ("THEMIS day IR", "day"),
                                    ("THEMIS night IR", "night"), ("HRSC/MOLA DEM", "dem"),
                                    "in 3 coordinate frames"]),
             grid=("One grid", ["grid60.py, taken from the THEMIS night mosaic", "100 m and 200 m cells"]),
             rows=[dict(product=("7-band stack", ["Viking RGB, day and night IR, slope and relief"]),
                        via="SVM, U-Net + labels", part="PART 04",
                        result=("Landform maps", ["four and seven classes, scored on held-out blocks"])),
                   dict(product=("Thermal pair", ["day and night IR, and their contrast index"]),
                        via="against references", part="PARTS 02 AND 05",
                        result=("The thermal verdicts", ["T1, T3, H1 and H2, on the verdict board"])),
                   dict(product=("Machine candidates", ["channels, crater rims and closed basins"]),
                        via="reviewed on CTX", part="PARTS 03 AND 06",
                        result=("Review layers", ["accepted on review at Ius Chasma and Athabasca"]))]),
         points=[],
         source="§28, §31.2, §38, §69.150, §69.152, §69.155"),
    dict(special="bands"),
    dict(special="correlation"),
    dict(title="Where: the ±60° extent and the two type areas",
         images=[("layout", "10_global60_locator")],
         # number tiles, bullets until KB §69.194; the legend names the orange, as slide text from
         # make_reference_maps.py (the legend picture until KB §69.211)
         key=_locator_key(), key_w=250,
         tiles=[("86.6%", "of the surface: ±60° latitude, the THEMIS night mosaic's coverage"),
                ("2 type areas", "boxed: Ius Chasma, canyon and tributaries; Athabasca Valles, flood lava")],
         points=[],
         source="§14.3, §16, §44"),
    dict(title="The mosaic at ±60°",
         images=[("layout", "08_global60_mosaic")],
         # the four frames cut free of their 9 pt titles, the titles as 12 pt captions read from make_mosaic_layout.py
         # (KB §69.213)
         frames=list(zip([(12, 55, 976, 379), (1036, 55, 2000, 379), (12, 482, 976, 806), (1036, 482, 2000, 806)],
                         [{a[4]: a[2] for a, _ in _figure_calls("make_mosaic_layout.py", "text") if len(a) > 4}[h]
                          for h in ("hA", "hB", "hC", "hD")])), grid_cols=2,
         # number tiles, bullets until KB §69.194; the DEM's 10 µm is slide 39's
         tiles=[("180°", "how far off a window lands, read at face value: THEMIS centred on 180°, Viking on 0°"),
                ("0", "resamplings of day and night IR: the one grid is taken from the night mosaic"),
                ("4 · 8.8 s", "failures of ArcGIS Composite Bands on the global extent; its time on bounded extents")],
         points=[],
         source="§4, §8, §18, §28.1, §28.2"),
    dict(section=("The thermal pair", "What it can and cannot do"),
         title="Across ±60° the THEMIS mosaics carry local contrast",
         # drawn as shapes from KB §28.10, make_fig_global60.py's picture until KB §69.204
         chart=[dict(data="thermal", part=0, box=(0, 0, 404, 262), label_w=156, label_col=100, label_size=11.5,
                     key_rows=2, panels=["A  The index across seven provinces"],
                     rows=["Arabia Terra (dusty)", "Amazonis (dusty)", "Tharsis dust (dusty)", "Syrtis Major (rocky)",
                           "Acidalia (rocky)", "Hellas floor (rocky)", "Valles Marineris (rocky)"],
                     series=[("dusty province", "orange", "dot"), ("rocky province", "blue", "square")],
                     axis=(-0.3, 0.3, 0.1, "contrast index: THEMIS day − night"), signed=True, label_step=0.2,
                     zero=True, col_head="mean ± sd"),
                dict(data="thermal", part=1, box=(430, 0, 418, 262), label_w=112, label_col=74, key_rows=2,
                     key_left=True, panels=["B  The sources, four provinces"],
                     rows=["THEMIS day IR", "THEMIS night IR", "Viking red"],
                     series=[("Arabia Terra (dusty)", "orange", "dot"), ("Amazonis (dusty)", "orange", "ring"),
                             ("Syrtis Major (rocky)", "blue", "square"), ("Acidalia (rocky)", "blue", "box")],
                     band_key="whole mosaic, mean ± sd (none recorded for night IR)", value_labels=False,
                     axis=(25, 225, 25, "mean DN ± sd, 8-bit"), label_step=50, col_head="dusty − rocky")],
         # number tiles under the chart, bullets until KB §69.190
         tiles=[("47.67 DN", "Viking red between dusty and rocky provinces; THEMIS day and night −0.19 and +0.02"),
                ("7 of 7", "provinces repeat the mosaic-wide mean and spread: the mosaics were stretched region by "
                 "region"),
                ("0.13–0.23", "the index's scatter inside one province, against −0.0009 dusty − rocky: local contrast, "
                 "not inertia")],
         points=[],
         source="§24.1, §28.10"),
    dict(title="Checked against calibrated thermal inertia (TES)", hyp="T3",
         # drawn as shapes from the logs, the picture until KB §69.206
         chart=dict(data="tes", h=262, label_w=190, label_col=60, col_head="r",
                    rows=["Viking red", "THEMIS night IR", "diurnal-contrast index", "THEMIS day IR", "slope"],
                    series=[("across all of ±60°", "blue", "dot"),
                            ("median within 15° blocks; bar: the middle half", "orange", "dot")],
                    axis=(-0.4, 0.2, 0.1, "correlation with log thermal inertia: TES nightside, measured cells, ~3 km"),
                    signed=True, label_step=0.2, zero=True),
         # three number tiles under the chart, bullets until KB §69.189; hyp: the verdict chip on the kicker line
         tiles=[("−0.31 · −0.36", "Viking colour against TES inertia, dayside and nightside: the material signal "
                 "at 3 km"),
                ("|r| ≈ 0.1", "night IR and the index, and only inside 15° blocks; day IR none"),
                ("r ≈ 0.12", "night IR's peak, in 2–5° blocks: smaller blocks do not uncover more; 0.15–0.2 was "
                 "predicted")],
         points=[],
         source="§41, §42.4, §43.1, §69.29, §69.30"),
    dict(title="On calibrated material labels the thermal pair adds about a point",
         # drawn as shapes from the logs, the picture until KB §69.206
         chart=dict(data="material", w=470, label_w=190, label_size=11.5, value_labels=False, key_left=True,
                    key_rows=2,
                    rows=["inertia classes 150/350 tiu", "inertia classes 100/300 tiu", "inertia classes 200/400 tiu",
                          "units 150 tiu, albedo 0.20", "units 150 tiu, albedo 0.18", "units 150 tiu, albedo 0.22",
                          "units 200 tiu, albedo 0.20", "dust cover classes", "inertia 150/350 + map coordinates",
                          "units 150, 0.20 + map coordinates"],
                    series=[("maximum likelihood", "muted", "dot"), ("boosted trees", "muted", "square")],
                    colour_key=[("helps by the rule", "orange"), ("does not", "blue"),
                                ("with map coordinates", "pale")],
                    axis=(-1, 5, 1, "thermal gain across held-out blocks, accuracy points, 95% interval"),
                    zero=True),
         tile_cols=2,
         # number tiles beside the chart, bullets until 12-01 (KB §69.187); the night-IR ranking that was the third
         # bullet is the finding slide's, "A finding: night IR ranks calibrated inertia within 10 km"
         tiles=[("0.26–1.85", "points thermal adds on calibrated material labels"),
                ("2 of 15", "runs in which that gain passes its decision rule"),
                ("0 of 8", "runs it helps once map coordinates are given: it stood in for location"),
                ("8.5–26.1", "points lost by dropping Viking instead")],
         points=[],
         source="§69.133–§69.136, §69.138, §69.139, §69.142, §69.144"),
    dict(section=("Landforms", "Craters, channels, lava flows"),
         title="Basins ≥ 20 km: the large craters",
         images=[("layout", "07_global60_basins")], map_h=230,
         key=_basin_key(), key_w=220,         # the legend as slide text from make_candidate_maps.py (KB §69.211)
         # number tiles, bullets until KB §69.192
         tiles=[("5,144", "closed basins ≥ 20 km from fill depth, computed in 48 s at 1.6 km"),
                ("68% of 117", "IAU craters ≥ 100 km recovered (diameter error +2.2%); a breached one, Oudemans, "
                 "cannot close")],
         points=[],
         source="§26.3, §28.11"),
    dict(title="Closed depressions ≥ 1 km against the Robbins database",
         # drawn as shapes from the logs, make_fig_final.py's and make_fig_crater_sfd.py's pictures until
         # KB §69.204; closed depressions blue in every panel
         chart=[dict(kind="lines", data="depressions", box=(0, 0, 520, 186),
                     panels=["A  Precision: candidates catalogued", "B  Recall: catalogue found"],
                     series=[("closed depressions", "blue", "dot"),
                             ("chance: the same set shifted 3 diameters east", "muted", "dot", "dash")],
                     point_labels=[0], ylim=(0, 112), yticks=[0, 25, 50, 75, 100], ylabel="%",
                     xlabel="minimum diameter (km)"),
                dict(kind="lines", data="sfd", box=(0, 196, 520, 198), marker=5.5, xlog=True, ylog=True, sharey=True,
                     panels=["C  Mars ±60°", "D  Ius Chasma", "E  Athabasca Valles"],
                     series=[("Robbins catalogue", "orange", "square"), ("closed depressions", "blue", "dot"),
                             ("accepted in review", "green", "ring")], draw_order=[1, 2, 0],
                     xlim=(0.85, 300), xticks=[1, 10, 100], ylim=(1e-7, 1e-2),
                     yticks=[1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2], tick_w=36, ylabel="craters ≥ D per km²", ylabel_key=True,
                     xlabel="crater diameter D (km)",
                     note="A match: a centre within half the catalogued diameter, and a diameter within a factor "
                          "of 2")],
         tile_cols=1,
         # number tiles, bullets until KB §69.191
         tiles=[("465,354", "closed depressions ≥ 1 km, from an 11-hour pass at 200 m"),
                ("63.2% · 87.4%", "precision at ≥ 5 and ≥ 20 km (15.3% at ≥ 1 km; chance under 14%)"),
                ("52.4%", "recall at ≥ 5 km: 83.1% on the freshest rims, 38.4% on the most degraded"),
                ("0.52–0.60", "of the catalogue's size-frequency curve, 8 to 128 km; below ~5 km the detections follow "
                 "the DEM (r −0.11)")],
         points=[],
         source="§53.4, §53.6, §54.4, §69.35, §69.45"),
    dict(title="Channels: the Fill trap at Ius Chasma, and the drainage across ±60°",
         images=[("file", r"interim_img\ius_channel_candidates.png"),
                 ("file", r"interim_img\ius_channel_candidates.png"), ("layout", "12_global60_channels")],
         map_only=[False, False, True],
         # the drainage map without its legend, the orders' lines as slide text from
         # make_global60_candidate_sheets.py's line_layer calls (KB §69.209)
         key=dict(cols=3, items=[("order %d" % n, [(rgb, "line", w)]) for n, (q, rgb, w) in zip(
             (5, 4, 3), [(a[1], a[3], a[4]) for a, _ in _figure_calls("make_global60_candidate_sheets.py",
                                                                      "line_layer")])
             if q.endswith(str(n))]),
         # the Fill map and its colour bar cut free of their small, dim labels; the labels set as slide text
         # (one crop with the labels until KB §69.195)
         crop=[(79, 804, 1417, 1270), (90, 1336, 1406, 1359), None], stack=480,
         # the colour bar's ends over its ends, a scale rather than words (KB §69.214)
         captions=["Ius Chasma, 271–286°E: the depth Fill added", ("0 m", "800 m and more"),
                   "Mars ±60°: the routed drainage, orders 3 to 5"],
         # number tiles, bullets until KB §69.191
         tiles=[("2,077 m", "Fill raised the Ius canyon floor into a synthetic lake; 56.1% of the first network "
                 "ran across it"),
                ("60.5%", "of stream cells across ±60° removed by the fill mask as such artefacts"),
                ("969,822 · 89.8%", "routed segments, and the share under 2°; order ≥ 3 meets valleys no better than "
                 "chance"),
                ("5 → 2", "the highest stream order, as the area threshold runs from 1 to 500 km²: a setting")],
         points=[],
         source="§25.1, §25.2, §47.4, §53.6, §54.4, §69.50"),
    dict(title="Volcanic against fluvial channels (H2, stage one)", hyp="H2",
         # drawn as shapes from the logs, the picture until KB §69.206
         chart=[dict(data="t4", part=0, box=(0, 0, 400, 262), label_w=150, same_line=True, log=True,
                     ticks=[0.5, 1, 2, 5, 10, 20], key_left=True,
                     panels=["A  H2 expects the volcanic channels steeper"],
                     rows=["All candidates ≥ 1 km", "Strahler order ≥ 2"],
                     series=[("Ius Chasma (fluvial / collapse)", "blue", "dot"),
                             ("Athabasca Valles (volcanic)", "orange", "dot")],
                     axis=(0.5, 20, None, "median channel gradient, m per km, log scale")),
                dict(data="t4", part=1, box=(430, 0, 418, 262), label_w=160, bars=True, base=0.5, fmt="%.2f",
                     key_left=True, panels=["B  Thermal response adds nothing"],
                     rows=["Gradient alone", "Thermal response alone", "Both"],
                     series=[("all candidates", "ink", "square"), ("order ≥ 2", "muted", "square")],
                     axis=(0.5, 1.0, 0.1, "telling the two windows apart: cross-validated AUC"),
                     ref_line=(0.5, "chance"))],
         tiles=[("2,588 · 3,272", "candidates at Ius Chasma (fluvial) and Athabasca Valles (volcanic), each "
                 "window an origin"),
                ("1.4 · 10.2", "median gradient, m/km: the volcanic window's channels are shallower, not steeper"),
                ("0.50 · 0.81", "AUC telling the windows apart, by thermal response alone (chance) and by gradient "
                 "alone")],
         points=[],
         source="§51.1"),
    dict(title="Lava flows: do the infrared mosaics show margins Viking misses? (H1)", hyp="H1",
         # drawn as shapes from the logs, the picture until KB §69.206
         chart=dict(data="t5", h=262, label_w=190, label_col=60, key_left=True,
                    rows=["Viking red", "Viking green", "Viking blue", "THEMIS day IR", "THEMIS night IR",
                          "diurnal-contrast index"],
                    series=[("geologic-map contacts, 1:20 M (905 profiles, 10 contacts)", "blue", "ring"),
                            ("lava margins traced on CTX (633 profiles, 78 margins)", "orange", "dot")],
                    axis=(0, 45, 5, "share of profiles the band separates (dot) and 95% interval over margins"),
                    label_step=10, ref_line=(10, "chance 10%")),
         tiles=[("19.7% · 14.8%", "day IR and Viking red on 78 CTX margins and 10 lAv contacts; chance 10%; "
                 "the difference's interval includes 0"),
                ("56 of 85", "automated margins kept when read again blind (+3.3 points); no analyst has checked "
                 "them"),
                ("76%", "of the volcanic plains come out Normal Ground: lava flows come from the geologic map")],
         points=[],
         source="§43.2, §43.3, §47.2, §57.1, §69.52, §69.105"),
    dict(section=("Classification", "Scored on labels the model never saw"), special="scoring"),
    dict(title="The four-class landform map at ±60°",
         images=[("layout", "04_global60_landforms")],
         # the legend as slide text from make_global60_maps.py's layer and colours (a picture until KB §69.209)
         key=_landform_key("make_global60_maps.py", "Landforms — SVM", 4, "The SVM map, 11 × 11 majority, 200 m "
                           "(filled), and the held-out labels (outlined; scored, never trained on)", True, cols=1),
         key_w=250, map_h=270,
         # number tiles, bullets until KB §69.192
         tiles=[("329 · 183", "of 512 hand-drawn polygons trained on and held out, by whole 15° blocks"),
                ("66.7% · 73.8%", "balanced accuracy held out, and overall (κ 0.58), at 200 m"),
                ("2%", "lava tube's user's accuracy; Normal Ground and Crater are reliable")],
         points=[],
         source="§31.3, §55.3, §57, §69.35, §69.50"),
    dict(title="Does thermal infrared improve the classification? (T1)", hyp="T1",
         # drawn as shapes from the logs, the picture until KB §69.206
         chart=dict(data="t1", h=262, label_w=200, label_col=150, col_head="points [95% interval]",
                    rows=["thermal bands, 200 m", "thermal bands, 400 m", "visible bands (Viking), 400 m",
                          "visible + thermal, 400 m"],
                    series=[("resolved: the interval clears 0", "blue", "dot"), ("not resolved", "muted", "ring")],
                    axis=(-15, 15, 5, "held-out accuracy the left-out bands add, points; right of 0, they help"),
                    signed=True, zero=True,
                    note="ArcGIS Pro SVM over ±60°, the same split and settings for every band set; paired bootstrap, 183 held-out polygons, 1,000 resamples"),
         # three number tiles under the chart, which carries the +1.36 and +1.97 itself (bullets until KB §69.187)
         tiles=[("+1.3", "a second implementation's thermal gain: the chart's result holds"),
                ("63.1% · 63.4%", "balanced accuracy with and without thermal (200 m): the gain is gone"),
                ("81.2% · 87.5%", "the seven-class U-Net without and with thermal: a drop not resolved by block")],
         points=[],
         source="§40.1, §56, §56.1, §69.86, §69.106"),
    dict(title="Mapped, the thermal bands change 14.9% of the map",
         # the figure's two maps side by side across the slide, cut free of its small labels and white legend
         # column; the captions and the legends set as slide text (one white figure at 262 pt until KB §69.201)
         images=[("file", r"final_img\21_thermal_change.png"), ("file", r"final_img\21_thermal_change.png")],
         crop=[(13, 49, 1395, 511), (13, 645, 1395, 1107)],
         captions=["A  ±60°: the share of each 0.5° cell that changes; boxed, panel B",
                   "B  Hellas, 25–115°E, 55–25°S: the class with the thermal bands, and without"],
         keys=[(3, [(label.replace(" %", "%"), rgb) for _, label, rgb in _SHARE]),
               (2, [(_GROUP_KEY.get(code, label), rgb) for code, label, rgb in _KINDS])],
         # number tiles under the chart, bullets until KB §69.190
         tiles=[("14.9% · 1.4", "of ±60° changes class without the THEMIS bands, against 1.4 points of held-out "
                 "accuracy"),
                ("44.4% · 24.6%", "of hills and of lava tube change; the Hellas window 22.7%, half between Crater and "
                 "lava tube"),
                ("71.1%", "of the map takes its all-band class from slope and relief alone: a score measures the "
                 "polygons")],
         points=[],
         source="§69.148, §69.149, §69.151"),
    dict(title="Deep learning: a box detector, then a U-Net that maps provinces",
         # the key beside frame B, as on slide 28, the tiles the column's full height (KB §69.215: under the tiles it
         # left the column's foot empty)
         images=[("layout", "17_x5c_unet_provinces")], map_left=True, legend_xy=(0, 0, 186),
         # the two frames cut free of their 9 pt titles, the titles 12 pt captions, B's scale bar drawn as shapes:
         # frames as (box, caption) in the __map export's pixels, the bar's ends there (a picture until KB §69.210)
         frames=[((12, 48, 1486, 542), "A  ±60°: Crater 55%, Normal Ground 39%, lava tube 4.7%, hills 1.0% of the "
                  "area"),
                 ((12, 622, 796, 1236), "B  A held-out block with 3 classes, 270–285°E, 15–30°N")],
         scale=dict(px=(850, 1030), km=_figure_scalebar("make_unet_map.py")),
         key=_landform_key("make_unet_map.py", "Landforms — U-Net, two", 4, "The U-Net map, two passes, 200 m (filled), "
                           "and the held-out labels (outlined, never trained on)", True, cols=1),  # KB §69.209, §69.215
         # number tiles, bullets until KB §69.192
         tiles=[("41.9% · 87.6%", "RetinaNet: Crater polygons found, boxes right"),
                ("98.9%", "the U-Net held out, κ 0.980"),
                ("77.1% · 2.4%", "lava tube user's accuracy, U-Net and SVM"),
                ("82.6%", "of the ring around named craters is 'Crater'")],
         points=[],
         source="§66.1, §66.2, §66.5, §66.6–66.9"),
    dict(title="Seven classes and a third label set",
         # drawn as shapes from the logs, the picture until KB §69.206
         chart=dict(data="seven", w=510, label_w=130, bars=True, base=0, label_step=50,
                    panels=["A  Producer's: held-out area found", "B  User's: map class right"],
                    rows=["Crater", "steep/windy hills", "lava tube", "Normal Ground", "volcanic edifice", "apron",
                          "fluvial channel"],
                    series=[("SVM, seven classes, v3 labels", "orange", "square"),
                            ("U-Net, two passes", "blue", "square")],
                    axis=(0, 100, 25, "%")),
         tile_cols=1,
         # number tiles under the chart, bullets until KB §69.190
         tiles=[("971", "reviewed labels in seven classes (v2): Crater narrowed; edifice, apron and fluvial "
                 "channel added"),
                ("10,269 · 1,652", "training and held-out polygons (v3), drawn after the v2 scores were read: not a "
                 "fresh test"),
                ("87.6% · 39.1%", "U-Net and SVM on the 237 v2 held-out polygons (κ 0.844, 0.288; on v2 69.0%, "
                 "42.5%)"),
                ("237, not 1,652", "polygons on which the U-Net's balanced lead is resolved; the gain is in accuracy "
                 "and macro F1")],
         points=[],
         source="§69.8, §69.24–69.26, §69.34, §69.49, §69.57, §69.76, §69.77, §69.81"),
    dict(title="The lead maps: the U-Net",
         images=[("layout", "17c_unet_v3_provinces")], map_left=True, legend_xy=(342, 310, 180),
         # as slide 26 (KB §69.210; the polygon counts left to the record, see there): with frames, legend_xy's x and y give way to the room beside frame B
         frames=[((12, 47, 1486, 541), "A  ±60°: Normal Ground 38%, Crater 28%, edifice 18%, fluvial 9%, apron 4%, "
                  "lava tube 1.9%, hills 1.5%"),
                 ((12, 621, 796, 1235), "B  A held-out block with 6 classes, 225–240°E, 15°S–0°")],
         scale=dict(px=(1610, 1771), km=_figure_scalebar("make_v3_sheets.py")),
         key=_landform_key("make_v3_sheets.py", "Landforms — U-Net, seven", 7, "The U-Net map, seven classes, 200 m",
                           False),          # KB §69.209; "two passes" left to slides 26 and 27, one line (§69.210)
         # number tiles, bullets until KB §69.192
         tiles=[("60–78%", "predicted before the run; scored above it, a leak was sought: none found"),
                ("93.5% · 53.0%", "'Crater' inside 469 named craters, and in the ring around them"),
                ("8.0%", "lava tube user's accuracy; none of 10 small edifices"),
                ("86.6% · 85.4%", "on two other sets of 14 held-out blocks")],
         points=[],
         source="§69.80, §69.81, §69.82, §69.84, §69.96, §69.105, §69.125, §69.126"),
    dict(title="The lead maps: the SVM",
         images=[("layout", "04c_global60_landforms_v3")], map_h=262,
         key=_landform_key("make_v3_sheets.py", "SVM, seven classes, v3 labels", 7, "The SVM map, seven classes, "
                           "third label set (filled), and the held-out labels (outlined)", True), key_w=330,   # KB §69.209
         # number tiles, bullets until KB §69.192
         tiles=[("40.0% → 18.2%", "Crater's producer's accuracy: the SVM's own rule would have kept the v2 map"),
                ("31.9%", "of ±60° drawn as fluvial channel"),
                ("37.9% · 45.6%", "on two other sets of 14 blocks: no better than the nearest training polygon")],
         points=[],
         source="§69.46, §69.81, §69.82, §69.84, §69.96"),
    dict(title="Why the SVM falls short: it sees one pixel, not where the pixel lies",
         # drawn as shapes from the logs, make_fig_final.py's svm_windows.png until KB §69.203
         chart=dict(data="svm_windows", h=262,
                    panels=["A  237 v2 held-out polygons", "B  1,652 v3 held-out polygons"],
                    rows=["One pixel", "Windows to 20 km", "Windows to 51 km", "51 km and map coordinates",
                          "U-Net, third label set"],
                    series=[("SVM stand-in, second label set", "blue", "dot"),
                            ("SVM stand-in, third label set", "orange", "dot"), ("U-Net v3", "ink", "square")],
                    axis=(30, 100, 10, "accuracy at the test points (%)"),
                    note="Stand-in: scikit-learn SVM (RBF) on the 200 m stack, 2,000 training points a class, "
                         "each trained once; windows add each band's mean and spread; coordinates are the "
                         "point's x and y"),
         # number tiles under the chart, bullets until KB §69.190
         tiles=[("83.2% · 73.8%", "each pixel's nearest training polygon against the SVM, four classes; elevation and "
                 "latitude alone 62.5%"),
                ("39.2% → 69.2%", "a stand-in SVM given its surroundings: 62.0% with windows to 51 km, 69.2% with map "
                 "coordinates"),
                ("+26.2", "points the U-Net, which sees its surroundings, still leads: the classes are defined by where "
                 "they lie")],
         points=[],
         source="§69.35, §69.50, §69.95, §69.97, §69.98, §69.100"),
    dict(title="A probability sample, on automated labels",
         # drawn as shapes from the logs, make_fig_final.py's r2_vs_polygons.png until KB §69.203
         chart=dict(data="r2", h=262, same_line=True,
                    rows=["Lead: U-Net, v3 labels", "Lead: SVM, v3 labels", "Four-class SVM", "Four-class U-Net",
                          "Seven-class SVM", "Seven-class U-Net"],
                    series=[("probability sample, 95% interval", "orange", "dot"),
                            ("held-out polygons: 183 for the four-class maps, 237 for the others", "blue", "ring")],
                    axis=(0, 100, 20, "overall accuracy (%)")),
         # number tiles under the chart, bullets until KB §69.190
         tiles=[("142 of 175", "random points decided, 25 per class of the seven-class SVM map, labelled blind on "
                 "CTX"),
                ("49.6% · 21.7%", "the lead U-Net against the v2 U-Net (+17.5 to +38.4); the SVM 40.2% against 39.9%"),
                ("66.7%", "the automated labelling on 27 hidden points, under its 70% bar; it called 79.8% Normal "
                 "Ground"),
                ("+34.4", "points the U-Net leads the SVM away from Normal Ground (interval +5.1 to +63.7)")],
         points=[],
         source="§69.53, §69.55, §69.77, §69.81"),
    dict(section=("The answer", "Lava or water at Athabasca Valles? The verdicts, the limits, what next"),
         title="Back to Athabasca Valles: what told the lava apart",
         images=[("layout", "15_athabasca_type_area")], side_h=320, special="evidence", **_ATHABASCA,
         # each line of evidence as a row: its verdict chip and the numbers behind it as bars, the first bar the one
         # that decides; mark: a reference line (bullets until 12-01, KB §69.186)
         rows=[dict(kind="no", name="Thermal pair", what="r with calibrated inertia, here",
                    bars=[("contrast index", 0.01, "r −0.01"), ("Viking colour", 0.64, "r −0.64")]),
               dict(kind="no", name="Band contacts", what="unit contacts and traced margins found",
                    bars=[("day IR", 19.7, "19.7%"), ("Viking red", 14.8, "14.8%")], mark=(10, "chance 10%")),
               dict(kind="yes", name="Crater density", what="catalogued craters per million km²",
                    bars=[("lAv, the lava", 1122, "1,122"), ("older unit", 1760, "1,760"),
                          ("older unit", 2183, "2,183")]),
               dict(kind="yes", name="Channel form", what="median channel gradient, m/km",
                    bars=[("Athabasca", 1.4, "1.4"), ("Ius Chasma", 10.2, "10.2")])],
         answer="At Athabasca the lava is told apart by its craters and its channels' form, not by the thermal "
                "pair.",
         source="§42.2, §42.4, §47.2, §51.1, §69.52, §69.121"),
]

# ------------------------------------------------------------------ what the project adds: its original work and
# findings (KB §69.163, §69.164); the same, at length and with links, is docs/contributions.md in the repository
LAYOUTS = r"..\..\Mars Project\Global60\layouts" + "\\"      # the full layout sheets, cut to their map frames

ORIGINAL_WORK = [   # the five original products as a catalogue, one tile each (KB §69.164; drawn since KB §69.185,
    # the audiences of KB §69.167 on the tiles): thumb is (image under build\, crop box in source pixels)
    dict(product="Co-registered ±60° stack", hero="4 sources, 1 grid",
         thumb=(LAYOUTS + "23_terrain_bands.png", (250, 262, 640, 490)),
         user="Mars landform mappers",
         where="release derivatives-2026-11-11", kb="§16, §18, §28"),
    dict(product="Landform training labels", hero="11,921 polygons",
         thumb=(r"final_img\dark\20_labels_v3.png", (20, 650, 1000, 1110)),
         user="Classifier builders and evaluators",
         where="repository, exports/", kb="§69.8, §69.56, §69.150"),
    dict(product="Scored crater and drainage candidates", hero="465,354 depressions",
         thumb=(r"final_img\dark\11_global60_depressions__map.png", (300, 49, 1100, 529)),   # inside the map frame (§69.197)
         user="Crater-detection researchers",
         where="release data-2026-11-12", kb="§53.4, §53.6, §69.50"),
    dict(product="Athabasca and Ius review layers", hero="86 lava margins, 1,476 km",
         thumb=(r"final_img\dark\14_validation.png", (60, 60, 900, 590)),
         user="Athabasca and Elysium geologists",
         where="repository, exports/", kb="§69.52, §69.105, §69.152"),
    dict(product="Trained models and the scripts", hero="14 models, 274 scripts",
         thumb=(r"final_img\dark\17c_unet_v3_provinces__map.png", (400, 48, 1200, 540)),   # inside the map frame (§69.197)
         user="Teachers, students, anyone rebuilding",
         where="release data-2026-11-12; build/", kb="§54, §69.81, §69.130"),
]

NOT_ORIGINAL = ("Not original: the four source mosaics, the reference data (Robbins, the geologic map, TES) and "
                "standard derivatives such as slope and hillshade.")

ORIGINAL_PART = ("What the project leaves", "Original data and findings: what exists only here, and what each is good for")

ORIGINAL_SLIDES = [   # the original products shown, after the overview table; figure_slide's keys, crop in source pixels
    dict(title="The co-registered stack: the traps solved once",
         # the two maps stacked left and larger, their small titles set as slide text, the tiles in a column beside
         # (one crop with both maps side by side above a tile row, the slide's foot empty, until KB §69.202)
         images=[("file", LAYOUTS + "23_terrain_bands.png"), ("file", LAYOUTS + "23_terrain_bands.png")],
         crop=[(66, 251, 796, 496), (839, 251, 1569, 496)], stack=500,
         captions=["A  Slope, 0–17.8° stretched (dark flat)", "B  Local relief over 1.8 km, 2–558 m stretched"],
         # three number tiles, bullets until KB §69.188
         tiles=[("7 bands", "in the stack; shown: slope and local relief over ±60° at 200 m, on the Viking and "
                 "THEMIS grid"),
                ("10 µm", "how close the DEM lands on its native 200 m; day and night IR never resampled"),
                ("24,335 of 35,565", "rows with no data in the DEM's last column at 180°: found, patched, every "
                 "product redone")],
         points=[],
         source="§18, §28.1, §28.2, §54, §69.150"),
    dict(title="The training labels: a ready test set for landform classifiers",
         images=[("file", r"final_img\20_labels_v3.png")], side_h=320, tile_cols=1,   # 330 until §69.211
         # the frames cut free of their 9 pt titles, the titles as captions (A's areas are in the record, its counts
         # the tiles'), the legend as slide text beside them (KB §69.211)
         frames=[((12, 48, 1396, 512), "A  ±60°: the training and held-out labels"),
                 ((12, 644, 1396, 1108), "B  Tharsis, 135–75°W, 10°S–10°N: edifice and apron labels")],
         grid_cols=1, grid_side=124, key=_labels_key(),
         # number tiles, bullets until KB §69.192
         tiles=[("512 · 971 · 11,921", "polygons drawn, reviewed, placed by rule"),
                ("10,269 · 1,652", "training and held out, by whole 15° blocks"),
                ("3.84%", "of ±60° labelled, in 192 blocks"),
                ("7 classes", "coded alike in every file; terrain, not material")],
         points=[],
         source="§69.8, §69.56, §69.81, §69.150"),
    dict(title="Benchmarks for DEM-only crater and channel detection",
         # the four map frames cut free of their small titles and keys, in two columns (the detector over the
         # catalogue; A over B), titles as captions, each column's key as slide text from its layout script's
         # BREAKS and legend rows; the tiles in a column beside (two whole sheets side by side until KB §69.209)
         images=[("layout", "11_global60_depressions")] * 2 + [("file", r"final_img\19_channels_vs_valleys.png")] * 2,
         map_only=[True, True, False, False],
         crop=[(12, 48, 1486, 542), (12, 612, 1486, 1106), (12, 48, 1396, 512), (12, 644, 1396, 1108)],
         grid=2, tile_w=236,
         captions=["The detector: closed depressions ≥ 1 km", "Robbins & Hynek 2012: catalogued craters",
                   "A  ±60°: routed order ≥ 3 against the mapped valleys",
                   "B  The southern highlands, 90°W–0°, 60–30°S"],
         col_keys=[dict(title="Both maps: closed depressions or craters ≥ 1 km per 10⁴ km²", cols=4, chip=15,
                        items=[(label, [(rgb, "fill")]) for _, label, rgb in
                               _figure_constant("make_global60_candidate_sheets.py", "BREAKS")]),
                   dict(cols=1, items=[(label.replace("\n", " "), [(rgb, "line", 72 * h)]) for rgb, h, label in
                                       _figure_local("make_channel_valley_layout.py", "legend", "rows")])],
         # number tiles, bullets until KB §69.191
         tiles=[("465,354 · 352,796", "closed depressions per 0.5° cell (left, top) against catalogued craters "
                 "(bottom), all released"),
                ("63.2% · 52.4%", "precision and recall at ≥ 5 km: the score a new DEM-only detector has to beat"),
                ("2.8% · 3.3%", "of order ≥ 3 routed length within 5 km of a mapped valley, and of a rotated map; "
                 "18.0% at 45–60°S")],
         points=[],
         source="§53.4, §53.6, §69.45, §69.50, §69.147"),
    dict(title="The review layers: what was accepted at Ius and Athabasca",
         images=[("file", r"final_img\14_validation.png")], whole=True, map_h=192,   # 200 until KB §69.210
         # the two frames cut free of their 9 pt area titles, the titles 12 pt captions (one crop with the titles
         # and the frames until KB §69.210); boxes in the export's pixels
         frames=[((12, 49, 1237, 623), "Ius Chasma"), ((1283, 49, 1971, 623), "Athabasca Valles")],
         # the legend band cut off, set as slide text from make_validation_sheet.py's layers, named as the
         # export names them (make_final_figs.py drops the review-field note); a picture until KB §69.209
         key=_review_key(),
         # number tiles, bullets until KB §69.191
         tiles=[("3,791 of 9,287", "automated candidates at the two type areas, reviewed one by one"),
                ("54% · 50%", "precision of the best channel sets; 10% and 13% for depressions"),
                ("202 · 381 · 86", "channels, crater rims and lava margins kept; the margins 1,476 km on CTX, finer "
                 "than 1:20 M"),
                ("56 of 85", "margins kept by a blind second reading (12 certain, 47 probable, 27 inferred); no "
                 "analyst yet")],
         points=[],
         source="§46, §69.33, §69.52, §69.55, §69.105, §69.147, §69.152"),
    dict(title="Where to trust the lead maps: block scores, and where they agree",
         images=[("file", LAYOUTS + "25_block_scores.png"), ("file", r"final_img\map_agreement_v3.png")],
         crop=[(66, 236, 1044, 564), (101, 883, 1592, 1381)], stack=480,
         # panel B cut to its map frame; its title a caption and its legend slide text, colours labelsets' and
         # make_fig_map_agreement.py's, the IoU from its log (a picture with an 8 pt legend until KB §69.209)
         captions=["A  The U-Net on the third label set: 86.5% over all blocks",
                   "B  Seven classes, third label set: the SVM against the U-Net"],
         key=dict(title="Where both maps give a class: its intersection over union", cols=2,
                  iou="v3", items=[(c, [(_COLOURS[c], "fill")]) for c in _CLASSES]
                  + [("the maps differ", [(tuple(int(_figure_env("make_fig_map_agreement.py")["DIFFER"][i:i + 2], 16)
                                                 for i in (1, 3, 5)), "fill")])]),
         # number tiles, bullets until KB §69.191
         tiles=[("67.5% · 73.3%", "the U-Net's weakest held-out blocks, 60–75°E, 30–45°N and Tharsis; dark green "
                 "is 90% and over"),
                ("3 of 14", "held-out blocks in which the SVM reaches 60%: trust the green blocks"),
                ("47.5%", "of ±60° where both maps give the same class, mostly the plains: there a boundary does not "
                 "hang on the method")],
         points=[],
         source="§69.46, §69.81, §69.150"),
]

FINDING_SLIDES = [   # findings shown with their picture, after the findings cards
    dict(title="A finding: night IR ranks calibrated inertia within 10 km",
         images=[("file", LAYOUTS + "24_themis_inertia.png")], crop=[(60, 240, 1575, 612)],
         # the two frames cut free of their 9 pt titles (boxes inside the crop), the titles as captions; the tiles
         # give the correlations B's title quoted (KB §69.211)
         frames=[((6, 26, 736, 369), "A  Ius Chasma: night infrared (DN, stretched)"),
                 ((779, 26, 1509, 369), "B  Ius Chasma: THEMIS thermal inertia")],
         # number tiles, bullets until KB §69.191
         tiles=[("+0.603 · +0.509", "ρ inside 10 km tiles, Ius and Athabasca, against the USGS inertia mosaic "
                 "(Fergason et al. 2006)"),
                ("97–99%", "of the 10 km tiles in which the night band ranks inertia the right way"),
                ("+0.442 · +0.185", "across a whole window; the offset strips and the night stretch a likely reason, "
                 "not measured"),
                ("10 km", "the night mosaic ranks materials within about this, never across regions")],
         points=[],
         source="§69.144, §69.150"),
    dict(title="A finding: terrain decides most of the landform map",
         images=[("file", LAYOUTS + "22_bandset_change.png")], crop=[(60, 190, 950, 1200)],
         # the three frames cut free of their 7 pt titles (boxes inside the crop), named as the rows beside them,
         # whose bars give the titles' numbers (KB §69.211)
         frames=[((6, 34, 886, 329), "A  No thermal bands"), ((6, 371, 886, 669), "B  No visible bands"),
                 ((6, 709, 886, 1004), "C  Slope and relief alone")], grid_cols=1,
         # the maps' colour scale, which the crop leaves out, as a key from make_bandset_change_layout.py's key()
         # call and the SHARE it takes from make_thermal_change_layout.py (slide 25's scale; KB §69.212)
         after_keys=[dict(title=[a[2] for a, _ in _figure_calls("make_bandset_change_layout.py", "key")][0], cols=3,
                          items=[(label.replace(" %", "%"), [(rgb, "fill")]) for _, label, rgb in _SHARE])],
         # the share of the map that changes beside the held-out score, drawn (bullets until KB §69.187)
         compare=dict(head="The four-class SVM retrained without each band set, 400 m",
                      rows=["No thermal bands", "No visible bands", "Slope and relief alone"],
                      left=("Share of ±60° that changes class", [17.1, 27.4, 28.9]),
                      right=("Held-out accuracy", [68.5, 74.7, 70.8]), ref=(70.5, "all bands 70.5%")),
         # the takeaway in an answer band, two bullets until KB §69.195
         answer="The maps tell the band sets apart; the held-out score hardly does. Map the change, not only the "
                "score.",
         points=[],
         source="§56.1, §69.149"),
]

GET_IT = {   # how to get, read and check the original work, on one slide (KB §69.167; merged 12-01, KB §69.185)
    "url": "https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data",
    "url_text": "github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data",
    "releases": ["data-2026-11-12 · 14.0 GB", "two derivatives releases", "final-2026-11-29"],
    "restore": "restore.py downloads, rejoins and checks them",
    "facts": [("Read it", "GeoTIFFs and a GeoPackage; QGIS and GDAL read every file. Pixel value = class code 1–7, "
                          "255 = none."),
              ("Mind the frame", "Equidistant cylindrical, central meridian 180°. Assume 0° and every feature lands "
                                 "half a planet away."),
              ("Reuse it", "Data CC BY 4.0, scripts MIT; CITATION.cff cites the release and the paper.")],
    "record_head": "Every number can be checked",
    "record": [("274 scripts", "make every raster, map, chart, the paper and this deck"),
               ("Knowledge base", "every result in a numbered section"),
               ("Predictions first", "each test's rule written before it ran"),
               ("Checked by script", "every number in paper and deck; CI on each push"),
               ("SHA-256 releases", "restore.py checks every file")],
}

APPENDIX = [   # backup slides after the bibliography: the slides cut from the talk on 11-28 (KB §69.161), taken
    # from the committed final.py by script with plain titles (KB §69.168); figure_slide's keys
    {'title': 'Smaller blocks do not uncover a stronger thermal signal', 'hyp': 'T3', 'images': [('layout', '18_t3_tes_blocks')] * 2, 'crop': [(12, 48, 1396, 512), (12, 644, 1396, 1108)], 'stack': 500, 'captions': ['A  Night IR: pooled r +0.110', 'B  Diurnal-contrast index: pooled r −0.085'], 'key_at': 'beside', 'key': dict(title=[a[2] for a, _ in _figure_calls('make_tes_block_layout.py', 'text') if a[4] == 'key_title'][0], cols=1, items=[(label, [(rgb, 'fill')]) for rgb, label in _figure_local('make_tes_block_layout.py', 'legend', 'rows')], note=[a[2] for a, _ in _figure_calls('make_tes_block_layout.py', 'text') if a[4] == 'key_note'][0].replace('\n', ' ')), 'tiles': [('97% · 93%', 'of 1,728 blocks at 5° in which night IR and the index have the physical sign; strongest on high-inertia southern ground'), ('2–5°', "the blocks in which night IR peaks against TES (0.15–0.2 was predicted); below 2° too few TES cells; Viking's r shrinks with the block")], 'points': [], 'source': '§69.29, §69.30'},
    {'title': 'Material information in the maps and night mosaic', 'chart': dict(kind='heat', data='t13', h=290, scale='enrich', fmt='×%.2f', label_w=140, area_w=62, area_head='of the map', head_h=22, key_label='share in the class ÷ share overall', panels=['A  U-Net, third label set', 'B  SVM, third label set'], rows=['Crater', 'steep/windy hills', 'lava tube', 'Normal Ground', 'volcanic edifice', 'apron', 'fluvial channel'], cols=['dust (A)', 'duricrust (C)', 'sand, rock (B)']), 'tiles': [('0.220 · 0.257', "Cramér's V of the U-Net and SVM maps with the geologic units: little material information"), ('−0.493', "Viking red against calibrated inertia across the Athabasca window, closer than night IR's +0.185")], 'points': [], 'source': '§69.136, §69.144'},
    {'title': 'Tributary orders follow the area threshold', 'chart': dict(kind='lines', data='t7', h=262, xlog=True, xlim=(0.8, 650), xticks=[1, 2.5, 5, 10, 20, 50, 100, 200, 500], panels=['A  The highest Strahler order', 'B  First-order cells on slopes ≥ 2°, %'], series=[('Ius Chasma, by channel threshold', 'blue', 'dot')], ylims=[(0, 6), (0, 60)], yticks_by=[[0, 1, 2, 3, 4, 5, 6], [0, 20, 40, 60]], step_panels=[0], point_labels=[0], point_fmts=['%g', '%.1f'], refs=['the rule set in advance: half on real slopes'], ref_plain=True, xlabel='channel threshold, km² of catchment'), 'tiles': [('5 → 2', 'the highest order at Ius Chasma as the threshold runs from 1 to 500 km², about one per tenfold'), ('30.8–36.7%', 'of first-order cells on slopes ≥ 2°; the rule set in advance asked for half: no threshold passes')], 'points': [], 'source': '§47.4'},
    {'title': "The landform classes against the geologic map's lava units", 'chart': dict(kind='heat', data='t8', w=560, scale='enrich', fmt='×%.2f', label_w=150, area_w=56, gap=0, key_label='share in the group ÷ share overall', rows=['Volcanic (v)', 'Volcanic edifice (ve)', 'Volcanic field (vf)', 'Highland (h)', 'Highland massif (hm)', 'Highland undivided (hu)', 'Impact (i)', 'Apron (a)', 'Transition (t)', 'Transition undivided (tu)', 'Lowland (l)', 'Polar (p)'], cols=['Crater', 'steep/windy hills', 'lava tube', 'Normal Ground'], corner='geologic unit group'), 'tile_cols': 1, 'tiles': [('×3.30 · ×4.29', "'lava tube' on volcanic edifice and apron units: it marks volcano flanks"), ('×0.84', "'lava tube' on the volcanic plains, 76% of which come out Normal Ground: lava flows come from the geologic map")], 'points': [], 'source': '§43.2, §43.3, §57.1'},
    dict(title="Athabasca Valles: the review layers in detail",
         images=[("file", LAYOUTS + "09_athabasca_digitising.png")], crop=[(64, 202, 1093, 1061)],
         # its legend as two keys from make_candidate_maps.py (three bullets naming the colours until KB §69.212;
         # their margins, grades and blind reading are slide 43's tiles); the candidates' counts are §42.1's
         side_keys=_digitising_keys({"Channels:": 409, "Closed": 1709}),
         points=[],
         say=["Orange: 86 lava-flow margins (1,476 km) traced on CTX, where the geologic map gives contacts at 1:20 M",
              "Graded as drawn: 12 certain, 47 probable, 27 inferred; a blind second reading kept 56 of 85",
              "Yellow: crater rims and blue: channels, accepted in review; cyan and magenta: candidates "
              "(409 rock-floored channels, 1,709 depressions)"],
         source="§42.3, §69.52, §69.105, §69.152"),
    {'title': "Do the composite's classes repeat? (H3)", 'hyp': 'H3', 'chart': dict(data='t6', h=262, label_w=150, fmt='%.2f', panels=['A  Stability: west- against east-trained maps, ARI', 'B  Coherence: neighbouring pixels in one class'], rows=['Viking RGB', 'day IR', 'night IR', '4-band composite', '5-band composite'], series=[('single input', 'blue', 'dot'), ('composite', 'orange', 'dot')], axis=(0, 1, 0.2, '0 to 1')), 'tiles': [('0.40 · 0.61–0.89', 'adjusted Rand index, west against east half of Ius Chasma: the 4-band composite, then the single inputs'), ('0.85', "the composite's coherence, the highest of all: stable is not the same as meaningful")], 'points': [], 'source': '§47.3'},
    {'title': 'Where each held-out class lands, by smoothing window', 'chart': [dict(kind='heat', data='held_out', part=0, box=(0, 0, 452, 290), fmt='%.0f%%', percent=True, diag=True, label_w=150, head_h=34, panels=['A  Where each held-out class lands'], rows=['Crater', 'steep/windy hills', 'lava tube', 'Normal Ground'], cols=['Crater', 'steep/windy hills', 'lava tube', 'Normal Ground'], row_note='%.0f%% of the held-out area', col_note="user's %.0f%%", col_flag=0.1, corner=['rows: hand-drawn class', 'columns: map class']), dict(kind='lines', data='held_out', part=1, box=(482, 0, 366, 290), panels=['B  Held-out accuracy by majority window, %'], series=[('200 m map', 'blue', 'dot'), ('400 m map', 'orange', 'dot')], xlim=(0.3, 11.9), ylim=(57, 77), yticks=[60, 65, 70, 75], tick_w=30, refs=['one class everywhere'], ref_plain=True, ref_value=True, mark_label='published: 200 m, 11 × 11, %.1f%%', mark_at=(-12, 22), xlabel='majority filter window, cells')], 'tiles': [('~2 km', 'the smoothing window, set by feature size, not by score: the labelled polygons are large, so smoothing raises every score'), ('200 m', 'halving the cell bought no held-out accuracy')], 'points': [], 'source': '§32.2, §55.3, §57'},
    {'title': 'What beats the SVM: position, not height', 'chart': dict(kind='lines', data='baselines', w=540, cols=1, panels=['Four classes (183 held-out polygons)', 'Seven classes (237 held-out polygons)'], series=[('SVM, accuracy', 'blue', 'dot'), ('SVM, balanced accuracy', 'orange', 'dot')], refs=['U-Net', 'nearest training polygon', 'elevation and latitude only', 'one class everywhere'], ref_w=200, ylim=(20, 100), yticks=[20, 40, 60, 80, 100], ylabel='held-out score, %', ylabel_key=True, xlabel='mode filter width (reference lines: accuracy)'), 'tiles': [('83.2% · 82.1%', 'the nearest training polygon, and the SVM after a 51 km majority filter: four classes'), ('62.5%', 'elevation and latitude alone, 3.9 points over one class everywhere'), ('31.8 · 42.5 · 45.6', 'seven classes: elevation and latitude, the SVM, the nearest polygon; filtering leaves the SVM flat')], 'points': [], 'source': '§69.35, §69.50', 'tile_cols': 1},
    {'title': 'The RetinaNet box detector', 'images': [('layout', '16_x5_detections')], 'tiles': [('71.1%', 'boxes right if every box said Crater, against its 87.6%; hills and lava tube never named'), ('4.5%', 'Normal Ground recall after retraining unfrozen for 30 epochs')], 'points': [], 'source': '§66.1, §66.2, §66.5', 'map_left': True,
     # the frames cut free of their titles and scale bar, the legend as slide text (KB §69.211), beside frame B as on
     # slide 28, the tiles the column's full height (KB §69.215)
     'legend_xy': (0, 0, 186), 'tile_cols': 1,
     'frames': [((12, 48, 1486, 542), 'A  Where it ran: the 14 held-out 15° blocks'),
                ((12, 622, 796, 1236), 'B  The block with the most held-out polygons (57), 75–90°E, 30–15°S')],
     'scale': dict(px=(850, 1057), km=_figure_scalebar('make_dl_map.py')), 'key': _box_key()},
    {'title': 'The four-class SVM and U-Net under one scorer', 'chart': dict(data='four', w=510, label_w=130, bars=True, base=0, label_step=50, panels=["A  Producer's: held-out area found", "B  User's: map class right"], rows=['Crater', 'steep/windy hills', 'lava tube', 'Normal Ground'], series=[('SVM, four classes, 200 m', 'orange', 'square'), ('U-Net, two passes', 'blue', 'square')], axis=(0, 100, 25, '%')), 'tile_cols': 1, 'tiles': [('57 / 46%', "the SVM separating craters from their surroundings, against the U-Net's 91 / 83%"), ('68% · 55%', 'of the U-Net and SVM maps reproduced by elevation alone: the SVM is the landform map')], 'points': [], 'source': '§57, §66.7, §66.8, §66.9'},
    {'title': 'The seven-class SVM on the reviewed labels (v2)', 'images': [('layout', '04b_global60_landforms_v2')], 'tiles': [('734 · 237', 'of 971 reviewed labels, trained on and held out'), ('42.5% · 35.7%', 'held out (κ 0.31), against the four-class map on the same polygons'), ('×4.15 · ×5.69', 'edifice on edifice units, apron on apron units; fluvial channel over-predicted')], 'points': [], 'source': '§69.8, §69.24, §69.26',
     'key': _landform_key('make_v2_sheets.py', 'SVM, seven classes', 7, 'The SVM map, seven classes, second label set (filled), and the held-out labels (outlined)', True, exact=True), 'key_w': 330, 'map_h': 262},
    {'title': 'The seven-class U-Net on the reviewed labels (v2)', 'images': [('layout', '17b_unet_v2_provinces')], 'tiles': [('69.0%', "held out, κ 0.606; the SVM 42.5%, the four-class U-Net 44.1%"), ('56.9% · 41.9%', "balanced, U-Net and SVM: resolved here, not on v3's 1,652"), ('0.487 · 0.798 · 0.702', "user's accuracy, edifice, apron, fluvial channel: each above its share"), ('40.0%', 'of ±60° drawn as edifice; on the four original classes 61.9% against 98.9%')], 'points': [], 'source': '§69.25, §69.44, §69.57', 'map_left': True, 'legend_xy': (342, 310, 180),
     # as slide 28 (KB §69.211; the polygon count left to the record, §69.210)
     'frames': [((12, 47, 1486, 541), 'A  ±60°: edifice 40%, Normal Ground 20%, apron 15%, Crater 14%, fluvial 8%, '
                 'lava tube 1.9%, hills 0.5%'),
                ((12, 621, 796, 1235), 'B  A held-out block with 3 classes, 270–285°E, 15–30°N')],
     'scale': dict(px=(1610, 1790), km=_figure_scalebar('make_v2_sheets.py')),
     'key': _landform_key('make_v2_sheets.py', 'Landforms — U-Net, seven', 7,
                          'The U-Net map, seven classes, 200 m', False)},
    {'title': 'Seven classes lead, at a measured cost', 'chart': dict(data='seven_v2', w=510, label_w=130, bars=True, base=0, label_step=50, panels=["A  Producer's: held-out area found", "B  User's: map class right"], rows=['Crater', 'steep/windy hills', 'lava tube', 'Normal Ground', 'volcanic edifice', 'apron', 'fluvial channel'], series=[('SVM, seven classes (v2)', 'orange', 'square'), ('U-Net, seven classes, two passes', 'blue', 'square')], axis=(0, 100, 25, '%')), 'tile_cols': 1, 'tiles': [('66.0% · 79.9%', 'the SVM on classes 1–4, seven classes against four: a rule set first would keep the four'), ('−25.7', "points of Crater's producer's accuracy; shown anyway, for the new classes"), ('41.9% · 42.0%', "the SVM's balanced accuracy, seven against four (U-Net 56.9%, 56.7%): no gain in balance")], 'points': [], 'source': '§68.4, §69.24–69.26, §69.34'},
    {'title': 'What lifted the U-Net: the retrainings set out first', 'chart': dict(data='extra_runs', w=580, label_w=175, label_size=11.5, label_step=20, panels=['A  Accuracy', 'B  Balanced accuracy'], rows=['Neither: second label set', 'Cut pieces only', 'Added polygons only', 'Both: third label set', 'Both, without the thermal bands', 'Both, trained a second time', 'With Normal Ground squares on the extra edifice', "The same squares, learning rate fixed at the control's"], series=[('237 v2 polygons', 'blue', 'dot'), ('1,652 v3 polygons', 'orange', 'dot')], axis=(30, 100, 10, 'dot: score; line: 95% interval'), note='U-Net window maps, one training each; intervals resample the 14 blocks; the first row is the published second-label-set map'), 'tile_cols': 1, 'tiles': [('84.7%', 'balanced, both changes; 78.1% and 77.6% alone, 56.9% neither'), ('89.3%', 'added polygons alone, by accuracy; hills −37.4, lava tube −38.6'), ('86.8%', 'trained again: score within a point, edifice 8.7% against 16.3%'), ('88.5%', 'squares on the extra edifice: edifice 6.7% against 15.4%; Crater halved')], 'points': [], 'source': '§69.86, §69.88, §69.91, §69.93, §69.106, §69.125, §69.126'},
]

LIMITS = [   # (head, bars, one line); a bar is (label, value, scale top, value as shown); the (§…) go to the speaker
    # notes. Eight became six on 12-01 (KB §69.185); each drawn with its bars since KB §69.197, its longer text in
    # the paper
    ("The thermal mosaics are uncalibrated", [("against TES inertia", 0.1, 1, "|r| ≈ 0.1")],
     "8-bit and stretched region by region: contrast, not inertia (§24, §43.1, §56, §69.18)"),
    ("The classes are terrain classes", [("slope and relief alone", 71.1, 100, "71.1%")],
     "of the four-class map's classes; 'lava tube' marks volcano flanks (§40.1, §43.2, §69.133, §69.149)"),
    ("Seven classes cost the original four", [("SVM fluvial channel", 31.9, 100, "31.9%")],
     "of ±60°; both seven-class maps lose on the original four (§68.2, §69.24, §69.81)"),
    ("DEM candidates are prompts", [("precision ≥ 1 km", 15.3, 100, "15.3%"), ("precision ≥ 5 km", 63.2, 100, "63.2%")],
     "below ~5 km most closed depressions are not craters (§26.3, §53.4, §54.4, §69.50)"),
    ("The review is partial", [("reviewed of 9,287", 3791, 9287, "3,791")],
     "candidates; no analyst has checked the 86 traced lava margins (§69.33, §69.52, §69.55, §69.105)"),
    ("The scores are optimistic", [("on polygons", 87.6, 100, "87.6%"), ("on random points", 49.6, 100, "49.6%")],
     "blocks used three times; polygons sit where a class is clear (§66.5, §69.49, §69.53, §69.55, §69.82)"),
]

CONCLUSIONS = [   # (what the question asks about, verdict kind, verdict word, what decided it): the question's answer
    # as a scorecard in the verdict board's colours since KB §69.198 (six number tiles, KB §69.151, §69.185, until then:
    # "1 grid" and 87.6% -> 49.6% left, as slides 6 and 35 show them)
    ("Impact craters", "yes", "From topography",
     "The DEM finds them: 63.2% precision above 5 km; 104 of 109 rims"),
    ("Fluvial channels", "no", "No",
     "Routed paths follow the DEM (89.8% under 2°); gradient does not tell their origin"),
    ("Lava flows", "no", "No",
     "No margins that Viking misses; the flows come from the geologic map"),
    ("Thermal infrared", "part", "A little",
     "+1.4–2.0 points overall, none by balanced accuracy, though 14.9% of the map changes"),
]
ANSWER = ("The answer: for these 8-bit, region-stretched mosaics, no. Calibrated thermal data is the test the "
          "question deserves.")

NEXT_STEPS = [   # (the limit, as the limits slide names it; the step that answers it): drawn limit -> step since
    # KB §69.186, the limit by name since KB §69.197 (by its number, which the limits slide shows, until then)
    ("The review is partial",
     "Continue the candidate review at both type areas and digitize breached craters by hand"),
    ("The lava margins are unchecked",
     "Have an analyst check the traced lava margins (H1) and map rilles at a finer scale (H2)"),
    ("Seven classes cost the original four",
     "Correct the seven-class maps: the SVM's excess fluvial channel and lost Crater, the U-Net's small edifices and "
     "lava tube"),
    ("The scores are optimistic",
     "Relabel the probability sample with an analyst who passes its check, for unbiased accuracies and class areas"),
    ("The thermal mosaics are uncalibrated",
     "Calibrated thermal data: THEMIS inertia across ±60° (24 tiles, about 60 GB) and photo-interpreted material labels"),
]

NOTES = {   # speaker notes, keyed by slide title ("Part: <name>" for a divider); numbers as on the slides
    "title":
        "Mars Global Mosaic: one co-registered visible, thermal-infrared and elevation stack over ±60° of Mars, and "
        "what it can and cannot map. Every result shown is as frozen on 22 November 2026. The background is Ius "
        "Chasma in Viking colour on the project's 100 m grid.",
    "The talk in six parts":
        "The talk in six parts. The first four build the mosaic and test what it can map: the grid, the thermal "
        "pair, the landforms, the classification. The fifth answers the question about Athabasca Valles. The sixth, "
        "on the card, is a main reason the project was done: what it leaves that exists nowhere else, and what each "
        "piece is good for. Backup slides for questions follow the bibliography.",
    "Part: Backup slides":
        "The appendix: backup slides, shown only if a question needs them.",
    "Backup slides: contents":
        "The backup slides by number, to jump to one during questions.",
    "The question and the goals":
        "The project starts from one contested landform. Athabasca Valles was read as a flood channel, then as a "
        "channel draped by lava. The question is whether a co-registered visible and thermal-infrared mosaic can "
        "tell lava, water and impact landforms apart on its own. Four goals follow: one grid for four datasets; the "
        "three landform families; a test of the thermal infrared; and a score for every product against something it "
        "never saw. Every number in this talk is a held-out or reference score, not agreement with training data.",
    "Athabasca Valles: lava or water?":
        "Athabasca Valles is the lava type area, and its history is the question. It was read as a water-carved "
        "outflow channel, then as a channel draped by flood lava. The outlined unit lAv is the geologic map's young "
        "volcanic unit. Can visible and thermal infrared tell lava from water here? The talk returns here at the "
        "end with the answer.",
    "Part: Building the mosaic":
        "Part one: how four datasets in three coordinate frames were put on one grid.",
    "What was built: from four sources to the results":
        "The whole project on one slide. On the left, the four sources in three coordinate frames. One grid, taken "
        "from the THEMIS night mosaic, carries all of them. From it come three products, each taking its own path to "
        "a result the talk reaches: the 7-band stack, classified with the labels into landform maps; the thermal "
        "pair, tested against references for the verdicts; and automated candidates, reviewed on CTX into GIS "
        "layers. All of it is one ArcGIS Pro project of 63 maps and 32 layouts, every product built by a script.",
    "Five layers: two wavelengths, three cell sizes":
        "Five layers from two parts of the spectrum. Viking records reflected sunlight: visible colour, not "
        "calibrated albedo. THEMIS day and night IR record emitted heat at 12.57 µm, as 8-bit display brightness. The"
        " DEM gives slope, relief and drainage. The diurnal-contrast index is day minus night: it separates materials"
        " inside one area but is not thermal inertia, because the THEMIS mosaics carry no calibration to temperature;"
        " calibrated inertia comes only from TES, at about 3 km. The squares show the cells to scale: 232, 200 and "
        "100 m.",
    "Why fuse them: three independent dimensions":
        "The case for fusing them. On the left, the correlations across Ius Chasma; on the right, what they mean. The"
        " three Viking bands are one dimension (r 0.93–0.99), day IR is a second, and night IR, nearly uncorrelated "
        "with everything else, is a third. Independent layers are what a fused stack needs.",
    "Where: the ±60° extent and the two type areas":
        "The analysis extent is ±60° latitude, the THEMIS night mosaic's coverage, 86.6% of the surface. Two type "
        "areas: Ius Chasma for fluvial and collapse forms, Athabasca Valles for flood lava. Orange marks the geologic "
        "map's volcanic units, the lava-flow reference.",
    "The mosaic at ±60°":
        "The four layers on the common grid. The sources disagree on their central meridian, so a window read at "
        "face value lands half a planet away. Every layer was placed on one grid taken from the night mosaic, so day "
        "and night IR are never resampled. ArcGIS Composite Bands failed four times on the global extent and was run "
        "on bounded extents instead.",
    "Part: The thermal pair":
        "Part two: what the THEMIS day and night mosaics can and cannot measure.",
    "Across ±60° the THEMIS mosaics carry local contrast":
        "The first warning sign. Viking red separates dusty from rocky provinces by 47.67 DN; the THEMIS bands by a "
        "fraction of one DN, because each region was stretched to the same mean and spread. The THEMIS mosaics "
        "therefore carry local contrast, and the index is never compared across the planet.",
    "Checked against calibrated thermal inertia (TES)":
        "Against calibrated TES thermal inertia, Viking colour carries the planet-wide signal (r −0.36 nightside). "
        "Night IR has the physical sign only inside 15° blocks, and weakly (|r| ≈ 0.1). Smaller blocks do not help: "
        "the signal peaks at r ≈ 0.12 in 2–5° blocks, below the 0.15–0.2 predicted. This is test T3; the chip at "
        "top right is its verdict on the board.",
    "On calibrated material labels the thermal pair adds about a point":
        "Scored directly on calibrated material labels, thermal adds about a point and passes its decision rule in 2 "
        "of 15 runs, while dropping Viking costs 8.5–26.1 points. Given map coordinates, thermal helps in none of 8 "
        "runs, so where it helped it was standing in for location. That night IR does rank THEMIS inertia within "
        "10 km is a finding of its own, near the end.",
    "Part: Landforms":
        "Part three: craters, channels and lava flows, each against an independent reference.",
    "Basins ≥ 20 km: the large craters":
        "Large craters from fill depth on the 1.6 km DEM: 5,144 closed basins ≥ 20 km in 48 seconds. 68% of the 117 "
        "IAU craters ≥ 100 km are recovered, with a median diameter error of +2.2%. A breached crater such as "
        "Oudemans cannot appear as a closed basin.",
    "Closed depressions ≥ 1 km against the Robbins database":
        "At 200 m, 465,354 closed depressions ≥ 1 km, scored against the Robbins and Hynek database. Precision rises "
        "with size, to 63.2% at 5 km and 87.4% at 20 km, far above chance. Recall stops near half, mostly from "
        "degraded rims. Above about 5 km the size-frequency curve has the catalogue's shape at about half its "
        "height; below it, detections follow DEM sharpness, so they are prompts for review, not a crater count.",
    "Channels: the Fill trap at Ius Chasma, and the drainage across ±60°":
        "Channels were routed on the DEM. At the top, the first lesson: at Ius Chasma the Fill step raised the "
        "canyon floor by up to 2,077 m into a synthetic lake, and over half the first network ran across ground that "
        "does not exist; a fill mask removes such artefacts. Below, the result across ±60°. Across ±60° there are 969,822 segments, but 89.8% lie under 2° "
        "and they meet mapped valleys no better than chance. The stream order depends on the threshold chosen, so "
        "these are the DEM's drainage paths, not a channel map.",
    "Volcanic against fluvial channels (H2, stage one)":
        "H2 predicted that volcanic channels are steeper and thermally distinct. The volcanic window's channels are "
        "shallower (1.4 against 10.2 m/km), and thermal response tells the windows apart no better than chance (AUC "
        "0.50). H2 is not supported here, nor at the two later stages on the geologic map's own rilles.",
    "Lava flows: do the infrared mosaics show margins Viking misses? (H1)":
        "H1 asked whether infrared shows lava-flow margins that visible light misses. Across 78 traced margins and 10 "
        "mapped contacts, day IR separates 19.7% of profiles against Viking red's 14.8%, but the interval for the "
        "difference includes zero on both. The margins were traced by an automated process and re-read blind by it; "
        "no analyst has checked them. The classifiers do not map lava plains either, so lava flows come from the "
        "geologic map.",
    "Part: Classification":
        "Part four: the landform maps, every one scored on labels the model never saw.",
    "How the maps are scored":
        "How to read every score in this part. On the left, the split: labels are held out by whole 15° blocks, the "
        "14 in blue, and a map is scored only there. On the right, the scores: producer's accuracy reads along a row,"
        " how much of a class the map finds; user's reads down a column, how much of a map class is right. Overall "
        "accuracy weights by area; balanced accuracy weights every class equally, so it is the harder test. Kappa "
        "corrects for chance. Resolved means the 95% interval of a difference excludes zero. Each run had its "
        "decision rule written before it was scored.",
    "The four-class landform map at ±60°":
        "The first landform map: an SVM on 512 hand-drawn polygons in four classes, split by whole 15° blocks. "
        "Held out, its balanced accuracy is 66.7% and its overall accuracy 73.8%. A plain baseline beats it overall: give each pixel its "
        "nearest training polygon's class and the score is 83.2%. Normal Ground and Crater are reliable; lava tube "
        "is not.",
    "Does thermal infrared improve the classification? (T1)":
        "T1, the thermal question for classification. Leaving out the thermal bands costs 1.36 points at 200 m and "
        "1.97 at 400 m, both resolved, and a second implementation finds +1.3; by balanced accuracy the gain "
        "disappears, 63.1% against 63.4%. Thermal helps craters and hills and "
        "hurts lava tube. For the seven-class U-Net, training without thermal gives 81.2% against 87.5%, a drop not "
        "resolved by block.",
    "Mapped, the thermal bands change 14.9% of the map":
        "Mapped rather than scored, the thermal bands matter more: 14.9% of ±60° changes class without them, most "
        "of it in hills and lava tube and on the Hellas floor. Slope and relief alone give 71.1% of the map its "
        "class. A held-out score measures the labelled polygons, not the map between them.",
    "Deep learning: a box detector, then a U-Net that maps provinces":
        "Two deep-learning models on the same stack and labels. RetinaNet finds craters but never names hills or "
        "lava tube. The U-Net scores 98.9% held out, but it maps provinces rather than landforms: 'Crater' fills the "
        "ring around named craters, and elevation alone reproduces 68% of its map.",
    "Seven classes and a third label set":
        "The labels were then revised: Crater narrowed to impact craters, and three classes added, volcanic edifice, "
        "apron and fluvial channel. This is the second label set, v2. A third set, v3, multiplied the polygons. On "
        "the same 237 held-out polygons the U-Net rose to 87.6% and the SVM fell to 39.1%. The gain is in overall "
        "accuracy, not balanced accuracy, and v3 was drawn after the v2 scores were read, so it is not a fresh test.",
    "The lead maps: the U-Net":
        "The lead map. Its score was above the range predicted before the run, so a leak between training and "
        "held-out polygons was sought, and none was found. 'Crater' sits inside named craters. It still misses small "
        "edifices and lava tube. Retrained on two other sets of 14 held-out blocks it scores 86.6% and 85.4%.",
    "The lead maps: the SVM":
        "The SVM on the same labels, presented beside the U-Net although its own decision rule would have kept the "
        "earlier map. It is no better than the nearest-polygon baseline, on these blocks or on two other sets. The "
        "two lead maps agree on 47.5% of ±60°, mostly the plains.",
    "Why the SVM falls short: it sees one pixel, not where the pixel lies":
        "Why the SVM falls short. A plain baseline, each pixel given its nearest training polygon's class, beats it. "
        "So position matters more than the bands. Give a stand-in SVM its surroundings, windows out to 51 km and then "
        "map coordinates, and it climbs from 39.2% to 69.2%. The U-Net sees its surroundings from the start and still "
        "leads by 26.2 points: these classes are defined by where they lie, not by one pixel's colour or heat.",
    "A probability sample, on automated labels":
        "Polygons sit where a class is clear, so a probability sample was drawn: 25 random points per class. "
        "Labelled blind, the lead U-Net scores 49.6%, far below its 87.6% on polygons; the SVM scores about the same "
        "either way. The labelling was automated and failed its own check, so these numbers are indicative, not "
        "final.",
    "Part: The answer":
        "Part five: back to the question, then the verdicts, the limits and what comes next.",
    "Back to Athabasca Valles: what told the lava apart":
        "Back at Athabasca Valles. The thermal pair did not tell the lava apart: the index is uncorrelated with "
        "calibrated inertia here. No band finds the lava contacts much above chance. What does mark the lava is the "
        "crater catalogue's density, lowest on the lava unit, though the automated detector reverses that order, and "
        "the channels' form, shallow on the lava. So, for these 8-bit, region-stretched mosaics, the "
        "answer is no; calibrated thermal data is the next test.",
    "Original work: five products, and who each is for":
        "What the project leaves that is not available anywhere else, and who each piece is for. The co-registered "
        "stack saves anyone working over ±60° the co-registration, which failed four times here on the global extent."
        " The labels are a ready training and test set for landform classifiers, split by whole blocks. The scored "
        "candidates are a measured baseline for DEM-only detection. The Athabasca margins are a start on mapping the "
        "flood lava finely, though no analyst has checked them. And the models and scripts rebuild everything, a "
        "template for a course. Each tile names who it serves and where it is released. The source mosaics and standard derivatives such as slope"
        " are not original and are not claimed.",
    "Part: What the project leaves":
        "Part six, and a main reason the project was done: what it leaves behind that exists nowhere else, and what "
        "each piece is good for.",
    "The co-registered stack: the traps solved once":
        "The first original product, and the one that took longest. The four mosaics come in three coordinate "
        "frames; read at face value they put a window half a planet away. Here they sit on one grid, the thermal "
        "pair untouched, the DEM on its native cell. On the way, the DEM's last column at 180° turned out to be bad "
        "and was patched, and everything along it redone. Anyone working over ±60° can start from the stack instead "
        "of solving these again. Shown are two of its seven bands, slope and local relief.",
    "Where to trust the lead maps: block scores, and where they agree":
        "A map is only as useful as knowing where it is right. At the top, each held-out block coloured by the "
        "U-Net's accuracy inside it: it holds across most, its weakest a northern block at 60–75°E and the Tharsis "
        "block; the SVM is reliable in only three. Below, where the two lead maps agree, 47.5% of the planet, "
        "mostly the plains. Trust the green blocks, and a boundary where both maps agree, since there it does not "
        "depend on the method.",
    "A finding: night IR ranks calibrated inertia within 10 km":
        "One finding has a positive side. Next to the USGS calibrated inertia mosaic, the night band ranks inertia "
        "well inside small tiles, about 10 km, at both type areas. Across a whole window it does less well, and the "
        "picture suggests why: the calibrated mosaic is built from strips offset from each other, and the night "
        "mosaic is stretched by region. That is an inference from the picture, not a measurement. So the night "
        "mosaic is usable as a local material contrast, not a regional one.",
    "A finding: terrain decides most of the landform map":
        "The second finding with a picture. Retrain the same classifier without each band set and map where its "
        "classes change. Without the thermal bands 17.1% of the planet changes; with slope and relief alone 28.9%, "
        "so terrain gives the map 71.1% of its classes. Yet the held-out scores barely move. The lesson for anyone "
        "testing a band's value: a held-out score is not enough, map the change.",
    "The training labels: a ready test set for landform classifiers":
        "The labels are the most reusable product. They grew in three sets: 512 polygons drawn by hand, 971 after "
        "review with seven classes, and 11,921 placed by written rules. They come with the block split, so anyone "
        "can train a landform classifier on the global mosaics and test it fairly, on blocks it never saw. The "
        "limit: the third set is made by rule from the second, and the classes describe terrain.",
    "Benchmarks for DEM-only crater and channel detection":
        "Two benchmarks. On the left, the detector's closed depressions against the Robbins catalogue: below about "
        "5 km the patterns do not match, above it the detector finds about half the craters, at 63.2% precision. "
        "On the right, the routed drainage against the mapped valleys: almost no overlap, except in the southern "
        "highlands. Every candidate is released, so a new method can be scored on exactly the same terms.",
    "The review layers: what was accepted at Ius and Athabasca":
        "The automated candidates at the two type areas were reviewed one by one: 3,791 of 9,287, each accepted or "
        "rejected. Precision is about half for the best channel sets and one in ten for depressions. What was "
        "accepted became GIS layers: 202 channels, 381 crater rims, and at Athabasca 86 lava margins traced on CTX, "
        "graded by confidence. The geologic map draws that lava at 1:20 million, so the margins are the start of a "
        "finer lava map. They were traced and re-read by an automated process; no analyst has checked them, and that "
        "check is the first next step.",
    "Get it, read it, check it":
        "How to get it and how to check it. The QR code opens the repository; the rasters are in the GitHub releases,"
        " and restore.py downloads, rejoins and checks them. Any GIS reads the files. The one trap is the coordinate "
        "frame: central meridian 180°. Data are CC BY, scripts MIT. Along the bottom, the record: nothing was made by"
        " hand; 274 scripts make every raster, map and chart, the paper and this deck. Every result sits in a "
        "numbered section of the knowledge base, every test's prediction was written before it ran, a script checks "
        "every number in the paper and the deck against the record, and the releases carry checksums. Anyone can "
        "check any number in this talk.",
    "The hypotheses and tests: the verdicts":
        "The verdicts at a glance, each with the number behind it. H1, H2 and H3 are not supported; H4 is supported, "
        "largely through topography. Thermal improves the classification a little, in overall accuracy only. The "
        "THEMIS pair tracks calibrated inertia weakly and locally.",
    "The prospectus's six questions, answered":
        "The prospectus also asked six narrower questions. Five were settled on the way. Projecting the DEM first matters: on its degree grid, slope came out in percent rise. Composite Bands completes once the frames agree and the extent is bounded. The mosaics' stretch region by region limits them more than their 8-bit depth. The night mosaic is needed: it is the band least like any other. And the DEM supports no tributary order count, because the order follows the threshold chosen. The last, image gradients at unit contacts, shows the composite a little ahead, faintly.",
    "Limits":
        "Six limits, each stated in the paper. The two that matter most: the thermal mosaics are uncalibrated, and "
        "the scores are optimistic, since the held-out blocks were used three times and polygons sit where a class is"
        " clear.",
    "Conclusions":
        "Back to the question: can the mosaic tell the three landforms apart? Impact craters, yes, and from "
        "topography: the DEM finds them above about 5 km. Fluvial channels, no: routed paths are the DEM's drainage, "
        "and gradient does not tell a channel's origin. Lava flows, no: the infrared shows no margins Viking misses, "
        "so the flows come from the geologic map. And the thermal infrared helps a little, 1.4 to 2.0 points of "
        "overall accuracy and nothing by balanced accuracy, though it changes 14.9% of the map. So, for these "
        "mosaics, the answer is no; calibrated thermal data is the next test.",
    "What next":
        "Five next steps, each under the limit it answers, the first two cheapest: continue the review, and have an "
        "analyst check the traced margins "
        "and map rilles more finely. Then correct the seven-class maps, relabel the probability sample, and bring in "
        "calibrated thermal inertia. Every map, script and model is public in the release.",
    "Questions":
        "Questions. The data, maps, models and scripts are in the GitHub releases; the link and its QR code are on "
        "the slide 'Get it, read it, check it', the sources on the two slides before this one.",
}

BIBLIOGRAPHY_SLIDES = [   # (slide title, keys of Deliverables\Final\paper\references.bib), formatted by the builder:
    # two slides since the scoring and valley-map works were added (KB §69.173)
    # split by data / everything else since KB §69.195, so the two slides are of a length
    ("Bibliography: the data and the instruments", [
        "Archinal2003", "USGS2009Viking", "Christensen2004", "Edwards2011", "Fergason2018", "Smith2001", "Jaumann2007",
        "Christensen2001", "Fergason2006", "Malin2007", "Dickson2024", "Tanaka2014", "Robbins2012", "Hynek2010",
        "Alemanno2018", "Gazetteer", "Edwards2026data"]),
    ("Bibliography: Mars science, methods and software", [
        "Putzig2007", "Ruff2002", "Burr2002", "Jaeger2007", "Jaeger2010",
        "Jenson1988", "OCallaghan1984", "Strahler1957", "Cortes1995", "Lin2017", "Ronneberger2015", "Hubert1985",
        "Cohen1960", "Congalton1991", "Brodersen2010", "Kunsch1989", "Olofsson2014", "Roberts2017",
        "ArcGISPro", "GDAL"]),
]
BIBLIOGRAPHY = [k for _, keys in BIBLIOGRAPHY_SLIDES for k in keys]

ABBREVIATIONS = {   # slide title -> the abbreviations first shown on it, set in the footer band (KB §69.174)
    "The question and the goals":
        "THEMIS: Thermal Emission Imaging System · TES: Thermal Emission Spectrometer · HRSC/MOLA: High Resolution "
        "Stereo Camera, Mars Orbiter Laser Altimeter",
    "What was built: from four sources to the results":
        "SVM: support vector machine · U-Net: a convolutional neural network that classifies every pixel",
    "Five layers: two wavelengths, three cell sizes":
        "MDIM: Mars Digital Image Model · DEM: digital elevation model · IR: infrared",
    "Across ±60° the THEMIS mosaics carry local contrast":
        "DN: digital number, the mosaics' 8-bit brightness",
    "Basins ≥ 20 km: the large craters":
        "IAU: International Astronomical Union, whose gazetteer names the craters",
    "Volcanic against fluvial channels (H2, stage one)":
        "AUC: area under the ROC curve; 0.5 is chance, 1 a perfect separation",
    "Lava flows: do the infrared mosaics show margins Viking misses? (H1)":
        "CTX: Context Camera, Mars Reconnaissance Orbiter · lAv: the geologic map's Late Amazonian volcanic unit",
    "Seven classes and a third label set":
        "Macro F1: the mean over classes of F1, the harmonic mean of producer's and user's accuracy",
    "The hypotheses and tests: the verdicts":
        "ARI: adjusted Rand index, agreement of two clusterings (0 chance, 1 identical)",
}
