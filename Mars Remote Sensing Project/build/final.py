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

AUTHOR = "Logan M Edwards"                                     # the public name, as the sheets' footers (KB §63)
COURSE_NAME = "OCN 4704 Remote Sensing, Fall 2026"             # as the Deliverables README gives it
STATUS_DATE = "12 November 2026"                              # the content's cut, before the 22 Nov freeze
TALK_DATE = "8 December 2026"                                  # the final's date (NEXT-STEPS.md)
FREEZE_DATE = "22 November 2026"

QUESTION = (
    "Athabasca Valles was read as a water-carved outflow channel for decades, then reinterpreted as flood lava. "
    "Can a co-registered visible and thermal-infrared mosaic tell lava, water and impact landforms apart, "
    "and how far does the thermal infrared carry the answer?")                               # §14.4

GOALS = [
    "One co-registered stack: Viking visible colour, THEMIS day and night infrared and HRSC/MOLA topography "
    "on a single grid over ±60° (86.6% of the surface)",
    "Map the three landform families from it: lava flows, fluvial channels, impact craters",
    "Test whether thermal infrared separates surfaces that visible light cannot",
    "Score every product against something it never saw: held-out labels, the Robbins crater database, "
    "the USGS geologic map, calibrated TES thermal inertia",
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
    ("Q6", "Image gradients show unit contacts beyond one source",
     "Faintly: AUC 0.545 for the composite against 0.531–0.538 for single bands, +0.007 resolved", "§69.132"),
]

SCORING = [   # (term, definition): the classification part's vocabulary, one card each (KB §69.162)
    ("Held-out blocks",
     "Labels are split by whole 15° blocks. A map is scored only in blocks it never trained in, so a neighbouring "
     "training polygon cannot give the answer away."),
    ("Overall and balanced accuracy",
     "Overall: the share of held-out area classed correctly. Balanced: the mean of the per-class recalls, so a rare "
     "class counts as much as Normal Ground."),
    ("Kappa (κ)",
     "Agreement beyond what chance would give: 0 is chance, 1 is perfect."),
    ("Producer's and user's accuracy",
     "Producer's: the share of a class's held-out area that the map finds. User's: the share of the map's class "
     "that is correct."),
    ("Resolved",
     "A difference whose 95% bootstrap interval, over polygons or over whole blocks, excludes zero."),
    ("Decision rules",
     "Each run had its predictions and a keep-or-reject rule written before it was scored; a result kept against its "
     "rule is reported as such."),
]

