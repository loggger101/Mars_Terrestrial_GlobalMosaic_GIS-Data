# -*- coding: utf-8 -*-
r"""Navy-ground copies of the final deck's charts and layouts (D24, the author's yes of 2026-11-03; KB §69.65)
-> final_img\dark\.

The final deck is drawn in the interim's mars_theme since D24, so its figures need the navy-ground copies the
interim's have (make_interim_dark.py, KB §69.13). This reuses that script's recolouring unchanged, pointed at
final_img\dark\: each chart script runs with matplotlib's savefig wrapped, and each layout the final deck shows
(final.FIGURES, exported to final_img\ by make_final_figs.py) has its white page turned navy. The white originals,
which the paper and the README use, are never overwritten.

    "<ArcGIS Pro Python>" make_final_dark.py     (make_fig_channels.py reads a raster with GDAL)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_interim_dark as D                                     # noqa: E402  (its __main__ does not run)

D.OUT = os.path.join(HERE, "final_img", "dark")
D.CHARTS = ["make_fig_final.py", "make_fig_t5_traced.py", "make_fig_baselines.py", "make_fig_checks.py", "make_fig_tes.py", "make_fig_t8.py",
            "make_fig_t1_pro.py", "make_fig_tests567.py", "make_fig_global60.py", "make_fig_channels.py",
            "make_fig_crater_sfd.py", "make_fig_t4.py",   # the size-frequency slide (KB 69.112)
            "make_fig_material.py"]                       # the two material-label slides (KB 69.143, 69.154)


def layouts():
    import final
    names = [r for f in final.FIGURES for k, r in f.get("images", []) if k == "layout"]
    for name in names:
        for suffix, legend in (("", False), ("__map", False), ("__legend", True)):
            p = os.path.join(HERE, "final_img", name + suffix + ".png")
            if os.path.exists(p):
                D.layout(p, legend)


# Charts whose navy copy reads worse than the white original, so the deck shows them white (KB §69.127, §69.154):
# the recolouring turns maps_on_units' cell numbers light, and on its pale cells they vanish. (map_agreement_v3's
# script is not in CHARTS at all, for its legend, KB §69.127.)
KEEP_WHITE = ["maps_on_units.png"]

# Layouts the deck shows as files rather than by layout name, or cut from the full sheets in Mars Project\Global60\
# layouts (KB §69.171), given navy copies the same way. Checked one by one: each legend still matches its map. Left
# white on purpose, as their navy copy would mislead: 21 and 22 (the "under 5 %" swatch turns navy while the map's
# cells stay white), map_agreement_v3 ("the maps differ" likewise, KB §69.127) and pipeline (two box titles lose
# their ink).
SHEETS = os.path.join(HERE, "..", "..", "Mars Project", "Global60", "layouts")
EXTRA = [(os.path.join(HERE, "final_img", n), legend) for n, legend in
         (("11_global60_depressions.png", False), ("11_global60_depressions__map.png", False),
          ("11_global60_depressions__legend.png", True), ("14_validation.png", False),
          ("19_channels_vs_valleys.png", False), ("20_labels_v3.png", False))] + \
        [(os.path.join(SHEETS, n), False) for n in ("23_terrain_bands.png", "24_themis_inertia.png",
                                                    "25_block_scores.png")]


def extra():
    for p, legend in EXTRA:
        if os.path.exists(p):
            D.layout(p, legend)
    # Layout 11 whole keeps its legend's white box (the box is enclosed, so not page): rebuilt from its navy map and
    # navy legend side by side, the legend centred beside the map (KB §69.171)
    from PIL import Image
    m = Image.open(os.path.join(D.OUT, "11_global60_depressions__map.png")).convert("RGB")
    lg = Image.open(os.path.join(D.OUT, "11_global60_depressions__legend.png")).convert("RGB")
    k = 0.5 * m.height / lg.height                               # the legend half the map's height
    lg = lg.resize((int(lg.width * k), int(lg.height * k)), Image.LANCZOS)
    ground = tuple(int(round(255 * c)) for c in D.GROUND)
    out = Image.new("RGB", (m.width + 40 + lg.width, m.height), ground)
    out.paste(m, (0, 0))
    out.paste(lg, (m.width + 40, (m.height - lg.height) // 2))
    out.save(os.path.join(D.OUT, "11_global60_depressions.png"), optimize=True)
    print("  dark final_img\\dark\\11_global60_depressions.png (map and legend)")


if __name__ == "__main__":
    os.makedirs(D.OUT, exist_ok=True)
    D.charts()
    for n in KEEP_WHITE:
        p = os.path.join(D.OUT, n)
        if os.path.exists(p):
            os.remove(p)                                       # a copy this run wrote; dark/ is not tracked
            print("  kept white (no navy copy):", n)
    layouts()
    extra()