# ------------------------------------------------------------------ figures, in talk order
# images: ("layout", <layout name in the .aprx>, exported to final_img\ by make_final_figs.py)
#      or ("file", <path under build\>)
# section: a divider slide before this entry; group: a part with no divider; special: a text or table slide of
# build_final_deck.py instead of a figure; side_h (pt): a wide figure drawn left at this height, its takeaways right;
# map_h (pt): a lower cap on a wide figure; whole: a light-ground export placed as it is
FIGURES = [
    dict(group="The question", special="question"),
    dict(title="Athabasca Valles: lava or water?",
         images=[("layout", "15_athabasca_type_area")], side_h=330,
         points=["Read as a water-carved outflow channel (Burr et al. 2002), then as a channel draped by flood lava "
                 "(Jaeger et al. 2007)",
                 "150–162°E, 4–14°N: the geologic map's unit lAv, Late Amazonian volcanic (outlined)",
                 "The youngest surface here: 1,122 catalogued craters per million km² on lAv, 1,760 and 2,183 on the "
                 "older units",
                 "Viking colour tracks calibrated inertia here (r −0.55); the diurnal-contrast index does not"],
         source="§14.4, §42, §63"),
    dict(section=("Building the mosaic", "Four datasets, three coordinate frames, one grid"),
         title="What was built: from four sources to the results",
         images=[("file", r"final_img\pipeline.png")],
         points=["Four datasets in three coordinate frames, placed once on one ±60° grid taken from the night mosaic "
                 "(100 m and 200 m)",
                 "From the grid: terrain derivatives, a 7-band stack, the diurnal-contrast index and automated "
                 "candidates for channels, craters and basins",
                 "SVM and U-Net classifiers on three label sets, each scored on whole 15° blocks it never trained on",
                 "One ArcGIS Pro project of 63 maps and 32 layouts, every product built by a script"],
         source="§28, §31.2, §38, §69.150, §69.152, §69.155"),
    dict(special="bands"),
    dict(special="correlation"),
    dict(title="Where: the ±60° extent and the two type areas",
         images=[("layout", "10_global60_locator")],
         points=["±60° latitude: the THEMIS night mosaic's coverage, 86.6% of the surface",
                 "Ius Chasma (canyon and tributaries) and Athabasca Valles (flood lava)",
                 "Orange: the geologic map's volcanic units, the lava-flow reference"],
         source="§14.3, §16, §44"),
    dict(title="The mosaic at ±60°",
         images=[("layout", "08_global60_mosaic")],
         points=["THEMIS is centred on 180°, Viking on 0°, the DEM in geographic degrees: read at face value, a window "
                 "lands half a planet away",
                 "One grid taken from the night mosaic: day and night IR are never resampled; the DEM is aligned to "
                 "it within 10 µm",
                 "ArcGIS Composite Bands failed four times on the global extent; on bounded extents it took 8.8 s"],
         source="§4, §8, §18, §28.1, §28.2"),
    dict(section=("The thermal pair", "What it can and cannot do"),
         title="Across ±60° the THEMIS mosaics carry local contrast",
         images=[("file", r"pres1_img\global60_thermal.png")],
         points=["Viking red separates dusty from rocky provinces by 47.67 DN; THEMIS day and night by −0.19 and +0.02",
                 "Every province repeats the mosaic-wide mean and spread: the mosaics were stretched region by region",
                 "The diurnal-contrast index is therefore local contrast, not thermal inertia, and is never compared "
                 "across the planet"],
         source="§24.1, §28.10"),
    dict(title="Checked against calibrated thermal inertia (TES)",
         images=[("file", r"interim_img\tes_check.png")],
         points=["Viking colour tracks TES inertia across the planet (r −0.31 dayside, −0.36 nightside)",
                 "Night IR and the index: a weak signal inside 15° blocks only (|r| ≈ 0.1); day IR none",
                 "Smaller blocks do not uncover more (T3): night IR peaks at r ≈ 0.12 in 2–5° blocks; 0.15–0.2 was predicted",
                 "The material signal at 3 km is in Viking colour, not calibrated albedo"],
         source="§41, §42.4, §43.1, §69.29, §69.30"),
    dict(title="On calibrated material labels the thermal pair adds about a point",
         images=[("file", r"final_img\material_thermal_gain_deck.png")], side_h=350,
         points=["On TES inertia classes, thermophysical units and dust cover, thermal adds 0.26–1.85 points and passes "
                 "its decision rule in 2 of 15 runs; dropping Viking costs 8.5–26.1 points",
                 "Given map coordinates, thermal helps in none of 8 runs: where it helped, it was standing in for location",
                 "Night IR ranks 100 m THEMIS inertia within 10 km tiles (ρ +0.603 Ius, +0.509 Athabasca), less "
                 "closely across a whole window (+0.442, +0.185)"],
         source="§69.133–§69.136, §69.138, §69.139, §69.142, §69.144"),
    dict(section=("Landforms", "Craters, channels, lava flows"),
         title="Basins ≥ 20 km: the large craters",
         images=[("layout", "07_global60_basins")], map_h=230,
         points=["5,144 closed basins ≥ 20 km from fill depth, computed in 48 s at 1.6 km",
                 "68% of 117 IAU craters ≥ 100 km recovered; median diameter error +2.2%",
                 "Breached craters cannot appear as closed basins (Oudemans is the type case)"],
         source="§26.3, §28.11"),
    dict(title="Closed depressions ≥ 1 km against the Robbins database",
         images=[("file", r"final_img\depressions_vs_robbins.png"), ("file", r"final_img\crater_sfd.png")], stack=520,
         points=["465,354 closed depressions ≥ 1 km from an 11-hour pass at 200 m",
                 "Top: precision 15.3% at ≥ 1 km, 63.2% at ≥ 5 km, 87.4% at ≥ 20 km (chance under 14%); recall 52.4% "
                 "at ≥ 5 km, from 83.1% on the freshest rims to 38.4% on the most degraded",
                 "Bottom: above ~5 km the detector's size-frequency curve has the catalogue's shape at about half its "
                 "height (0.52–0.60 of it from 8 to 128 km)",
                 "Below ~5 km detections follow the DEM's sharpness (r −0.11 with Robbins): prompts for review, not an inventory"],
         source="§53.4, §53.6, §54.4, §69.35, §69.45"),
    dict(title="Channels: the Fill trap at Ius Chasma, and the drainage across ±60°",
         images=[("file", r"interim_img\ius_channel_candidates.png"), ("layout", "12_global60_channels")],
         crop=[(0, 760, 1449, 1426), None], stack=480,
         points=["Top: Fill raised the Ius canyon floor by up to 2,077 m into a synthetic lake, and 56.1% of the first "
                 "network ran across it; a fill mask removes such artefacts (60.5% of stream cells across ±60°)",
                 "Bottom: 969,822 routed segments, 89.8% under 2°; order ≥ 3 meets mapped valleys no better than chance",
                 "The highest stream order falls from 5 to 2 as the area threshold runs from 1 to 500 km²: a setting, "
                 "not a measurement"],
         source="§25.1, §25.2, §47.4, §53.6, §54.4, §69.50"),
    dict(title="Volcanic against fluvial channels (H2, stage one)",
         images=[("file", r"interim_img\t4_channels.png")],
         points=["Each window stands in for an origin: 2,588 candidates at Ius Chasma (fluvial), 3,272 at Athabasca "
                 "Valles (volcanic)",
                 "The volcanic window's channels are shallower, not steeper: median 1.4 against 10.2 m/km",
                 "Thermal response tells the windows apart no better than chance (AUC 0.50; gradient 0.81)"],
         source="§51.1"),
    dict(title="Lava flows: do the infrared mosaics show margins Viking misses? (H1)",
         images=[("file", r"final_img\t5_traced.png")], map_h=300,
         points=["Profiles across 78 margins traced on CTX (633) and 10 mapped lAv contacts (905), scored against random "
                 "lines (chance 10%): day IR 19.7%, Viking red 14.8%; the difference's interval includes zero for both",
                 "The 86 margins (1,476 km) were traced by an automated process; read again blind, it kept 56 of 85 (+3.3 points)",
                 "Nor do the landform classes find lava plains: 76% of them come out Normal Ground, so lava flows are "
                 "taken from the geologic map"],
         source="§43.2, §43.3, §47.2, §57.1, §69.52, §69.105"),
    dict(section=("Classification", "Scored on labels the model never saw"), special="scoring"),
    dict(title="The four-class landform map at ±60°",
         images=[("layout", "04_global60_landforms")],
         points=["SVM on 512 hand-drawn polygons, split by whole 15° blocks: 329 train, 183 held out",
                 "200 m, 11 × 11 majority filter: balanced accuracy 66.7% held out; 73.8%, κ 0.58 overall",
                 "Geography alone (each pixel takes its nearest training polygon's class): 61.3% balanced, 83.2% "
                 "overall; a 51 km filter lifts the SVM only to 82.1%",
                 "Normal Ground and Crater are reliable; lava tube is not (user's accuracy 2%)"],
         source="§31.3, §55.3, §57, §69.35, §69.50"),
    dict(title="Does thermal infrared improve the classification? (T1)",
         images=[("file", r"interim_img\t1_pro.png")],
         points=["Thermal adds +1.36 points at 200 m and +1.97 at 400 m, both intervals above 0 (a second "
                 "implementation: +1.3)",
                 "By balanced accuracy the gain is gone: 63.1% with the thermal bands, 63.4% without (200 m)",
                 "It helps craters and hills and hurts lava tube; terrain alone ties the score but makes a poor crater map",
                 "The seven-class U-Net retrained without thermal: 81.2% against 87.5%, a drop not resolved by block"],
         source="§40.1, §56, §56.1, §69.86, §69.106"),
    dict(title="Mapped, the thermal bands change 14.9% of the map",
         images=[("file", r"final_img\21_thermal_change.png")],
         points=["Rerun without the two THEMIS bands, the four-class SVM changes class on 14.9% of ±60°, against 1.4 "
                 "points of held-out accuracy",
                 "Hills (44.4%) and lava tube (24.6%) change most; the Hellas window 22.7%, half of it between Crater "
                 "and lava tube",
                 "Slope and relief alone give 71.1% of the map its all-band class: a held-out score measures the "
                 "polygons, not the map between them"],
         source="§69.148, §69.149, §69.151"),
    dict(title="Deep learning: a box detector, then a U-Net that maps provinces",
         images=[("layout", "17_x5c_unet_provinces")], map_left=True, points_h=190,
         points=["A RetinaNet box detector first: 41.9% of held-out Crater polygons found and 87.6% of its boxes right; "
                 "hills and lava tube never named",
                 "A U-Net pixel classifier on the same stack and labels across ±60°; a second pass offset by 128 px "
                 "removes its tile seams",
                 "Held out 98.9%, κ 0.980; lava tube user's accuracy 77.1% (SVM 2.4%)",
                 "It maps provinces, not features: 'Crater' covers 82.6% of the ring around named craters"],
         source="§66.1, §66.2, §66.5, §66.6–66.9"),
    dict(title="Seven classes and a third label set",
         images=[("file", r"final_img\svm_vs_unet_v3.png")], map_h=250,
         points=["Crater narrowed to impact craters; volcanic edifice, apron and fluvial channel added: 971 reviewed "
                 "labels (the second set, v2)",
                 "The third set (v3): 10,269 training and 1,652 held-out polygons in the same 14 blocks, drawn after the "
                 "v2 scores were read, so not a fresh test",
                 "On the 237 v2 held-out polygons: U-Net 87.6%, κ 0.844 (v2: 69.0%); SVM 39.1%, κ 0.288 (v2: 42.5%)",
                 "The gain is in overall accuracy and macro F1, not balanced accuracy; the U-Net's balanced lead is "
                 "resolved by block on the 237 polygons, not on the 1,652"],
         source="§69.8, §69.24–69.26, §69.34, §69.49, §69.57, §69.76, §69.77, §69.81"),
    dict(title="The lead maps: the U-Net",
         images=[("layout", "17c_unet_v3_provinces")], map_left=True, points_h=215,
         points=["Above the 60–78% predicted before the run, so a leak was sought: none found",
                 "'Crater' covers 93.5% inside 469 named craters, 53.0% of the ring around them",
                 "Weak on small named edifices (none of 10) and lava tube (user's accuracy 8.0%)",
                 "Retrained with extra edifice samples: 88.5%, but Crater halved, so kept as a test",
                 "On two other sets of 14 held-out blocks: 86.6% and 85.4%"],
         source="§69.80, §69.81, §69.82, §69.84, §69.96, §69.105, §69.125, §69.126"),
    dict(title="The lead maps: the SVM, kept against its rule",
         images=[("layout", "04c_global60_landforms_v3")], map_h=262,
         points=["Its decision rule would have kept the v2 map: Crater falls from 40.0% to 18.2% producer's accuracy, "
                 "and fluvial channel covers 31.9% of ±60°",
                 "No better than the nearest training polygon, nor on two other sets of 14 blocks (37.9%, 45.6%)",
                 "Presented beside the U-Net all the same: the two lead maps agree on 47.5% of ±60°, mostly the plains"],
         source="§69.46, §69.81, §69.82, §69.84, §69.96"),
    dict(title="Why the SVM falls short: it sees one pixel, not where the pixel lies",
         images=[("file", r"final_img\svm_windows.png")], map_h=286,
         points=["Each pixel's nearest training polygon scores 83.2% on four classes, above the SVM's 73.8%; elevation "
                 "and latitude alone score 62.5%",
                 "Given its surroundings, a stand-in SVM rises from 39.2% to 62.0% (windows to 51 km) and 69.2% with map "
                 "coordinates (a 15,000-point subset)",
                 "The U-Net, which sees its surroundings, still leads by 26.2 points: the classes are defined by where "
                 "they lie"],
         source="§69.35, §69.50, §69.95, §69.97, §69.98, §69.100"),
    dict(title="A probability sample, on automated labels",
         images=[("file", r"final_img\r2_vs_polygons.png")],
         points=["25 random points per class of the seven-class SVM map, labelled blind on CTX and shaded relief; 142 "
                 "of the 175 decided",
                 "Lead U-Net 49.6% against 21.7% for the v2 U-Net (interval +17.5 to +38.4); SVM 40.2% against 39.9%",
                 "The automated labelling failed its own check (66.7% on 27 hidden points; the bar was 70%) and called "
                 "79.8% of the ground Normal Ground",
                 "Away from Normal Ground the U-Net leads the SVM by 34.4 points (interval +5.1 to +63.7)"],
         source="§69.53, §69.55, §69.77, §69.81"),
    dict(section=("The answer", "Lava or water at Athabasca Valles? The verdicts, the limits, what next"),
         title="Back to Athabasca Valles: what told the lava apart",
         images=[("layout", "15_athabasca_type_area")], side_h=330,
         points=["Not the thermal pair: the index against calibrated inertia is r −0.01 here, Viking colour −0.64",
                 "Not the bands at the contacts: none finds the unit's contacts or the traced margins much above "
                 "chance (day IR 19.7%, Viking red 14.8%, chance 10%)",
                 "The crater catalogue does: 1,122 per million km² on lAv, the lowest in the window; the automated "
                 "detector reverses the order",
                 "And form: the channels are shallow (median 1.4 m/km against 10.2 at Ius Chasma)",
                 "For these 8-bit, region-stretched mosaics the answer is no; calibrated thermal data is the test the "
                 "question deserves"],
         source="§42.2, §42.4, §47.2, §51.1, §69.52, §69.121"),
]

# ------------------------------------------------------------------ what the project adds: its original work and
# findings (KB §69.163, §69.164); the same, at length and with links, is docs/contributions.md in the repository
ORIGINAL_WORK = [   # (product, why it exists only here, what it is useful for, its limit, where it is, KB) (KB §69.164)
    ("Co-registered ±60° stack",
     "The four mosaics are published separately in three coordinate frames; here they share one grid, the "
     "day–night pair never resampled",
     "Any multi-band analysis over ±60° without redoing the co-registration, which failed four times on the global "
     "extent",
     "THEMIS bands are 8-bit and stretched by region: contrast, not inertia",
     "release derivatives-2026-11-11", "§16, §18, §28"),
    ("Landform training labels",
     "11,921 seven-class polygons over ±60° (with 971 reviewed and 512 hand-drawn), split by whole 15° blocks",
     "Training and fairly testing landform classifiers on the global mosaics, with the block split ready",
     "The third set is placed by rule from the second; the classes describe terrain, not material",
     "repository, exports/", "§69.8, §69.56, §69.150"),
    ("Scored crater and drainage candidates",
     "465,354 closed depressions and 969,822 routed segments, each scored against the Robbins database or the "
     "mapped valleys",
     "A measured baseline that DEM-only crater or channel detection must beat",
     "Prompts, not inventories: below ~5 km most depressions are not craters",
     "release data-2026-11-12", "§53.4, §53.6, §69.50"),
    ("Athabasca and Ius review layers",
     "86 lava-flow margins traced on CTX at Athabasca Valles (1,476 km); 202 channels and 381 crater rims accepted "
     "in review",
     "Starting geometry for mapping the Athabasca flood lava more finely than the 1:20 M geologic map",
     "The margins were traced and re-read by an automated process; no analyst has checked them",
     "repository, exports/", "§69.52, §69.105, §69.152"),
    ("Trained models and the scripts",
     "Fourteen deep-learning models and the scripts that rebuild every product from the public sources",
     "Pre-trained starting points, and a tested recipe for the three-frame and 180° problems",
     "The lead U-Net: 49.6% on random points, 87.6% on polygons",
     "release data-2026-11-12; build/", "§54, §69.81, §69.130"),
]

NOT_ORIGINAL = ("Not original: the four source mosaics, the reference data (Robbins, the geologic map, TES) and "
                "standard derivatives such as slope and hillshade, which any GIS makes from the public DEM.")

ORIGINAL_FINDINGS = [   # (head, text); the (§…) go to the speaker notes
    ("Do not read the THEMIS mosaics as inertia",
     "Every region is stretched to the same mean and spread: dusty and rocky provinces differ by 47.67 DN in Viking "
     "red and by less than one DN in either THEMIS mosaic (§24.1, §28.10)."),
    ("Viking colour tracks calibrated inertia",
     "Across ±60° Viking red gives r −0.36 against TES thermal inertia; the THEMIS night mosaic only |r| ≈ 0.1, and "
     "only inside 15° blocks (§43.1)."),
    ("A benchmark for DEM-only crater detection",
     "Closed depressions ≥ 5 km: 63.2% precision and 52.4% recall against Robbins; recall 83.1% on fresh rims, 38.4% "
     "on degraded ones (§53.4, §69.45)."),
    ("DEM drainage does not find valley networks",
     "89.8% of 969,822 routed segments lie under 2°; 2.8% of the larger ones' length meets a mapped valley, less than "
     "a rotated valley map's 3.3% (§53.6, §69.50)."),
    ("Landform maps need spatial baselines",
     "Each pixel's nearest training polygon scores 83.2%, above the per-pixel SVM's 73.8%; slope and relief alone "
     "give 71.1% of the map its class (§69.35, §69.149)."),
    ("Polygon scores overstate a map",
     "The lead U-Net scores 87.6% on held-out polygons but 49.6% on random points, though those points' automated "
     "labels failed their own check (§69.53, §69.55, §69.81)."),
]

ORIGINAL_PART = ("What the project leaves", "Original data and findings: what exists only here, and what each is good for")

LAYOUTS = r"..\..\Mars Project\Global60\layouts" + "\\"      # the full layout sheets, cut to their map frames

ORIGINAL_SLIDES = [   # the original products shown, after the overview table; figure_slide's keys, crop in source pixels
    dict(title="The co-registered stack: the traps solved once",
         images=[("file", LAYOUTS + "23_terrain_bands.png")], crop=[(60, 212, 1575, 500)],
         points=["Shown: slope and local relief over ±60° at 200 m, two of the stack's seven bands, from the same grid "
                 "as the Viking and THEMIS bands",
                 "Three frames reconciled: THEMIS on a 180° meridian, Viking on 0°, the DEM in geographic degrees, all "
                 "placed on one grid taken from the night mosaic",
                 "Day and night IR never resampled; the DEM lands on its native 200 m to within 10 µm",
                 "The DEM's bad last column at 180° found and patched (no data in 24,335 of 35,565 rows), and every "
                 "product redone along it",
                 "ArcGIS Composite Bands failed four times on the global extent; on bounded extents it took 8.8 s"],
         source="§18, §28.1, §28.2, §54, §69.150"),
    dict(title="The training labels: a ready test set for landform classifiers",
         images=[("file", r"final_img\20_labels_v3.png")], side_h=330,
         points=["Three sets: 512 hand-drawn polygons, 971 reviewed, and 11,921 placed by written rules (3.84% of ±60°, "
                 "in 192 blocks)",
                 "Split by whole 15° blocks: 10,269 training and 1,652 held out, so a test polygon never sits in a "
                 "block the model trained on",
                 "Seven classes, coded the same in every file of the repository",
                 "Limit: the third set is placed by rule from the second; the classes describe terrain, not material"],
         source="§69.8, §69.56, §69.81, §69.150"),
    dict(title="Benchmarks for DEM-only crater and channel detection",
         images=[("layout", "11_global60_depressions"), ("file", r"final_img\19_channels_vs_valleys.png")],
         points=["Left: 465,354 closed depressions per 0.5° cell (top) against 352,796 catalogued craters (bottom); at "
                 "≥ 5 km 63.2% precision and 52.4% recall, the score a new DEM-only detector has to beat",
                 "Right: routed segments of order ≥ 3 against mapped valleys: 2.8% of their length within 5 km, less "
                 "than a rotated valley map (3.3%); 18.0% at 45–60°S",
                 "Every candidate is released in a GeoPackage, so a new method can be scored the same way"],
         source="§53.4, §53.6, §69.45, §69.50, §69.147"),
    dict(title="The review layers: what was accepted at Ius and Athabasca",
         images=[("file", r"final_img\14_validation.png")], whole=True, map_h=250,
         points=["9,287 automated candidates at the two type areas, 3,791 reviewed; precision 54% and 50% for the best "
                 "channel sets, 10% and 13% for depressions",
                 "Kept as GIS layers: 202 channels, 381 crater rims, and 86 lava margins traced on CTX at Athabasca "
                 "(1,476 km)",
                 "The margins graded 12 certain, 47 probable, 27 inferred; a blind second reading kept 56 of 85; no "
                 "analyst has checked them",
                 "Useful as starting geometry for a finer map of the Athabasca flood lava than the 1:20 M geologic map"],
         source="§46, §69.33, §69.52, §69.55, §69.105, §69.147, §69.152"),
    dict(title="Where to trust the lead maps: block scores, and where they agree",
         images=[("file", LAYOUTS + "25_block_scores.png"), ("file", r"final_img\map_agreement_v3.png")],
         crop=[(60, 200, 1050, 572), (0, 840, 2000, 1440)], stack=480,
         points=["Top: the U-Net's accuracy in each of the 14 held-out 15° blocks, dark green 90% and over; its weakest "
                 "are 60–75°E, 30–45°N (67.5%) and Tharsis (73.3%, 374 polygons); the SVM reaches 60% in 3 of the 14",
                 "Bottom: where the U-Net and SVM give the same class, in that class's colour (47.5% of ±60°, mostly the "
                 "plains); grey where they differ",
                 "For a user: trust the green blocks most, and a class boundary most where both maps agree, since there "
                 "it does not depend on the method"],
         source="§69.46, §69.81, §69.150"),
]

FINDING_SLIDES = [   # findings shown with their picture, after the findings cards
    dict(title="A finding: night IR ranks calibrated inertia within 10 km",
         images=[("file", LAYOUTS + "24_themis_inertia.png")], crop=[(60, 240, 1575, 612)],
         points=["Ius Chasma: the stretched night band (left) beside the USGS calibrated THEMIS inertia mosaic at "
                 "100 m (right, Fergason et al. 2006)",
                 "Inside 10 km tiles the night band ranks inertia closely: ρ +0.603 at Ius, +0.509 at Athabasca, "
                 "positive in 97–99% of tiles",
                 "Across a whole window less so (+0.442, +0.185): the inertia mosaic's offset strips and the night "
                 "mosaic's regional stretch are a likely reason, inferred, not measured",
                 "For a user: the night mosaic can rank materials within about 10 km, never across regions"],
         source="§69.144, §69.150"),
    dict(title="A finding: terrain decides most of the landform map",
         images=[("file", LAYOUTS + "22_bandset_change.png")], crop=[(60, 190, 950, 1200)],
         points=["The four-class SVM retrained without each band set at 400 m: the share of each 0.5° cell whose class "
                 "changes, darker where more changes",
                 "Without the thermal bands 17.1% of ±60° changes class; without the visible bands 27.4%; with slope "
                 "and relief alone 28.9%",
                 "Held-out accuracy hardly separates the sets (68.5%, 74.7% and 70.8%, against 70.5% with all bands); "
                 "the maps do",
                 "For a user: a held-out score does not show what a band set decides; map the change, as here"],
         source="§56.1, §69.149"),
]

AUDIENCES = [   # (who, what they can use and for what): one card each (KB §69.167)
    ("Mars landform mappers",
     "The stack and the labels: classify ±60° without redoing the co-registration, and test on the block split."),
    ("Crater-detection researchers",
     "465,354 scored depressions with recall by rim state: a DEM-only baseline to beat, scored the same way."),
    ("Athabasca and Elysium geologists",
     "The 86 margins traced on CTX and the crater density on lAv (1,122 per million km²): a start on a finer lava map."),
    ("Thermal-infrared users",
     "Do not read the global THEMIS mosaics as inertia; the night band ranks materials within about 10 km."),
    ("Classifier evaluators",
     "A worked case of polygon scores overstating a map (87.6% against 49.6%), and of a nearest-polygon baseline "
     "beating a per-pixel SVM."),
    ("Teachers and students",
     "A complete GIS project from public data, scripted end to end with every number traced: a template for "
     "remote-sensing coursework."),
]

RECORD = [   # (head, text): what makes the record traceable, one card each (KB §69.167)
    ("274 scripts",
     "Every product is made by a script, none by hand: the rasters, the 63 maps and 32 layouts, the charts, the "
     "paper and this deck."),
    ("A knowledge base",
     "Every result in a numbered section, tagged verified or open; the paper's source cites the section beside each "
     "number."),
    ("Logs as data",
     "Every run's log and its scores kept as JSON; the charts and the paper read their numbers from them."),
    ("Predictions written first",
     "Each test's predictions and decision rule were written before it ran, and the ones that failed are reported."),
    ("Checked automatically",
     "A script checks every number in the paper and the deck against the record; on each push CI compiles the paper "
     "and checks links, syntax and sizes."),
    ("Checksummed releases",
     "Every release file has its SHA-256 checksum, and restore.py checks each one as it rebuilds the drive."),
]

USING = [   # (head, text): how to get and use the original work, one card each
    ("Get it",
     "The rasters are in four GitHub releases (data-2026-11-12, 14.0 GB, two derivatives releases and "
     "final-2026-11-29); restore.py "
     "downloads, rejoins and checks them. Labels and vectors are in the repository."),
    ("Read it",
     "GeoTIFFs and a GeoPackage: QGIS and GDAL read every file, no ArcGIS needed. Pixel value is the class code, 1–7; "
     "255 is no class."),
    ("Mind the frame",
     "Equidistant cylindrical on the Mars sphere (R = 3,396,190 m), central meridian 180°. Assume 0° and every "
     "feature lands half a planet away."),
    ("Rebuild it",
     "Every product is made by a script in build/ from the four public mosaics; the knowledge base gives each number "
     "its section."),
    ("Trust it where scored",
     "Each map carries its held-out score and its limit; per-block scores show where the lead maps hold (the U-Net's "
     "lowest block: 67.5%)."),
    ("Reuse and cite it",
     "Data under CC BY 4.0, scripts under MIT; CITATION.cff gives the citation for the release and the paper."),
]

APPENDIX = [   # backup slides after the bibliography: the slides cut from the talk on 11-28 (KB §69.161), taken
    # from the committed final.py by script with plain titles (KB §69.168); figure_slide's keys
    {'title': 'Smaller blocks do not uncover a stronger thermal signal', 'images': [('layout', '18_t3_tes_blocks')], 'points': ['Mapped at 5°: night IR has the physical sign in 97% of 1,728 blocks, the index in 93%; strongest on high-inertia southern ground', 'Night IR against TES inertia peaks within 2–5° blocks at r ≈ 0.12; 0.15–0.2 was predicted', 'Below 2° the signal falls away: a block then holds too few TES cells to test it', "Viking's correlation shrinks with the block: a regional signal, the dust provinces"], 'source': '§69.29, §69.30'},
    {'title': 'Material information in the maps and night mosaic', 'images': [('file', 'final_img\\maps_on_units.png')], 'points': ['Night IR ranks calibrated inertia within 10 km tiles: ρ +0.603 (Ius), +0.509 (Athabasca), 97–99% positive', 'Across each whole window +0.442 and +0.185; at Athabasca Viking red tracks it more closely (−0.493)', "The lead maps carry little material information: Cramér's V 0.220 (U-Net), 0.257 (SVM) with the units"], 'source': '§69.136, §69.144'},
    {'title': 'Tributary orders follow the area threshold', 'images': [('file', 'interim_img\\t7_orders.png')], 'points': ['Thresholds from 1 to 500 km² at Ius Chasma: the highest order falls from 5 to 2, about one per tenfold', 'Only 30.8–36.7% of first-order cells lie on slopes ≥ 2°; the rule set in advance asked for half', 'No threshold passes: the order count is a setting, not a measurement'], 'source': '§47.4'},
    {'title': "The landform classes against the geologic map's lava units", 'images': [('file', 'interim_img\\t8_enrichment.png')], 'points': ["'Lava tube' sits on volcano flanks and aprons (×3.30, ×4.29), not on volcanic plains (×0.84)", '76% of the volcanic plains come out Normal Ground', "Lava flows are therefore taken from the geologic map's volcanic units"], 'source': '§43.2, §43.3, §57.1'},
    dict(title="Athabasca Valles: the review layers in detail",
         images=[("file", LAYOUTS + "09_athabasca_digitising.png")], crop=[(64, 202, 1093, 1061)],
         points=["Orange: 86 lava-flow margins (1,476 km) traced on CTX, where the geologic map gives contacts at 1:20 M",
                 "Graded as drawn: 12 certain, 47 probable, 27 inferred; a blind second reading kept 56 of 85",
                 "Yellow: crater rims and blue: channels, accepted in review; cyan and magenta: candidates "
                 "(409 rock-floored channels, 1,709 depressions)"],
         source="§42.3, §69.52, §69.105, §69.152"),
    {'title': "Do the composite's classes repeat? (H3)", 'images': [('file', 'interim_img\\t6_stability.png')], 'points': ['Iso Cluster trained on the west and on the east half of Ius Chasma, compared by adjusted Rand index', 'The 4-band composite repeats at 0.40, the single inputs at 0.61 to 0.89: H3 is not supported', 'The composite gives the most coherent maps (0.85): stability is not meaning'], 'source': '§47.3'},
    {'title': 'Where each held-out class lands, by smoothing window', 'images': [('file', 'interim_img\\accuracy_200m.png')], 'points': ['Smoothing raises every score because the labelled polygons are large; the window is set by feature size (~2 km), not by score', 'Halving the cell to 200 m bought no held-out accuracy'], 'source': '§32.2, §55.3, §57'},
    {'title': 'What beats the SVM: position, not height', 'images': [('file', 'final_img\\svm_baselines.png')], 'points': ["The nearest training polygon's class scores 83.2%; elevation and latitude alone 62.5%, 3.9 points over one class everywhere", 'A 51 km majority filter lifts the four-class map to 82.1%, still below the nearest polygon', 'Seven classes: elevation and latitude 31.8%, the SVM 42.5%, the nearest polygon 45.6%; filtering leaves the SVM flat'], 'source': '§69.35, §69.50'},
    {'title': 'The RetinaNet box detector', 'images': [('layout', '16_x5_detections')], 'points': ['RetinaNet on the 7-band stack, trained on the training blocks only', 'Crater: 41.9% of held-out polygons found, 87.6% of boxes right (always Crater: 71.1%)', 'Hills and lava tube never named; retrained unfrozen for 30 epochs, Normal Ground recall fell to 4.5%'], 'source': '§66.1, §66.2, §66.5', 'map_left': True},
    {'title': 'The four-class SVM and U-Net under one scorer', 'images': [('file', 'final_img\\svm_vs_unet.png')], 'points': ['The U-Net agrees with the hand-drawn areas at province scale; the SVM separates craters from their surroundings slightly better (57 / 46% against 91 / 83%)', 'Elevation alone reproduces 68% of the U-Net map, 55% of the SVM map', 'Of the four-class maps the SVM is the landform map; the U-Net stands beside it'], 'source': '§57, §66.7, §66.8, §66.9'},
    {'title': 'The seven-class SVM on the reviewed labels (v2)', 'images': [('layout', '04b_global60_landforms_v2')], 'points': ['Crater narrowed to impact craters; volcanic edifice, apron and fluvial channel added; 971 reviewed labels (734 train, 237 held out)', "SVM 42.5%, κ 0.31 held out, against the four-class map's 35.7% on the same polygons", 'Edifice ×4.15 on edifice units, apron ×5.69 on apron units; fluvial channel over-predicted'], 'source': '§69.8, §69.24, §69.26'},
    {'title': 'The seven-class U-Net on the reviewed labels (v2)', 'images': [('layout', '17b_unet_v2_provinces')], 'points': ["Held out 69.0%, κ 0.606, against the seven-class SVM's 42.5% and the four-class U-Net's 44.1%", 'Ahead by balanced accuracy (56.9% against 41.9%), resolved by block here but not on the 1,652 v3 held-out polygons; by accuracy the lead sits on two Tharsis blocks', "Every new class above its share of the labels: user's accuracy for edifice 0.487, apron 0.798, fluvial channel 0.702", 'Volcanic edifice spreads over 40.0% of ±60°; on the four original classes 61.9% against 98.9%'], 'source': '§69.25, §69.44, §69.57', 'map_left': True, 'points_h': 262},
    {'title': 'Seven classes lead, at a measured cost', 'images': [('file', 'final_img\\svm_vs_unet_v2.png')], 'points': ["A rule set before the run would keep the four-class maps: on classes 1–4 the SVM scores 66.0% against 79.9%, and Crater loses 25.7 points of producer's accuracy", 'Presented all the same, the four-class maps beside them: they name what four classes cannot', 'The gain is in overall accuracy and macro F1, not balanced accuracy (SVM 41.9% against 42.0%, U-Net 56.9% against 56.7%)'], 'source': '§68.4, §69.24–69.26, §69.34'},
    {'title': 'What lifted the U-Net: the retrainings set out first', 'images': [('file', 'final_img\\extra_runs.png')], 'map_h': 262, 'points': ['Balanced: cut pieces alone 78.1%, added polygons alone 77.6%, both 84.7%, neither 56.9%; each half gives part, together most', "Added polygons alone score highest by accuracy (89.3%) but lose hills (−37.4 points) and lava tube (−38.6): most of their hills are the rule's", 'Without the thermal bands 81.2% against 87.5%, not resolved by block; almost all of it apron in the Tharsis block read as edifice', "Trained a second time: 86.8% (score within a point), but edifice on 8.7% of the windows against 16.3%: the class areas are one training's", 'Squares on the extra edifice, at a normal learning rate: 88.5%, edifice 6.7% against 15.4%, but Crater halved: a test'], 'source': '§69.86, §69.88, §69.91, §69.93, §69.106, §69.125, §69.126'},
]

LIMITS = [   # (head, text); the (§…) go to the speaker notes
    ("The thermal mosaics are uncalibrated",
     "8-bit and stretched region by region, so they hold no thermal inertia; against TES, |r| ≈ 0.1 inside 15° blocks. "
     "Thermal adds 1.3–2.0 points overall, none by balanced accuracy (§24, §43.1, §56, §69.18)."),
    ("The classes are terrain classes",
     "Slope and relief alone give 71.1% of the four-class map its class; 'lava tube' marks volcano flanks, not lava "
     "plains; on material labels Viking colour carries the signal (§40.1, §43.2, §69.133, §69.149)."),
    ("Seven classes cost the original four",
     "Both seven-class maps score below the four-class maps on the original four classes; the SVM draws fluvial "
     "channel over 31.9% of ±60° (§68.2, §69.24, §69.81)."),
    ("Closed depressions are not a crater count",
     "Below ~5 km most are not catalogued craters, and breached craters are invisible; the Robbins database remains "
     "the crater reference (§26.3, §53.4)."),
    ("Channels follow the DEM",
     "89.8% of routed channels lie under 2° and meet mapped valleys no more often than a rotated valley map; stream "
     "order is a setting (§25.1, §47.4, §54.4, §69.50)."),
    ("The review is partial",
     "3,791 of 9,287 candidates reviewed; the 86 lava margins were traced and re-read by an automated process, and no "
     "analyst has checked them (§69.33, §69.52, §69.55, §69.105)."),
    ("The held-out blocks were used three times",
     "By the four-class, seven-class and third-label-set models, so later gains are not fresh tests; on two other sets "
     "of 14 blocks the U-Net scores 86.6% and 85.4% (§66.5, §69.49, §69.84, §69.96)."),
    ("Polygon scores flatter most maps",
     "Polygons sit where a class is clear; the probability sample shows by how much, but its automated labels failed "
     "their check, so unbiased accuracies need an analyst (§69.53, §69.55, §69.82)."),
]

CONCLUSIONS = [
    "Four global datasets in three coordinate frames now share one co-registered grid over ±60°",
    "Viking colour, day IR and night IR are three nearly independent dimensions, but the THEMIS mosaics carry local "
    "contrast only: night IR ranks THEMIS inertia within 10 km tiles (ρ +0.5 to +0.6) and adds about a point on "
    "calibrated material labels",
    "Craters ≥ 5 km are mostly recovered as closed depressions (63.2% precision); those missed are mostly degraded or "
    "breached",
    "Routed channels follow the elevation model (89.8% under 2°) and meet the mapped valleys no more often than chance",
    "The four-class map scores 66.7% balanced (73.8%, κ 0.58) on blocks it never saw; thermal adds a resolved 1.4–2.0 "
    "points overall, none by balanced accuracy, yet without it 14.9% of the map changes class",
    "With seven classes on a third label set a U-Net reaches 87.6% on polygons and 49.6% on a probability sample; the "
    "SVM (39.1%) fails its rule and leads beside it; lava flows still come from the geologic map",
    "H1 and H2 are not supported, on 1,476 km of traced lava margins and on the geologic map's own rilles",
]

NEXT_STEPS = [
    "Finish the candidate review at both type areas and digitise breached craters by hand",
    "Have an analyst check the traced lava margins (H1) and map rilles at a finer scale (H2)",
    "Correct the seven-class maps: the SVM's excess fluvial channel and lost Crater, the U-Net's small edifices and "
    "lava tube",
    "Relabel the probability sample with an analyst who passes its check, for unbiased accuracies and class areas",
    "Calibrated thermal data: THEMIS inertia across ±60° (24 tiles, about 60 GB) and photo-interpreted material labels",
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
        "Athabasca Valles is the lava type area. The outlined unit lAv is the geologic map's young volcanic unit, and "
        "its crater density, 1,122 per million km², is the lowest in the window, as a young surface's should be. "
        "Viking colour already tracks calibrated inertia here (r −0.55); the thermal index does not. The talk "
        "returns here at the end with the answer.",
    "Part: Building the mosaic":
        "Part one: how four datasets in three coordinate frames were put on one grid.",
    "What was built: from four sources to the results":
        "The whole project on one slide. On the left, the four sources and their frames. One grid, taken from the "
        "THEMIS night mosaic, carries all of them. From it come terrain derivatives, a 7-band stack, the contrast "
        "index and automated candidates. Two classifiers are trained on three successive label sets and scored on "
        "whole held-out blocks. On the right, the results the rest of the talk walks through.",
    "The five layers and what each contributes":
        "Five layers. Viking gives visible colour, not calibrated albedo. THEMIS day and night IR give temperature as "
        "8-bit display brightness. The DEM gives slope, relief and drainage. The diurnal-contrast index is day minus "
        "night: it separates materials inside one area but is not thermal inertia, because the THEMIS mosaics carry "
        "no calibration to temperature; calibrated inertia comes only from TES, at about 3 km.",
    "Why fuse them: three independent dimensions":
        "The case for fusing them. Across Ius Chasma the three Viking bands are one dimension (r 0.93–0.99), day IR "
        "is a second, and night IR, nearly uncorrelated with everything else, is a third. Independent layers are "
        "what a fused stack needs.",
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
        "the signal peaks at r ≈ 0.12 in 2–5° blocks, below the 0.15–0.2 predicted. This is test T3 in the verdicts "
        "table.",
    "On calibrated material labels the thermal pair adds about a point":
        "Scored directly on calibrated material labels, thermal adds about a point and passes its decision rule in 2 "
        "of 15 runs, while dropping Viking costs 8.5–26.1 points. Given map coordinates, thermal helps in no run, so "
        "where it helped it was standing in for location. Within 10 km tiles night IR does rank THEMIS inertia well "
        "(ρ +0.603 at Ius). The lead maps themselves carry little material information (Cramér's V 0.220 and 0.257).",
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
        "How to read every score in this part. Labels are held out by whole 15° blocks. Overall accuracy weights by "
        "area; balanced accuracy weights every class equally, so it is the harder test. Kappa corrects for chance. "
        "Resolved means the 95% interval of a difference excludes zero. Each run had its decision rule written "
        "before it was scored.",
    "The four-class landform map at ±60°":
        "The first landform map: an SVM on 512 hand-drawn polygons in four classes, split by whole 15° blocks. "
        "Balanced accuracy is 66.7% held out, 73.8% overall. A plain baseline beats it overall: give each pixel its "
        "nearest training polygon's class and the score is 83.2%. Normal Ground and Crater are reliable; lava tube "
        "is not.",
    "Does thermal infrared improve the classification? (T1)":
        "T1, the thermal question for classification. Leaving out the thermal bands costs 1.36 points at 200 m and "
        "1.97 at 400 m, both resolved; by balanced accuracy the gain disappears. Thermal helps craters and hills and "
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
    "The lead maps: the SVM, kept against its rule":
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
        "crater catalogue's density and the channels' form. So, for these 8-bit, region-stretched mosaics, the "
        "answer is no; calibrated thermal data is the next test.",
    "Original work: what exists only here":
        "What the project leaves that is not available anywhere else, and what each piece is good for. The "
        "co-registered stack saves anyone working over ±60° the co-registration, which failed four times here on the "
        "global extent. The labels are a ready training and test set for landform classifiers, split by whole blocks. "
        "The scored candidates are a measured baseline for DEM-only detection. The Athabasca margins are a start on "
        "mapping the flood lava finely, though no analyst has checked them. And the models and scripts rebuild "
        "everything. Each has a stated limit. The source mosaics and standard derivatives such as slope are not "
        "original and are not claimed.",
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
    "Who can use it, and for what":
        "Who the original work is for. Mars landform mappers get a ready stack and a fair test set. Crater-detection "
        "work gets a scored baseline. Athabasca geologists get traced margins to refine. Thermal-infrared users get a "
        "warning and a local use for the night mosaic. People who evaluate classifiers get a worked example of "
        "scores that flatter. And a course gets a complete, traceable project to start from.",
    "A traceable record: every number can be checked":
        "The last original product is the record itself. Nothing was made by hand: 274 scripts make every raster, "
        "map, chart, the paper and this deck. Every result sits in a numbered section of the knowledge base, every "
        "run's scores are kept as data, and every test's prediction was written before it ran. A script checks every "
        "number in the paper and the deck against the record, and the releases carry checksums. Anyone can check any "
        "number in this talk.",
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
    "Using the original work":
        "How to use it. The rasters are in the GitHub releases, and restore.py puts them back. Any GIS reads them. "
        "The one trap is the coordinate frame: central meridian 180°. Every product can be rebuilt from the public "
        "mosaics, every map carries its score and its limit, and the data are free to reuse with credit.",
    "Original findings others can use":
        "Six findings that someone starting similar work would want first. Do not treat the global THEMIS mosaics as "
        "inertia: they are stretched region by region. Viking colour, not THEMIS, follows calibrated inertia. "
        "DEM-only crater detection finds about half the craters ≥ 5 km, and DEM drainage does not find the valley "
        "networks. And for landform maps: compare against a nearest-polygon baseline, and do not trust polygon "
        "scores alone; the lead U-Net drops from 87.6% to 49.6% on random points.",
    "The hypotheses and tests: the verdicts":
        "The verdicts in one table. H1, H2 and H3 are not supported; H4 is supported, largely through topography. "
        "Thermal improves the classification a little, in overall accuracy only. The THEMIS pair tracks calibrated "
        "inertia weakly and locally. Image gradients mark unit contacts faintly.",
    "Limits":
        "Eight limits, each stated in the paper. The four that matter most: the thermal mosaics are uncalibrated; "
        "the classes are terrain classes; the held-out blocks were used three times; and polygon scores flatter the "
        "maps.",
    "Conclusions":
        "The paper's conclusions, condensed. One grid now holds all four datasets. The THEMIS mosaics carry local "
        "contrast, not calibrated inertia. Craters are recovered above about 5 km; routed channels are the DEM's "
        "drainage paths. The landform maps beat chance but are terrain maps, and thermal adds little to their "
        "scores, though it changes 14.9% of the map. H1 and H2 are not supported.",
    "What next":
        "Five next steps, the first two cheapest: finish the review, and have an analyst check the traced margins "
        "and map rilles more finely. Then correct the seven-class maps, relabel the probability sample, and bring in "
        "calibrated thermal inertia. Every map, script and model is public in the release.",
    "Questions":
        "Questions. The data, maps, models and scripts are in the GitHub release named on the previous slide; the "
        "bibliography follows.",
}

BIBLIOGRAPHY_SLIDES = [   # (slide title, keys of Deliverables\Final\paper\references.bib), formatted by the builder:
    # two slides since the scoring and valley-map works were added (KB §69.173)
    ("Bibliography: data and Mars science", [
        "Archinal2003", "USGS2009Viking", "Christensen2004", "Edwards2011", "Fergason2018", "Smith2001", "Jaumann2007",
        "Christensen2001", "Putzig2007", "Ruff2002", "Fergason2006", "Malin2007", "Dickson2024", "Tanaka2014",
        "Robbins2012", "Hynek2010", "Alemanno2018", "Gazetteer", "Burr2002", "Jaeger2007", "Jaeger2010"]),
    ("Bibliography: methods, software and this project's data", [
        "Jenson1988", "OCallaghan1984", "Strahler1957", "Cortes1995", "Lin2017", "Ronneberger2015", "Hubert1985",
        "Cohen1960", "Congalton1991", "Brodersen2010", "Kunsch1989", "Olofsson2014", "Roberts2017",
        "ArcGISPro", "GDAL", "Edwards2026data"]),
]
BIBLIOGRAPHY = [k for _, keys in BIBLIOGRAPHY_SLIDES for k in keys]

ABBREVIATIONS = {   # slide title -> the abbreviations first shown on it, set in the footer band (KB §69.174)
    "The question and the goals":
        "THEMIS: Thermal Emission Imaging System · TES: Thermal Emission Spectrometer · HRSC/MOLA: High Resolution "
        "Stereo Camera, Mars Orbiter Laser Altimeter",
    "What was built: from four sources to the results":
        "SVM: support vector machine · U-Net: a convolutional neural network that classifies every pixel",
    "The five layers and what each contributes":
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
        "ARI: adjusted Rand index, agreement of two clusterings (0 chance, 1 identical) · d: effect size in standard "
        "deviations",
}

DATA = ("Every map, script and model: github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data, "
        "release data-2026-11-12 (CC BY 4.0 data, MIT scripts)")
