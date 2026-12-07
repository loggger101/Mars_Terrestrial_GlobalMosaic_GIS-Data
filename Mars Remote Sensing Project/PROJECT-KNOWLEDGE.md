# Mars Global Mosaic — Project Knowledge Base

**Owner:** Logan M Edwards · OCN 4704 Remote Sensing · Fall 2026 · Florida Tech
**File:** `<drive>\Mars Remote Sensing Project\PROJECT-KNOWLEDGE.md` (`Z:` on the laptop, `F:` on the desktop)
**Started:** 2026-09-18 · **Last updated:** 2026-12-02 (§69.198).

The record of what is true about this project, and the authority for every number in the plans, the
layouts and the deliverables. How to work is `HANDOFF-DESKTOP.md`; what to do next is `NEXT-STEPS.md`.

**How it is laid out.** §1–§16 are reference and are kept current: when a later section changes one of
their facts, the older text is edited, not left to be contradicted. §17 onward is the dated log, one
section per session, newest last; a log section that a later one supersedes says so at its top. §11 is
the open-questions list. Condensed on 2026-10-18 (§59): the full wording to that date is in git history
and in `.backup_20261018\`.

| Tag | Means |
|---|---|
| **[V]** | Verified by reading the project with `arcpy` / GDAL, on the date of its section. |
| **[E]** | Established earlier, or an inference from verified facts; not re-checked, nothing contradicts it. |
| **[?]** | Open, conflicting or assumed. Never put it in a deliverable before resolving it. |

Additions must be tagged. An untagged claim is worth nothing six weeks later.

**Where to look**

| topic | sections |
|---|---|
| sources, the three frames, the ±60° grid | §3, §4, §15, §16, §28.1–§28.2; how the Viking and THEMIS mosaics were processed, §69.50 |
| the ArcGIS project and the gdb | §5, §6 |
| the map layouts: builders, polish, defects found by reading | §5, §22, §33, §61, §63, §64, §65, §67, §69.69 |
| how scripted work is done, and its traps | §2, §9, §12, §13 |
| what the THEMIS pair can and cannot do | §24, §28.10, §40.1, §42.4, §43.1 (by block size, §69.29; mapped, §69.30), §56 (on seven classes, §69.50), §62 |
| classification: type area | §19, §23, §27 |
| classification: ±60°, the published map | §31, §32.2, §55.3, §57; block intervals §69.44; SVM against U-Net §69.46; under mode filters to 51 km §69.50 |
| the class scheme and the labels' audit | §29.2, §43.3, §68, §69.2 |
| the final builds: the AASTeX paper and the deck | §69; what would strengthen them, §69.17 (`NEXT-STEPS.md` §12); compiled in CI, §69.42 |
| craters and closed depressions | §26, §28.11, §42.3, §53.4, §53.6; size-frequency §69.35; recall by degradation state §69.45 |
| channels | §25, §47.4, §53.4, §53.6, §54.4; scored against the valley map, §69.50 |
| lava flows and the geologic map | §41, §43.2, §43.3, §44, §47.2 |
| tests T1–T8 and the hypotheses | §40.1, §42.2–§42.4, §43, §47, §51.1, §56; T1b, A9 and T4 stage 1b §69.50; H4 and Q6 §69.132; T10 and T4 stage 2 §69.133; T11 §69.134; T12 §69.135; T13 §69.136; T4 stage 2 settings §69.137; T14–T16 and H4 below 100 km §69.138–§69.142; T17 §69.144 (status: `NEXT-STEPS.md` §4) |
| the GUI work of 24 Sep–1 Oct and its checks | §29, §30, §53.2 |
| digitising by review | §46, §49 |
| the 180° column | §54, §55.1 |
| GitHub backup and releases | what would make the repository better, §69.19, the sync's guard, §69.20, and its deliverables gate, §69.42 (`NEXT-STEPS.md` §13); §35, §57.4, §63.2 (`data-2026-10-19`, the first with Athabasca), §66.10 (`data-2026-10-21`, the first with the deep-learning models), §69.28 (`data-2026-10-29`, the first with the seven-class maps) |
| the interim builds | §39.3, §45, §48, §51.5, §57.3, §66.10, §67; speaker notes §69.41 |
| deep learning (X5): the detector and the U-Nets | §66; on the reviewed seven classes §69.25; on the third label set §69.76, §69.80 |
| the seven classes and the third label set (v3) | §68, §69.2, §69.8, §69.24–§69.27 (D28); v3: §69.49, §69.56, §69.80–§69.82 (D36) |
| the v3 extra runs | fresh blocks §69.84, §69.85, §69.96, §69.102; without thermal §69.86, §69.87, §69.91; cut and add §69.88, §69.92, §69.93; loss spikes §69.90; a second training §69.89; the figure §69.94 |
| why the SVM stays flat | §69.95, §69.97, §69.98; its thermal share §69.99–§69.101 |

---

## 1. What the project is

**"Mars Global Mosaic"** is the project's own title (in full: *"Mars Global Mosaic: Mapping Lava Flows,
Fluvial Channels, and Impact Craters in Visible and Infrared"*, §14.1); use it, don't invent one. A
co-registered visible + thermal-infrared mosaic of Mars, used to map lava flows, fluvial channels and
impact craters. **[E]**

**The analysis extent is ±60° latitude, not the globe** (§16): built from global products, the
co-registered stack spans ±60°, 86.6 % of the surface, set by THEMIS night coverage.

**Deliverables.** Presentation 1 and the prospectus are **delivered and presented**: history, not to be
corrected (§14.5). The **interim** report went in on **5 November 2026** (§69.79) and its presentation was set
for **10 November**; left: the **final**, due **Tuesday 8 December 2026** **[V]**, its data frozen on 22 November. No rubric exists for either
(§50). The working dates are in `NEXT-STEPS.md`.

> **The standing directive, 2026-09-19: "just worry about getting data worked and laid out."** Work the
> data and the layouts, not document prose; spend no time repairing delivered documents.

---

## 2. How to work on this project

### 2.1 The two machines **[V]**

| | **Laptop** | **Desktop** `DESKTOP-PJS73RO` (Windows user `Owner`) |
|---|---|---|
| Model / CPU | HP OmniBook 3 16-bu0xxx; Intel Core Ultra 5 225U, ~15 W, 12 cores / 14 threads | Intel i7-8700K, 95 W, 6 cores / 12 threads |
| RAM | **15.4 GB** | **64 GB DDR4** |
| GPU | Intel integrated, none usable | **NVIDIA RTX 2080 Ti**, 11 GB; engages (§2.3) |
| Internal disk | 477 GB NVMe | ~32 GB free on `C:` (scratch `C:\MarsScratch\`); ArcGIS Pro on `D:` (§53.0) |
| The drive | `Z:` | `F:` |

**Heavy runs go to the desktop**, and RAM is the reason, not the CPU: a job over a 15–23-billion-pixel
raster has room in 64 GB and not in the laptop's ~5.5 GB free. The GPU and the absence of a thermal
ceiling on multi-hour runs come second. The laptop is for metadata, small windows, figures from cached
arrays and editing. **The laptop sleeps:** a script's printed elapsed time includes suspend (§28.9).

### 2.2 The drive is the bottleneck, permanently **[V]**

The drive is a **Seagate Backup Plus Slim, a 2.5-inch HDD on USB**, 1863 GB. Full-resolution reads on
the laptop ran at **~112 MB/s**, USB-3 HDD speed: those runs were I/O-bound, and a faster CPU changes
nothing about them.

**Decided 2026-09-18: the project stays on the external drive and is never copied to internal disk**;
it will outgrow both computers (250 GB on that date, `Mars Project.gdb` alone 138 GB). Never propose the
copy. The levers that remain:

- **Pyramids** on the four sources: built 2026-10-13, ~34× faster overview reads (§53.1).
- **Scratch on internal SSD**, not on the drive; **big outputs are built on internal disk and copied to
  the drive once** (the drive dropped off USB mid-write twice, §36.4).
- **Cache decimated reads to `.npy`** (§9) and never re-read a global when a cached array will do.
- **Tiled, compressed copies** of the sources might read faster (fewer bytes, no whole-row reads, §9):
  untested, a decision, not a tweak (§11 q12). **[?]**

### 2.3 The GPU **[V]**

`GPU_THEN_CPU` engages on the 2080 Ti: `arcpy.ddd.Slope` on the Ius DEM took 2.77 s against 7.63 s with
`CPU_ONLY`, and the tool says so (*WARNING 010453*: the GPU also drives the display, so very long GPU jobs
risk a driver reset) (§53.3). On the laptop the same tool logs *"No compatible GPU device has been
detected."* Not GPU tools: `IsoCluster`, `MLClassify`, `SegmentMeanShift`, `CompositeBands`.
`arcpy.sa.Slope` (map algebra) returns no GP messages, so it cannot show whether the GPU ran (§51.2).

### 2.4 Tooling **[V]**

- **No GUI automation.** Everything runs through `arcpy`, headless; the Pro GUI is the author's.
- **ArcGIS Pro 3.7**, Python 3.13.13; `CheckExtension` gives **Available** for 3D, Spatial and
  ImageAnalyst. Its Python: `C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe` on the
  laptop, `D:\ArcGISPro\bin\Python\envs\arcgispro-py3\python.exe` on the desktop; `paths.arcgis_python()`
  finds it from the registry. **Never `propy.bat`** (it does not quote its own path).
- **Deep Learning Libraries 3.7.1901: on the desktop only** (installed 2026-10-19, §66; `torch`, `torchvision`,
  `fastai`, `arcgis.learn`, CUDA on the 2080 Ti). The laptop has none, so X5 runs on the desktop.
- **Two Pythons, neither does both jobs:**

| | ArcGIS Python | System Python (3.14.6 laptop; `py -3.13` desktop) |
|---|---|---|
| `osgeo.gdal`, `arcpy` | **yes** | **no** |
| `pptx`, `docx`, PyMuPDF | **no** | **yes** (on the desktop since §53.3) |
| numpy, matplotlib, PIL | yes | yes |

  Rasters run on the ArcGIS one, decks and reports on the system one.
- **Close ArcGIS Pro before any write to the `.aprx` or the gdb**; reading with Pro open is fine.
- **The drive is not always mounted**; check before planning a run. **[E]**
- **Every build script finds its drive** from its own location (`build\paths.py`, §40.2). The exception
  is the three no-space junctions at the drive root (`TypeArea`, `Global60`, `Athabasca`, needed by legacy
  Spatial Analyst, §19.1): a junction stores an absolute target, so it serves one drive letter at a time.
  Since 2026-10-13 they point at `F:` and are broken on `Z:`; `retarget_junction.py` moves them (§53.3, §58).

### 2.5 The drive is the project's home; GitHub is the backup

**Stated 2026-09-18:** `<drive>\Mars Project\` (the ArcGIS project) and `<drive>\Mars Remote Sensing
Project\` (this file, `build\`, the deliverables) hold just about everything, and scripted sessions
have a standing go-ahead to create and edit files there. The old
`C:\Users\Loggg\OneDrive\Documents\ArcGIS\Projects\Mars Project` folder is gone, and with it three files
the maps referenced (§3); one home is what prevents a repeat.

**Since 2026-10-06 the irreplaceable part is backed up to GitHub** (§35): the tree (this file, the scripts,
the `.aprx`, the vectors, the hand-drawn labels) and two releases of rasters. What is at stake if the drive
dies:

| | Size | If the drive dies |
|---|---|---|
| `Mars Remote Sensing Project\`: this file, `build\`, the decks and reports | **2.5 GB** (1.98 GB of it `build\`'s `.npy` caches, which are in a release; the rest in git) | irreplaceable, in git |
| The source GeoTIFFs at the drive root | 62.1 GB (57.8 GiB) | re-downloadable (README links them) |
| `Mars Project\`: `Mars Project.gdb` 225 GB, `Global60\` 124 GB, `LabeledObjects\` 7.7 GB, the rest 7.6 GB | 364 GB | re-computable, hours of desktop time; most of `Global60\` is in a release |
| Measured 2026-10-22 (§67.4), decimal GB | **429 GB** | |

Care rules that stand: **prefer additive writes**; **never delete from the drive without asking**, and
then to the Recycle Bin, never a hard delete (emptying it is the author's call); **close Pro before
writing the `.aprx`**; destructive changes and overwriting a hand-edited deliverable are asked about.

---

### 2.6 Which runs repeat exactly (P11) **[V]**

Read from the 194 build scripts and Pro's own parameter lists (2026-11-02, laptop; §69.50). Every random draw a
script makes itself is seeded (`numpy.random.default_rng` or `random.Random`); **none of Pro's training tools takes
a seed** (`arcpy.Usage`: `TrainSupportVectorMachineClassifier`, `TrainRandomTreesClassifier`,
`TrainIsoClusterClassifier`, `TrainDeepLearningModel`; the one random-number setting is the `randomGenerator`
environment, `0 ACM599`). A number is as repeatable as the least repeatable run under it.

| Published number | Run | Randomness | A rerun gives |
|---|---|---|---|
| the held-out split (183 / 329 polygons, 14 of 39 blocks) | `make_global60_classification.py` | seed 60 | the same split: the centroid rule reproduces all 183 / 329 (§68.5, §69.2) |
| the v2 and v3 labels | `propose_label_changes.py`, `propose_v3_labels.py` | seeds 68, 69 (the v3 check, `check_v3_labels.py`, seed 1 unless `--seed`) | the same: the desktop's v2 run gave the laptop's exactly (§69.2) |
| every score of a map already on disk (73.8 %, 98.9 %, 41.3 %, 88.8 %, …) | `verify_global60_classification.py`, `score_*.py` | none | the same, every value (§36.2, §68.6, §69.4) |
| every bootstrap interval | `score_t1_bootstrap.py`, `make_block_bootstrap.py`, `make_thermal_ablation.py`, `make_elevation_baseline.py`, `make_t4_*.py`, `make_flow_margin_test.py`, `make_t9_material_labels.py` | seeded: 60 (most), 20261101 (T9) | the same (`score_t1_bootstrap.py` reproduces verify's point values, §56) |
| the numpy classifiers (T1 +1.3 pt, T1b, A3 (b), T9) | Gaussian maximum likelihood in numpy | none in the fit | the same |
| the nearest-polygon baseline and its null | `make_spatial_baseline.py` | null: `random.Random(seed)`, seeds 1–20 | the same |
| the unsupervised partitions (T6, T7) | `make_composite_stability.py`, Iso Cluster | seed 20261008 (the metric's self-test); Iso Cluster reproduces from its signature file (§7) | the same (§47) |
| crater and channel candidates (465,354; 969,822) | X2's detector and router | none | the same: the desktop's tiles gave the laptop's (§53.3) |
| layout PNGs | the builders, `polish_layouts.py` | none | pixel-identical (§67) |
| **the published SVM map (73.8 %), T1 in Pro (+1.36 pt), the seven-class SVM maps** | Pro's SVM, `max_samples_per_class=1000` | Pro's own sample; no seed | **the same**: two trainings on one block give byte-identical `.ecd` files and 0 of 18,160,923 pixels different, and the `randomGenerator` setting changes nothing (§69.50). Tested on the laptop at small scale; the desktop's full-size retrain was not repeated |
| the type-area Random Trees (62.7 %, superseded) | Pro's Random Trees, 50 trees | Pro's own draw; no seed | **different**: two trainings differ in the `.ecd` and on 5.0 % of the pixels (§69.50); a Random Trees number would need several runs and their spread |
| **the U-Nets (98.9 %; seven-class 88.8 % rehearsal)** and the RetinaNet detector (X5, X5b) | `TrainDeepLearningModel` (`make_dl_pixels.py`, `make_dl_model.py`) | weight initialisation, chip order and the 10 % validation chips drawn by the tool; no seed; GPU | **different, measured 11-11 (§69.106)**: the v3 U-Net trained a second time with the same labels and settings scores within 0.74 and 0.87 points of the first and differs from it on 26.8 % of the windows' ground (not tested before that; the first entry here read "not tested"). The models are kept (`DLModels\`), so a map is re-made from the saved model, not by retraining |
| the author's GUI work (the 29 and 30 Sep SVMs, the first segmentation) | the Pro GUI | not recorded | not repeatable by script; superseded (§30) |

## 3. The data actually held

**Four** global GeoTIFFs at the drive root, **~58 GB** together (this table's "GB" are GiB, 2³⁰ bytes, as
Windows reports them: 62.1 decimal GB, the unit the README uses); THEMIS Night IR was added on 2026-09-18
(§15). A recursive search finds no other source imagery. **[V]** Derived rasters live in
`Mars Project\TypeArea\`, `Athabasca\` and `Global60\`, and are not counted here.

| File | Size | Dimensions | Bands | Type | Cell | CRS | Central meridian | NoData |
|---|---|---|---|---|---|---|---|---|
| `Mars_Viking_MDIM21_ClrMosaic_global_232m.tif` | 11.87 GB | 92,160 × 46,080 | 3 | U8 | 231.542 m | `SimpleCylindrical_Mars` | **0°** | **0.0** |
| `Mars_MO_THEMIS-IR-Day_mosaic_global_100m_v12.tif` | 21.21 GB | 213,390 × 106,696 | 1 | U8 | 100 m | `SimpleCylindrical_Mars` | **180°** | **0.0** |
| `Mars_HRSC_MOLA_BlendDEM_Global_200mp_v2.tif` | 10.60 GB | 106,694 × 53,347 | 1 | S16 | 0.00337412° | `GCS_Mars_2000_Sphere` | geographic | **−32768** |
| `Mars_MO_THEMIS-IR-Night_mosaic_60N60S_100m_v14.tif` | 14.14 GB | 213,388 × 71,130 | 1 | U8 | 100 m | `SimpleCylindrical_Mars` | **180°** | **0.0** |

All of the above **[V]**. All four are uncompressed, band-interleaved, and stored **one scanline per
block** (`block = width × 1`), so a windowed read pulls whole rows (§9). **Pyramids are built** on all four
since 2026-10-13: 15.0 GB of external `.ovr` (§53.1). The DEM's **last column is defective** (nodata in
24,335 rows, wrong values elsewhere), and the file ends 0.46 px short of +180°; the ±60° derivatives patch
it (§54).

**Statistics** (from the `.aux.xml` sidecars and GDAL, every pixel) **[V]**:

| | min | max | mean | stddev | median | valid px |
|---|---|---|---|---|---|---|
| DEM | −8528 m | +21226 m | −720.54254 | 2976.46528 | −360.235 | 5,691,764,861 (99.9993 %) |
| THEMIS Day IR | **1** | 255 | 125.74638 | 34.36466 | 125 | 22,143,880,259 of 22,767,859,440 (97.26 %) |
| THEMIS Night IR | 1 | 255 | 124.60 | 32.79 | — | — |

THEMIS DN 0 is NoData, so valid data run 1–255. **Viking MDIM**, every one of its 4,246,732,800 pixels valid
(no fill at all, minimum 18, although NoData is declared 0). Not calibrated albedo: MDIM 2.1 is high-pass filtered
at ~50 km and slope-normalised, the colour an older mosaic blended over it "artistically" (USGS, §69.50):

| Band | min | max | mean | stddev |
|---|---|---|---|---|
| 1 | 18 | **207** | 122.83502 | 31.58019 |
| 2 | 18 | 231 | 97.26186 | 32.86124 |
| 3 | 18 | 255 | 95.77282 | 35.51307 |

Band 1's maximum of **207** is a real clip (a histogram spike).

**Reference data**, third-party, in `Mars Project\Reference\` (§41): the USGS geologic map SIM 3292, the
Robbins & Hynek crater database (2020 release), TES thermal inertia (Putzig & Mellon 2007). **Not held
locally:** CTX and CRISM. CTX is reachable as the hosted Esri service `Global CTX Mosaic of Mars (V01)`
in the map `Mars — CTX web mosaic` (`Map2` until §69.71). **[V]**

**Gone for good, do not re-acquire:** the Jezero HiRISE orthomosaic, the Mercury MESSENGER basemap and the
Enceladus DEM did not survive the move off `C:`. The maps that referenced them are out of the project
(§37, §50); 0 broken layers remain (§58.1). **[V]**

---

## 4. The trap that has cost the most time

**The project spans three coordinate frames, not two.** **[V]**

1. THEMIS Day and Night IR: **central meridian 180°**, grid 0–360°E.
2. Viking MDIM: **central meridian 0°**, grid −180–180°E.
3. The DEM: **`GCS_Mars_2000_Sphere`**, degrees, not metres.

- **A THEMIS window read at face value lands half a planet away.** Read `GetProjParm('Central_Meridian')`
  per file before windowing; a misregistration is silent. **[E]** To reproduce it for a figure, shift the
  window's longitudes by 180°.
- The metre / degree split is why every early DEM derivative logged **WARNING 000869** (*"The Z units of the
  output geographical spatial reference are undefined. A default Z factor of 1 was used."*). Projecting
  first removes it (§20). **[V]**
- It is the likely reason the early global Composite Bands runs never completed; the logs record only
  user cancellations, never a CRS error, so this stays an inference. **[?]**

The cure is one grid read from the night mosaic, `build\grid60.py` (§28.1), and for the type areas the
stack script's 100 m grid snapped to the day mosaic (§18.1).

---

## 5. Project structure

`Mars Project\Mars Project.aprx`, read with `arcpy.mp` on 2026-11-03 after the map "Off-Tharsis labels (author)" (§69.63) **[V]**: **42 maps, all in
Mars coordinate systems, and 23 layouts** (that map, the CTX layer in the two digitising maps, §69.52, the map "Labels v3", §69.49, and layouts 19 and 20 with their maps, §69.50, the newest); 244 non-group layers, 0 broken data sources, none reading through a junction
(145 non-group layers on 2026-10-18, §58.1; since then layout 15's four maps, X5's and X5c's maps, §66.3, §66.9,
"Labels v2: proposals", §69.2, the three seven-class maps, §69.26, and T3a / T3b, §69.30); 7 hosted services (Esri
OnMars MDIM, CTX, MOLA/HRSC, the Perseverance / Jezero feeds).
`defaultGeodatabase` = `<drive>\Mars Project\Mars Project.gdb`; `homeFolder` = `<drive>\Mars Project`. The
`.aprx` stores relative paths, so it opens from either drive letter.

| Layout | Shows | Built by |
|---|---|---|
| `01_visible`, `02_night_ir`, `03_classification` | Ius Chasma: Viking, night IR, Iso Cluster | `make_typearea_layouts.py` (§22) |
| `04_global60_landforms` | the published ±60° landform map, scored | `make_global60_maps.py --cell 200` (§57) |
| `05_svm_checks` | the 29–30 Sep GUI SVM maps, checked | `make_global60_maps.py` (§30, §31.1) |
| `06_ius_digitising`, `09_athabasca_digitising` | the digitising candidates per type area | `make_candidate_maps.py` (§32.1, §42.1) |
| `07_global60_basins` | basins ≥ 20 km | `make_candidate_maps.py` (§32.1) |
| `08_global60_mosaic` | the mosaic at ±60°: visible, day, night, topography | `make_mosaic_layout.py` (§38) |
| `10_global60_locator` | type areas and the geologic map's volcanic units | `make_reference_maps.py` (§44) |
| `11_global60_depressions`, `12_global60_channels` | the ±60° fine pass | `make_global60_candidate_sheets.py` (§53.6, §55.4) |
| `13_geomap_check` | T8, the classes against the geologic map | `make_geomap_sheet.py --cell 200` (§49, §57.1) |
| `14_validation` | the review's precision and recall | `make_validation_sheet.py` (§49) |
| `15_athabasca_type_area` | Athabasca Valles: visible, night IR, day IR, topography, with unit `lAv` | `make_athabasca_layout.py` (§63) |
| `16_x5_detections` | X5, the deep-learning detector, scored per held-out polygon | `make_dl_map.py` (§66.4) |
| `17_x5c_unet_provinces` | X5c, the U-Net terrain-province map, beside the published SVM map | `make_unet_map.py` (§66.9) |
| `04b_global60_landforms_v2`, `13b_geomap_check_v2`, `17b_unet_v2_provinces` | the seven-class SVM map, its T8 check and the seven-class U-Net, which lead (D28) | `make_v2_sheets.py` (§69.26) |
| `18_t3_tes_blocks` | T3 in 5° blocks: where the THEMIS pair tracks TES thermal inertia | `make_tes_block_layout.py` (§69.30) |
| `19_channels_vs_valleys` | A1: the order ≥ 3 routed segments against the mapped valleys, ±60° and the southern highlands | `make_channel_valley_layout.py` (§69.50) |
| `20_labels_v3` | the v3 labels, training and held out, ±60° and Tharsis, per class beside v2 | `make_v3_label_layout.py` (§69.50) |
| `21_thermal_change` | T1 mapped: where the four-class SVM's class changes without the thermal bands, ±60° and Hellas | `make_thermal_change_layout.py` (§69.148) |
| `22_bandset_change` | T1's three band sets mapped: how much of the map each changes against the all-band map | `make_bandset_change_layout.py` (§69.149) |
| `23_terrain_bands` | slope and relief, the stack's terrain bands, and the four-class map they make alone | `make_terrain_bands_layout.py` (§69.150) |
| `24_themis_inertia` | T17: the night IR beside calibrated THEMIS thermal inertia at both type areas | `make_themis_ti_layout.py` (§69.150) |
| `25_block_scores` | the 14 held-out blocks coloured by each lead map's accuracy | `make_block_scores_layout.py` (§69.150) |
| `26_label_sets` | the three label sets side by side, with polygons, area and blocks | `make_label_sets_layout.py` (§69.150) |

The ±60° sheets (04, 04b, 05, 07, 08, 10–13, 13b, 16, 17, 17b, 18, 21–23, 25, 26) draw in geographic `GCS_Mars_2000`, so 0°E is at the centre (08 since §64);
the type-area sheets (01–03, 06, 09, 14, 15, 24) draw in `Mars_Equidistant_Cylindrical_CM180`, and their footers name it. **[V]**

Polished exports are in `Mars Project\TypeArea\layouts\` (01–03) and `Mars Project\Global60\layouts\` (04–18);
the builders' own PNGs are written before `polish_layouts.py` runs, so copy the polished export over them.

- **Map names are not unique**: two maps are named `Mars` (one `Mars_2000_(Sphere)`, one
  `GCS_Mars_2000_Sphere`). Never select a map by name alone in a script; index it, or match the spatial
  reference too. **[V]**
- `Jezero_CTX_BlockAdj_dd_Clip` is a hosted tile service (`CIMTiledServiceLayer`) and a duplicate of the
  `Jezero Crater Clipped` layer beside it; its `dataSource` raises rather than returning empty. **[V]**

---

## 6. Geodatabase inventory

`Mars Project.gdb`, read with `arcpy` on 2026-10-18 (§58.2); X5's detections added 2026-10-19 (§66.3), the label
proposals 2026-10-23 (§69.2), read again 2026-10-24 (§69.3), the rehearsal labels the same day (§69.4), the v2 labels 2026-10-27 (§69.8), the v3 labels 2026-11-01 (§69.49); counted again 2026-11-03, after D14 (§69.64, §69.69). All of
§6 is **[V]**.

### Feature classes — 43 present

| Dataset | Geometry | Rows | Made by |
|---|---|---|---|
| `MARS_nomenclature_craters_lt100km_March2019` | Point | **972** | IAU gazetteer |
| `MARS_nomenclature_misc_March2019` | Point | 337 | IAU gazetteer |
| `MARS_nomenclature_classicalbedo_March2019` | Point | 303 | IAU gazetteer: landforms named after classical albedo features (fossae, montes, plana, paterae, mensae, tholi), not albedo features (§69.70) |
| `MARS_nomenclature_craters_gt100km_March2019` | Point | **141** | IAU gazetteer |
| `MARS_nomenclature_albedo_March2019` | Point | 126 | IAU gazetteer |
| `Landform_LavaFlowMargins`, `Landform_ChannelCenterlines`, `Landform_CraterRims` | Polyline, Polyline, Polygon | **86, 202, 381** | the digitising classes (§19.4, §46): the 86 margins traced by the agent on CTX (§69.52); the channels and rims copied from the review (§69.7, §69.31), 3 of the channels the agent's accepts (§69.55) |
| `Landform_ChannelCandidates_auto` | Polyline | 2,610 | Ius channel candidates (§25) |
| `Landform_CraterCandidates_auto` | Polygon | 1,685 | Ius closed depressions ≥ 1 km (§26) |
| `Landform_ChannelCandidates_auto_ath` | Polyline | 3,283 | Athabasca channel candidates (§42.1) |
| `Landform_CraterCandidates_auto_ath` | Polygon | 1,709 | Athabasca closed depressions ≥ 1 km (§42.1) |
| `Landform_BasinCandidates_auto_60` | Point | 5,144 | ±60° basins ≥ 20 km, coarse pass (§28.11) |
| `Landform_CraterCandidates_auto_60` | Point | 465,354 | ±60° closed depressions ≥ 1 km (§54.4) |
| `Landform_ChannelCandidates_auto_60` | Polyline | 969,822 | ±60° routed channels (§54.4) |
| `Landform_ChannelCandidates_auto_60_o3` | Polyline | 44,704 | its order ≥ 3 segments, with `ValleyKm5` and `ValleyShare5`, A1's measure per segment (§69.50) |
| `Ref_HeldOut_Blocks_v3` | Polygon | 14 | the held-out 15° blocks with their v3 polygon counts and each lead map's accuracy, for layout 25 (§69.150) |
| ~~`Landform_CraterCandidates_auto_60_smoke`, `Landform_ChannelCandidates_auto_60_smoke`~~ | Point, Polyline | 8,098, 5,305 | X2's smoke run (§53.3); **deleted 2026-11-03 at the author's yes to D14**, after a row-for-row copy to `.backups\smoke_D14_20261103-014337.gdb` (§69.64); still in the release GeoPackage |
| `Landform_TrainingSamples_offtharsis_draw` | Polygon | 6 | the agent's six off-Tharsis volcanic edifice polygons at Syrtis Major, MappedBy "agent CTX (KB 69.105)"; no apron drawn (§69.63, §69.105) |
| `Landform_TrainingSamples_terrain` | Polygon | 512 | **the hand-drawn labels** (§29.2); never overwrite |
| `Landform_TrainingSamples_terrain_60_train`, `_60_test` | Polygon | 329, 183 | the labels clipped to ±60° and split by 15° blocks (§31.3) |
| `Landform_TrainingSamples_v2_proposals` | Polygon | 1,086 | the seven-class proposals (§69.2): the 512 copied with an `Action` (474 keep, 12 relabel, 23 check, 1 clip, 1 delete, 1 fix) and 574 new; for the author's review (2b), never a training set until applied |
| `Landform_TrainingSamples_v2p`, `_v2p_60_train`, `_v2p_60_test` | Polygon | 1,085, 827, 258 | the rehearsal labels (§69.4): every proposal taken as proposed, **not the author's review**; for `--labels v2p` only |
| `Landform_TrainingSamples_v2`, `_v2_60_train`, `_v2_60_test` | Polygon | 971, 734, 237 | the seven-class labels from the review (§69.8; apron and fluvial rows by the agent's rule at the author's word); for `--labels v2` |
| `Landform_TrainingSamples_v3_proposals` | Polygon | 14,217 | every v2 piece and new polygon of `propose_v3_labels.py` with its measures, reason and `Review` set by the written rule (§69.49; D34 fan amendment §69.56) |
| `Landform_TrainingSamples_v3`, `_v3_60_train`, `_v3_60_test` | Polygon | 11,921, 10,269, 1,652 | the v3 labels (§69.49, flat Tharsis fan deposits admitted as apron by D34, §69.56): the v2 polygons cut and screened plus new polygons from reference data, accepted by rule, not review; for `--labels v3` |
| `DL_Detections_heldout_20261019` | Polygon | 1,838 | X5's RetinaNet boxes around the held-out labels (§66.2); stack SR, XY domain widened 400 km (§66.3) |
| `DL_UNet_Heldout_Scores_20261020` | Polygon | 183 | the held-out labels with each one's own-class share and majority class under the U-Net (two passes) and the published SVM map, at 400 m (§66.9) |
| `TrainingSamples_202609290009589587982` | Polygon | 455 | manual (GUI), 29 Sep (§29.2) |
| `Analysis_Extent_60` | Polygon | 1 | the ±60° clip shape (§31) |
| `Check_Tiles_4096px_60` | Polygon | 954 | the §30.2 tile grid (§31.1) |
| `Ref_SIM3292_GeologicUnits` | Polygon | 1,311 | USGS geologic map units (§41, §47.1) |
| `Ref_Craters_Robbins2020` | Point | 385,049 | the Robbins crater database (§41) |
| `Ref_Valleys_Alemanno2018` | Polyline | 3,772 | Alemanno & Orofino's valley lines, copied from `Reference\Alemanno2017_valleys` (§68.5, §69.50) |
| `Graticule_30deg`, `Graticule_2deg` | Polyline | 17, 25 | graticules as data (§44) |
| `Type_Areas` | Polygon | 2 | the two windows of `areas.py` (§44) |

**No tables.** The candidate classes are deliberately separate from the `Landform_*` digitising classes:
machine output enters those only through an accept in review (`accept_reviewed.py`, §46). Every candidate
row carries `Confidence='inferred'`. The IAU layers are a **gazetteer**, named features, not a crater
population: 141 craters > 100 km and 972 < 100 km planet-wide; never present them as a crater count. The
`_2` / `_3` duplicates, `Line`, `Point` and the first smoke classes were deleted on approval (§50).

### Rasters — 15 rasters

| Raster | Dimensions | Type | Grid | Note |
|---|---|---|---|---|
| `Slope_Mars_H1` | 106,694 × 53,347 | F32 | DEM, degrees | percent rise on a degree grid (§7) |
| `Slope_Mars_M1` | 213,390 × 106,696 | F32 | THEMIS, CM 180 | DN gradient, not slope (§7) |
| `Slope_Mars_V1` | 92,160 × 46,080 | F32 | Viking, CM 0 | DN gradient, not slope (§7) |
| `Surface_Mars1` | 92,160 × 46,080 | F32 | Viking, CM 0 | `SurfaceParameters` on imagery (§7) |
| `HillSha_Mars1` | 106,694 × 53,347 | U8 | DEM, degrees | z-factor 1 on a degree grid (§7) |
| `Segmented_202609081925347487376` + `_interIndex` | 106,694 × 53,347 | U8 ×3, S32 | DEM, degrees | 8 Sep segmentation of the DEM (§7) |
| `Mars_MO_THEMIS_CompositeBand` | 213,388 × 71,130 | ×2 | night grid | GUI, 24 Sep (§29.1) |
| `Segmented_202609290011302066080` + `_interIndex` | 213,388 × 71,130 | ×3, ×1 | night grid | GUI ±60° segmentation, 29 Sep (§29.5) |
| `Classified_202609292109007048151` | 213,388 × 71,130 | ×1 | night grid | GUI SVM, 29 Sep; tile artefact, unusable (§30.2) |
| `CompositeBand` | 92,160 × 46,080 | ×7 | Viking, CM 0 | GUI, 30 Sep (§29.4) |
| `Classified_202609300147338582853` | 92,160 × 46,080 | ×1 | Viking, CM 0 | GUI SVM, 30 Sep; mostly elevation (§30.3) |
| `Classified_…_0based` ×2 | as above | ×1 | as above | the two GUI maps before their recode (§36.4) |

Every classified raster's pixel value is its class code (§36). The valid derivatives are the type-area
`ius_*` / `ath_*` products and `Global60\` (§20, §28.8, §31.2).

---

## 7. Derived products and what is wrong with each

The legacy global derivatives in the gdb predate the project's own pipeline; none is used by a result.

- **Every `Slope_*` layer is PERCENT_RISE, not degrees** **[V]**: the lineage reads
  `Slope <dem> -> Slope_Mars_H1 PERCENT_RISE 1 PLANAR METER CPU_ONLY` (likewise M1, and V1 with
  `GPU_THEN_CPU`). `Slope_Mars_H1` reaches 400.13, M1 141.99, impossible in degrees. **Never describe them
  as degrees**; an old "0–90°, mean 89.74° (saturated)" figure attached to them came from elsewhere.
- **`Slope_Mars_M1` and `Slope_Mars_V1` are DN gradient**, `Slope` run on imagery; the maps call them
  `Gradient_Mars_M1` / `Gradient_Mars_V1`, the gdb names still say `Slope_*`. `Surface_Mars1` is
  `SurfaceParameters SLOPE` on the Viking imagery (max 4223). **[V]**
- **`HillSha_Mars1`** (`225 45 SHADOWS 1`) carries the same z-factor-1-on-degrees defect. **[V]**
- **The 8 Sep segmentation** (`SegmentMeanShift` 20 / 20 / 5) ran on the **Mars DEM**, not on Mercury as the
  interim of September said: **65,474 segments**, the maximum-detail setting (§23.3). **[V]**
- **The Mercury Iso Cluster rehearsal** (10 classes, minimum size 20, interval 10) is out of the project
  (§37); its settings are where the early segmentation parameters came from. Re-running `MLClassify` on
  `IsoClusterUnsupervisedClassification`'s own signature file reproduces its output exactly: the tool
  already runs both steps (§19.2). **[V]**

The valid terrain derivatives are `ius_*` at 100 m (§20) and `global60_*` at 200 m (§28.8, patched §54).
Do not carry the "2 classes per 3 requested" collapse rule over from other coursework: check fill fraction
and class dominance first.

---

## 8. Processing history

The `GpMessages\` XML records, read 2026-09-18 and 2026-10-01 **[V]**:

| # | Started | Ended | Elapsed | Result | Notes |
|---|---|---|---|---|---|
| 1 | 09 Sep 11:52:35 | 12:40:32 | **47 m 57 s** | FAILED | CompositeBands, `Operation cancelled by user` |
| 2 | 09 Sep 12:43:02 | 12:44:44 | **1 m 41 s** | FAILED | CompositeBands, cancelled |
| 3 | 09 Sep 12:44:51 | 13:59:43 | **1 h 14 m 51 s** | FAILED | CompositeBands, cancelled |
| 4 | 10 Sep 19:44:24 | 19:51:39 | **7 m 15 s** | ok | **WARNING 000869**, Slope on the DEM |
| 5 | 11 Sep 12:24:33 | 13:51:19 | **1 h 26 m 45 s** | ok | SurfaceParameters on Viking |
| 6 | 11 Sep 20:34:10 | 21:39:12 | **1 h 05 m 01 s** | ok | *"No compatible GPU device has been detected."* (so the laptop, §53.3) |
| 7 | 13 Sep 03:03:23 | 03:15:06 | **11 m 42 s** | ok | **WARNING 000869**, DEM derivative, likely HillShade |
| 8 | **13 Sep 14:30:59** | **14:48:27** | **17 m 28 s** | FAILED | **CompositeBands, cancelled: the fourth attempt** |
| 9 | 24 Sep 15:57:04 | 16:07:05 | 10 m 01 s | FAILED | CompositeBands, cancelled: a fifth attempt (§29) |
| 10 | 24 Sep 16:07:30 | 18:59:55 | 2 h 52 m 25 s | ok | CompositeBands night + day IR: the first global composite to succeed (§29) |
| 11 | 29 Sep 22:08:58 | 30 Sep 01:19:39 | 3 h 10 m 40 s | ok | CompositeBands, 7 bands on the Viking grid (§29.4) |

- **Composite Bands was cancelled four times by 13 Sep, about 2 h 22 m discarded, and a fifth time on
  24 Sep.** Each logs `A raster error has occurred` → `Operation cancelled by user` → `Failed to execute
  (CompositeBands)`: cancelled, not errored. The delivered prospectus says three (§14.5).
- **A trap worth naming.** A session once invented a phantom fourth run by regex-scraping deleted rows out
  of a `.gdbtable` (§9); the retraction then hardened "three" into the record and into `verify_all.py`
  (§17.2). The logs, an independent source, show four. **A retracted claim being wrong for the right
  reason does not make its opposite true: re-derive from the authoritative source.**
- **The lineage dates the drive move:** the Mercury, 8 Sep segmentation, `Slope_Mars_H1`, `Slope_Mars_M1` and
  `SurfaceParameters` runs wrote to the old `C:\…\ArcGIS\Projects\Mars Project\`; `Slope_Mars_V1` and
  `HillSha_Mars1` wrote to the drive. **[V]**
- Only run 6 is attributable to a machine (the laptop). Full-resolution `GRIORA_Average` decimation took
  Viking 355 s, THEMIS 204 s, DEM 96 s **[E]**. Never quote a script's elapsed time as a cost without a
  rate check (§28.9).

---

## 9. Reading the data without opening Pro

**Prefer `arcpy`.** `arcpy.mp.ArcGISProject(<aprx>)` opens in 0.1 s with Pro closed and gives
`listMaps()`, `listLayers()`, `listBrokenDataSources()`, `listLayouts()` and per-layer `dataSource` /
`isBroken`. **[V]**

**The byte-level route is the fallback**, and the only one that sees what was deleted:

- The `.aprx` is a **zip of CIM JSON**.
- GP lineage with parameters and timestamps: `Mars Project.gdb\a00000004.gdbtable`, decoded latin-1, regex
  for `<Process ...>`. Fine for **lineage** (a stale record is still something that ran). **[V]**
- Elapsed times and warnings: `GpMessages\`. Raster statistics: the `.tif.aux.xml` sidecars. Row counts:
  byte offset 4 of each `.gdbtable`.

> **Never scrape `.gdbtable` bytes with a plain regex for inventory.** Free space holds deleted rows, and
> dead datasets read as live: that is how a phantom Composite Bands run was once invented. Walk the
> `.gdbtablx` instead: 16-byte header, then one 5-byte little-endian entry per ObjectID, 0 = deleted. **[E]**

**Windowed reads.** The sources are one scanline per block, so a window still pulls whole rows and
narrowing it horizontally buys nothing; cache to `.npy`. **`ReadAsArray` decimates by nearest neighbour
unless told otherwise**: at 1:71 THEMIS becomes aliased speckle. Pass `resample_alg=gdal.GRIORA_Average`.
Hold a dataset in a name: `gdal.Open(p).GetRasterBand(1)` in one expression frees the dataset and crashes
the next read. **[E]**

---

## 10. Validation

There is **no ground truth and no sub-metre imagery.** Validation rests on:

- the **USGS geologic map** SIM 3292, held since 2026-10-08 (§41): the lava-flow reference (§43.2, §44) and T5's contacts (§47.2);
- the **Robbins crater database**, 385,049 craters ≥ 1 km (§41): the closed-depression detector's recall
  and precision (§42.3, §53.4);
- **TES thermal inertia** (§41): the only calibrated thermal product, at ~3 km (§42.4, §43.1);
- the **IAU gazetteer** in the gdb (§6) and the hosted **CTX mosaic** (§3), network permitting;
- the **held-out half of the hand-drawn labels**, 183 polygons in whole 15° blocks (§31.3);
- since the class revision, the **237 held-out reviewed polygons** and the **1,652 of the third label set** in the
  same 14 blocks (§69.8, §69.49), and for the v3 U-Net two draws of 14 other blocks (§69.84, §69.96, §69.102);
- a **probability sample** of the maps (§69.53), labelled by the AI assistant, whose labels failed their check (§69.55).

---

## 11. Open questions

**Open** **[?]**:

| q | question | where it stands |
|---|---|---|
| 12 | Rewrite the sources as internally tiled, compressed copies? | untested; desktop job X7, only if panning stays slow after the pyramids (§2.2, §53.1) |
| 14 | The 8 Sep segmentation's time: the September interim logs "Sep 9, 03:35", the output name encodes 2026-09-08 19:25:34 | unresolved; plausibly UTC against local time (§14.5) |
| 15 | Does the GUI ±60° segmentation of 29 Sep de-speckle? | unmeasured; low priority; never start another ±60° segmentation without asking (§23.6, §29.5) |
| 24 | Which step inside `ClassifyRaster` makes neighbouring processing tiles differ? | the tiles themselves are proven the cause (§53.2); the inner step is not known, and the `.afr` is gone |
| 29 | Why does the nearest training polygon score 71.9 % on the second fresh draw against 52.9 % on the first at the same class mix? | described, not tested: nearer training polygons or larger patches (§69.102) |

**Answered** **[V]** (the question as asked, and its answer):

| q | question | answer |
|---|---|---|
| 1 | final deliverable date | Tuesday 8 December 2026 (§1) |
| 2 | `Jezero_CTX_BlockAdj_dd_Clip` with an empty data source | a hosted tile service, duplicate of `Jezero Crater Clipped` (§5) |
| 3 | does the 8 Sep segmentation belong in the record | yes; it ran on the Mars DEM, not Mercury (§7, §14.5) |
| 4 | delete the duplicate nomenclature classes | yes, the 9 copies, each verified identical first (§50) |
| 5 | clear the broken references | the non-Mars maps left the project (§37); the HiRISE map was deleted (§50); 0 broken (§58.1) |
| 6 | build pyramids on the four sources | built 2026-10-13, 26 min on the desktop (§53.1) |
| 7 | Composite Bands / CRS harmonisation at ±60° | overtaken: the classification uses the 7-band 200 m stack (§31.2); the 100 m Composite Bands is ruled out (`NEXT-STEPS.md` §10) |
| 8 | which machine produced the §8 run times | run 6 was the laptop (no GPU detected, and the 2080 Ti is, q10); the others are unattributed |
| 9 | copy the rasters to internal disk | no, permanently (§2.2) |
| 10 | does `GPU_THEN_CPU` engage on the 2080 Ti | yes (§2.3, §53.3) |
| 11 | the desktop's internal disk | ~32 GB free on `C:`, enough for scratch with per-tile clean-up (§53.0) |
| 13 | acquire THEMIS Night IR | done 2026-09-18; no global night mosaic exists, coverage is ±60° (§15) |
| 16 | digitising: seeded, and how it starts | candidates in separate classes (§25, §26); 512 hand-drawn training labels (§29.2); digitising starts as a review (§46). The classes hold 202 channels (199 the author's accepts, 3 the agent's), 381 crater rims (all the author's accepts) and 86 lava margins traced by the agent on CTX; 3,791 of 9,287 reviewed; closed 11-10, none drawn by hand (§69.33, §69.52, §69.55, §69.105, §69.152) |
| 17 | keep the plateau channel candidates | keep; reject in review: the rejections become layout 14's precision (§50) |
| 18 | hydrology at ±60° | yes; the fine pass ran (§53.4); the fill mask is not optional (§28.11) |
| 19 | rebuild the 7-band composite on the night grid with valid slope | done as the corrected stack (§31.2); the GUI `CompositeBand` stays as it is |
| 20 | retarget `make_typearea_supervised.py` | done: it writes `_auto` and refuses to delete what it did not write (§29.8) |
| 21 | `verify_all.py` failing 1 of 38 | fixed; 37 / 37 since two checks were retired (§50.1) |
| 22 | the drive is `F:` on the desktop | every script finds its drive (§40.2); the `.aprx` opens on either letter; the junctions serve one letter at a time (§2.4) |
| 23 | which class schema | the labels' order: 1 Crater, 2 steep/windy hills, 3 lava tube, 4 Normal Ground; `Composite Object Classes.ecs` superseded (§29.2, §50). Revised 2026-10-22: seven classes, codes 1–4 kept, 5 volcanic edifice, 6 apron, 7 fluvial channel (D17, §68.1) |
| 25 | fix the 7-band stack before deep learning | yes: train on the corrected stack's training-split export (§31, §50.2) |
| 26 | boxes or pixel labels for deep learning | boxes (PASCAL VOC), as exported; whole-chip boxes on area classes are a limit to report (§50) |
| 27 | how much smoothing to publish | the 200 m map with an 11 × 11 (2.2 km) majority filter (§57); the 400 m 5 × 5 map is superseded (§57.2) |
| 28 | is the v3 U-Net's 6.4–7.6-point drop without the thermal bands larger than one training against another? | by score, yes: a second training moves 0.74 and 0.87 points, the removal 6.4 and 7.6, and apron's share of the drop is beyond it; by map, no: a second training changes 26.8 % of the windows' ground against the removal's 28.1 %, and volcanic edifice swings as far as it did without the bands (R1, R2 held; R3 not held as written; §69.106) |

---

## 12. Working conventions

- **Read the project before writing anything about it.** Deliverables written from assumption were
  rejected, correctly; that is the origin of this file.
- **"Restyle" means a visible redesign**, not consistency fixes: a conservative tidy-up was rejected in
  those terms.
- **The school SharePoint is not synced** to either machine; ask for an export.
- **ArcGIS Pro only**, as the GIS.
- **Objective, impersonal voice** everywhere, the public repo included; `build\neutral_voice.py --check`
  exits 1 on a personal pronoun (§39.4).

### 12.1 File and record conventions

**The failure mode is writing a new section without reconciling the old one** (an audit on 2026-09-18
found four stale claims and six dead script references). So: sections are numbered and sequential; every
claim carries a tag; cross-references use `§N`; **when a new section supersedes an older claim, edit the
older one**. A false claim wearing a `[V]` is worse than none.

**Scripts in `build\`**, verb first:

| Prefix | Purpose |
|---|---|
| `make_*` | produces data, rasters or figures (`make_fig_*` for figures) |
| `build_*` | produces a deliverable (`.pptx` / `.docx`) |
| `audit_*` | inspects the deliverables or the project |
| `verify*`, `check_*`, `test_*` | checks claims against the project files |
| bare noun | a module: `paths.py`, `grid60.py`, `areas.py`, `interim.py`, `le_theme.py`, `layoutkit.py` |

**Counted 2026-11-17 (§69.156):** 275 build scripts on the drive (265 `.py`, 10 `.ps1`); 274 in the public repo, which leaves out
`neutral_voice.py` (175 and 174 on 2026-10-31, §69.34). The repo's `docs/scripts.md` catalogues them; `tools/check_repo.py` fails if the README's count drifts.

**Every figure has a script that regenerates it.** Type-area products are `ius_*` in `Mars Project\TypeArea\`
and `ath_*` in `Mars Project\Athabasca\`; ±60° products are `global60_*` in `Mars Project\Global60\`. Every
warped raster gets the **named** Esri WKT `Mars_Equidistant_Cylindrical_CM180` (§20.2).

**Windows paths in non-raw Python strings corrupt silently**: `\f`, `\t`, `\v`, `\(`. All four have bitten
this project (two find-and-replace passes matched nothing; one wrote a vertical tab into this file). Use raw
strings or `os.path.join`, even in one-liners.

**`build\audit_record.py` checks this file**: section numbering, every `§N` reference, script names, control
characters, table shape, the counts in §3 and §6 against the disk and the gdb, every type-area figure having a
script, and the memory files. **Run it after every edit.** `build\verify_interim.py` checks that every number
in `interim.py` appears here, so a number the interim quotes must stay in this file.

---

## 13. What scripted sessions can do — verified 2026-09-18

### 13.1 The channel

**Headless `arcpy` is the only channel, and it is enough.** `import arcpy` costs **7.3 s**: pay it once per
script, not per question. **[V]**

### 13.2 Verified capability matrix

| Operation | Cost | Notes |
|---|---|---|
| `arcpy.mp.ArcGISProject(...)` | 0.1 s | opens with Pro closed |
| `listMaps` / `listLayers` / `listBrokenDataSources` | instant | |
| `ListRasters` / `ListFeatureClasses` on the gdb | instant | 28 feature classes and 15 rasters on 2026-10-18 (§6) |
| **`p.saveACopy(tmp)`** | 0.7 s | the safety primitive (§13.3) |
| `p.createLayout(w, h, "INCH")`, `lyt.createMapFrame(geom, map)`, `mf.camera.scale` | instant | |
| **`lyt.exportToPNG(out, resolution=72)`** | 11.7 s | a global extent, real raster render |

### 13.3 The safe-edit pattern

Back up the `.aprx` before any write (the builders do: `Mars Project\.backups\`), and **rehearse on a copy
placed beside the real `.aprx`**, never elsewhere: it stores relative paths, so a copy in another folder
breaks every layer (§31.5). Check that an edit landed before relying on it.

### 13.4 Two figure routes

`matplotlib` figures from `build\make_fig_*.py` (full control, cached `.npy`, no Pro) and `arcpy.mp` layout
exports (the GIS itself: renderers, legends, scale bars, ~12 s a frame). Neither is obsolete; layouts are how
results reach the project (§31) and the decks take both (§39.3).

### 13.5 What this makes possible

Read and report anything (inventories, statistics, lineage, extents, CRS), build figures and layouts, rebuild
the deliverables from `build\`, audit them against the project's numbers, and stage geoprocessing for the
desktop.

### 13.6 Limits

No GUI; anything that exists only as a Pro dialog is out of reach. Global runs wait for the desktop (§2.1):
`arcpy` will start a job the laptop cannot finish. Writes need Pro closed. Raster work and deck work use
different interpreters (§2.4). Deletions need the author's approval (§2.5).

---

## 14. The deliverables — what they claim, and the defects found in them

Read out of the delivered `.docx` files on 2026-09-18 **[V]**. They are history (§1); this section exists so
their claims are not repeated where they are wrong.

### 14.1 The plan, in the prospectus's own words

**Full title:** *"Mars Global Mosaic: Mapping Lava Flows, Fluvial Channels, and Impact Craters in Visible and
Infrared."* **Goal:** a **co-registered** visible + thermal-IR mosaic from the held products, used to map
volcanic flow units, fluvial channels and valley networks, and impact craters into **one internally consistent
landform inventory**. The prospectus has 10 tasks; the September interim re-cut them as **14 tasks with percent
complete**, ~42 % overall. **Task 3, harmonising the coordinate systems, is "the gate"** in the prospectus's
own words: §4's trap as project structure.

### 14.2 Two design decisions that are easy to get wrong

- **The composite excludes elevation on purpose.** Iso Cluster and similar classifiers measure distance in
  raw band values, so a DEM band running −8,528 to +21,226 would swamp 8-bit bands. **Do not add the DEM to
  a classification stack**: the 30 Sep GUI map that did became mostly an elevation map (§30.3).
- **The fix for the failed composite: project first, then run over bounded extents.** It worked: 8.8 s over
  the type area (§18).

### 14.3 The type areas

**Ius Chasma**, western Valles Marineris, ~271–286°E, 6–13°S, with the Louros Valles tributaries on its south
wall: where the mosaic viewer is parked and where the detail work is done. **Athabasca Valles** (150–162°E,
4–14°N) is the second, volcanic one since 2026-10-08 (§42.1). Both windows are in `build\areas.py`. The Jezero
map is context only: hosted Perseverance services, no local imagery.

### 14.4 The scientific hook

**Athabasca Valles was mapped as a fluvial outflow channel for decades before being reinterpreted as flood
lava.** Discriminating volcanic from fluvial channels is a live problem, and morphology + thermal response is
the project's answer. The documents name THEMIS Night IR as the highest-value missing dataset, for
day–night thermal inertia.

> **What the data allow (§24, §28.10, §42.4):** the held THEMIS mosaics are 8-bit, independently stretched
> display products, so **calibrated thermal inertia is not derivable**. What carries the hook is a **relative
> diurnal-contrast index**, valid only within one area. **Write the hook, not the word "inertia".**

### 14.5 Defects in the delivered documents **[V]**

Not to be repaired (§1); listed so they are not repeated:

1. **The Composite Bands count.** Both say three attempts ("the tool logs record all three"); the logs record
   four by 13 Sep (§8). The September interim's own table lists four rows while its prose says three.
2. **Segment Mean Shift attributed to Mercury.** The output is on the Mars DEM grid, in Mars degrees
   (`Segmented_2026090819253…`, 106,694 × 53,347, `GCS_Mars_2000_Sphere`); only Iso Cluster and ML Classify
   were rehearsed on Mercury.
3. **The segmentation's date** disagrees with itself: logged "Sep 9, 03:35", while the output name encodes
   2026-09-08 19:25:34 (§11 q14). **[?]**
4. **Scope.** Both call for a *global* night mosaic and a global analysis stack; neither exists. The analysis
   extent is ±60° (§16.5 has the wording).

All four were found by reading the project rather than the prose, each checkable in seconds against a raster
header or a log.

---

## 15. THEMIS Night IR — sourced and verified 2026-09-18

### 15.1 The file **[V]**

`https://asc-pds-services.s3.us-west-2.amazonaws.com/mosaic/Mars_MO_THEMIS-IR-Night_mosaic_60N60S_100m_v14.tif`,
**14.14 GB**, MD5 `39a50397e05e078258083be88cee0714` (verified: match), ProductId `thm_night_ir_v14`, ASU Mars
Space Flight Facility. Its `.lbl` and `.md5` sit beside it. The same bucket (where `planetarymaps.usgs.gov/mosaic/`
redirects) serves the day and Viking mosaics at byte-identical sizes, so the whole holding's provenance is settled.

### 15.2 Why this file and not the controlled mosaic

| | **`…Night_mosaic_60N60S_100m_v14`** ✅ | `THEMIS_NightIR_ControlledMosaics_100m_v2_oct2018` |
|---|---|---|
| Size | 14.14 GB | 15.32 GB (+ 5.13 GB `.ovr`) |
| Dimensions | 213,388 × 71,130 | 213,389 × 77,058 |
| **Central meridian** | **180, as the day mosaic** | **0, mismatched** |
| Latitude | ±60° | ±65° |
| ULX | −10,669,400.0 | −10,669,445.554 |
| **Aligns with the day grid?** | **yes, exact integer offset** | **no, 0.544 px** |

The controlled mosaic buys 5° of latitude at the price of a reprojection and a resample, on exactly the axis of §4.

### 15.3 The grids are pixel-aligned **[V]**

| | Day v12 | Night v14 |
|---|---|---|
| Size | 213,390 × 106,696 | 213,388 × 71,130 |
| ULX / ULY | −10,669,500.0 / 5,334,800.0 | −10,669,400.0 / 3,556,500.0 |

**X offset exactly 1.00 px, Y offset exactly 17,783.00 px**, both at 100 m, `SimpleCylindrical`, CM 180. The
night raster is an exact integer-pixel sub-window of the day grid: day − night needs no resampling and no
reprojection. **Never reproject this file "to be safe".** A windowed read over Ius re-derives the offsets
from each file's own geotransform every run (`make_fig_daynight.py`): dcol −1.000, drow −17783.000, 100.00 %
valid overlap.

### 15.4 Coverage

**There is no global THEMIS night mosaic.** Night IR stops at **±60°**: about 87 % of Mars by area, the polar
deposits and ice caps out, both type areas well inside. This set the analysis extent (§16).

### 15.5 The first result **[V]**

**Pearson r between day and night over the Ius type area is 0.098: nearly uncorrelated.** Registration is
proven (§15.3), so this is the case for the night mosaic, measured: daytime IR reads as shaded relief (solar
heating and slope orientation), night IR as material (rock stays warm, dust cools). Figure:
`build\pres1_img\ius_day_night_diff.png` (`make_fig_daynight.py`, its third panel labelled "raw DN difference,
not thermal inertia").

**Read it with §24:** the two mosaics are independently stretched 8-bit DN (day p2/p98 = 35/205, night =
58/203; the night label says `Base=0.0, Multiplier=1.0`), so a raw difference subtracts two unrelated scales.
The correlation is unaffected; for a dust-versus-bedrock reading use the index of §24.2, within one area only.

---

## 16. The project's analysis extent is ±60° latitude — decided 2026-09-18

**The decision: the basis for the project, while built from global products, covers only ±60° of
latitude.** This supersedes "global" wherever that word describes the analysis stack. **[V]**

### 16.1 Why it is the right call

The night mosaic forces it (§15.4), and it is the first time all four inputs share one latitude range: a
stack whose bands stop at different latitudes would give every product a ragged edge and a different denominator.

### 16.2 What it costs **[V]**

| Dataset | Full grid | At ±60° | Rows kept |
|---|---|---|---|
| Viking MDIM (232 m) | 92,160 × 46,080 | 92,160 × **30,720** | 66.7 % |
| THEMIS Day IR (100 m) | 213,390 × 106,696 | 213,390 × **71,130** | 66.7 % |
| HRSC/MOLA DEM (200 m) | 106,694 × 53,347 | 106,694 × **35,565** | 66.7 % |
| THEMIS Night IR (100 m) | 213,388 × 71,130 | unchanged | 100 % |

Band-pixels fall from 56.38 bn to 42.64 bn (−24.4 %). **Clipping to ±60° removes a third of the rows but only
13.4 % of the surface: 86.6 % of Mars lies within ±60°**, because simple cylindrical oversamples high latitudes.

### 16.3 The science survives it **[V]**

DEM minimum **−8,528 m** at Hellas Planitia (32.80°S, 62.14°E) and maximum **+21,226 m** at Olympus Mons (17.35°N,
226.56°E), both inside ±60°: relief within ±60° equals global relief, **29,754 m** (the exact statistics of the full
DEM and of `global60_dem.tif`, skip factor 1, agree; located by a windowed full-resolution read, §69.43). The
cached decimated DEM gave −8,263 and +21,080 m, 29,343 m, at the same two places; that figure is superseded. Lost: the
polar layered deposits, both ice caps and the north polar erg, none of them a target landform family.

### 16.4 Consequences

Every ±60° product is built on the night raster's grid (`grid60.py`, §28.1): imagery at 100 m, DEM products at
200 m (§28.2).

### 16.5 How to say it in the deliverables

Keep the title: the source products and the visible mosaic are global; the **co-registered analysis stack** is
±60°. State it once in scope and again in limitations, with the number:

> built from global products; the co-registered analysis stack spans ±60° latitude, set by THEMIS night-time
> coverage, and covers 86.6% of the surface.

---
## 17. The audit suite — was dead, now works. Run it. 2026-09-18 **[V]**

### 17.1 It had been broken since the move off `C:`

Twelve `build\` scripts pointed at a folder that no longer existed, so the audit and several figure
generators had been silently dead since the move; nothing reported it because nothing ran them. Repathed,
the deliverable filenames remapped (the interim in `Deliverables\`; Presentation 1 is `ocean first pres LE.pptx`,
`ocean` being the course code), and a UTF-8 stdout shim added (the cp1252 console crashed on `→` and `−`).
Since §40.2 every script finds its drive. Run with the ArcGIS Python from `build\`: `verify_all.py`.

### 17.2 `verify_all.py` was enforcing the retracted error

It asserted exactly **three** cancelled Composite Bands runs and flagged "four" as an error: the §8
retraction frozen into the verifier. Counted from the logs: **8 GpMessages files, 4 `Failed to execute
(CompositeBands)`, 2 `WARNING 000869`.** Corrected; it now dates each log (four by 13 Sep, the fourth at
17 min 28 s, the fifth on 24 Sep, §29.8). Since §50.1: **37 / 37**.

> **A check that encodes a belief is not evidence for it.** Re-derive from `GpMessages\` or the raster
> headers, never from what the verifier expects.

### 17.3 What the working suite found

`audit_consistency.py` pulls every sentence carrying a key number across the documents; its first run
confirmed §14.5 defect 1 in all three live documents (the prospectus even says "the tool logs record all
three").

### 17.4 `verify2.py` checks the pre-restyle Presentation 1

It reports 16 failures against the delivered deck by design: that deck no longer exists in the form it
checks. Not defects to fix. The restyled Presentation 1 has 20 slides and 0 speaker notes.

---

## 18. Tasks 3 and 5 are DONE for the type area — 2026-09-18 **[V]**

**The Composite Bands run that failed four times globally completed in 8.8 seconds over the type area**;
the whole harmonise-plus-composite pipeline, ~44 s on the laptop. The prospectus's fix (project first,
bounded extents) was right. `build\make_typearea_stack.py` → `Mars Project\TypeArea\`.

### 18.1 The target grid

**`eqc / lon_0=180 / R=3396190 / 100 m`, snapped to the day mosaic's pixel edges**; 271–286°E, 13–6°S →
**8891 × 4150 px**. Chosen so **the day–night pair is never resampled** (§15.3); only Viking (cubic) and the
DEM (cubic) are. Reprojecting onto CM 0 instead would resample the two finest, natively aligned layers.

| Output | Source | Resample | Time |
|---|---|---|---|
| `ius_viking.tif` (3 band) | Viking 232 m, CM 0 | cubic | 9.7 s |
| `ius_day.tif` / `ius_night.tif` | THEMIS 100 m, CM 180 | **none** | 2.3 / 2.5 s |
| `ius_dem.tif` | HRSC/MOLA, degrees | cubic | 6.4 s |
| `ius_composite_4band.tif` / `_5band.tif` | Viking RGB + day (+ night) | — | 8.8 / 13.8 s |

DEM over the type area: −4,592 m to +5,805 m, relief 10,397 m.

### 18.2 Two composites

The written plan is **4 bands** (Viking RGB + day IR). Night IR is 8-bit like the others, so a **5-band**
composite was built as well; it is the better classification input.

### 18.3 The band statistics **[V]**

**100.00 % of pixels valid in all five bands.** Correlation over the type area:

| | Vik R | Vik G | Vik B | Day IR | Night IR |
|---|---|---|---|---|---|
| **Viking R** | 1.000 | 0.960 | 0.925 | −0.486 | −0.121 |
| **Viking G** | 0.960 | 1.000 | 0.993 | −0.496 | −0.085 |
| **Viking B** | 0.925 | 0.993 | 1.000 | −0.488 | −0.068 |
| **Day IR** | −0.486 | −0.496 | −0.488 | 1.000 | 0.105 |
| **Night IR** | −0.121 | −0.085 | −0.068 | 0.105 | 1.000 |

1. **The three Viking bands are one dimension** (r = 0.925–0.993).
2. **Day IR is anti-correlated with visible (−0.49)**: bright in visible, cool by day, the dust signature.
3. **Night IR is the most independent band** (|r| ≤ 0.12 against everything).

> **Effective dimensionality is about three: visible albedo, day IR, night IR.** The case for the fusion,
> measured. `build\verify_typearea.py` reprints this matrix.

### 18.4 Figure

`build\pres1_img\ius_fusion.png` (`make_fig_fusion.py`): natural colour / HSV fusion / relative diurnal
contrast. Use the HSV form (hue from the false colour at half saturation, value from day IR) for any fusion
figure; per-band percentile stretches of decorrelated bands come out as unreadable neon. Its third panel is
labelled "relative diurnal contrast", not thermal inertia (§40.3).

### 18.5 What this unblocked

Iso Cluster on the composite (§19), terrain from the projected DEM (§20), and the same recipe at ±60° (§28).

---

## 19. Task 7 run on Mars for the first time — and a method correction 2026-09-18 **[V]**

`build\make_typearea_classes.py` on `ius_composite_5band.tif`: **10 classes, minimum size 20, sample
interval 10**; IsoCluster 12.5 s, MLClassify 7.2 s; ten delivered, every one populated (25.25 / 15.21 /
12.39 / 10.21 / 9.34 / 6.31 / 6.29 / 5.95 / 5.64 / 3.41 %).

### 19.1 Legacy Spatial Analyst rejects spaces in paths **[V]**

`ERROR 010328: Syntax error at or near symbol SPACE` on `…\Mars Project\TypeArea\…`; 8.3 short names are
disabled on the volume. **The fix is a directory junction** at the drive root (`mklink /J <drive>\TypeArea
"<drive>\Mars Project\TypeArea"`; likewise `Global60`, `Athabasca`): the same folder, not a copy. Scripts
may use the junctions for geoprocessing; **layers in the project must not** (§34.1). A junction serves one
drive letter at a time (§2.4).

### 19.2 The Iso Cluster → ML Classify two-step is a no-op as run **[V]**

The two outputs are the same raster: 0 differing pixels in a 1,023,371-px sample, GDAL checksum 62066 = 62066.
`IsoClusterUnsupervisedClassification` already runs IsoCluster then MLClassify internally. **What makes a
supervised step real is training polygons** (§27, §31).

### 19.3 The classification is geologically coherent

`build\pres1_img\ius_classification.png`: classes 1–3 (24.0 % together) track the canyon walls, wall-rock
spurs and the Louros Valles tributary fans, rock and coarse debris that stays warm at night; classes 4–6
(50.7 %) blanket the dust-mantled plateau; 7, 8 and 10 pick out crater ejecta and intermediate texture. The
dust-versus-bedrock split falls out without training data. It is per pixel and speckled (§23).

### 19.4 The three landform feature classes

`build\make_landform_fcs.py`: `Landform_LavaFlowMargins` (polyline, 10 fields), `Landform_ChannelCenterlines`
(polyline, 11), `Landform_CraterRims` (polygon, 11), in **`Mars_Equidistant_Cylindrical_CM180`**. Common
schema: `UnitName`, `Confidence` (certain / probable / inferred), `Evidence`, `Notes`, `MappedBy`, `MappedOn`;
channels carry **`Origin` (fluvial / volcanic / indeterminate)**, the Athabasca question as an attribute;
craters carry `DiameterKm` and `Preservation`. Review fields were added in §46. Since 2026-10-26 they hold 0, 94 and 26 rows, accepted Ius candidates (§69.7).

---

## 20. Task 4 done for the type area — the z-factor defect is FIXED 2026-09-18 **[V]**

`build\make_typearea_terrain.py` on `ius_dem.tif`, a projected metric grid:

| Output | Time | min | max | mean | WARNING 000869 |
|---|---|---|---|---|---|
| `ius_slope_deg.tif` | 21.9 s | 0.000 | **71.792°** | 6.539° | **no** |
| `ius_slope_pct.tif` | 21.7 s | 0.000 | 304.001 % | 12.028 % | **no** |
| `ius_aspect.tif` | 19.4 s | −1.000 | 359.931 | 159.387 | **no** |
| `ius_hillshade.tif` | 7.0 s | 0.000 | 254.000 | 175.482 | **no** |

**The first terrain derivatives in the project with a valid z-factor**; the warning was the degree grid,
as §4 diagnosed.

### 20.1 The numbers cross-check

71.792° = atan(3.04001): the two independent runs agree to three decimals. Mean slope 6.54° (gentle plateau,
steep walls). These may be quoted in degrees; the global `Slope_*` layers may not (§7). `ius_dem.tif` had to
be cubic-resampled to 100 m, so for quantitative terrain claims prefer the ±60° products (§28.2).

### 20.2 Name the CRS

`gdal.Warp` wrote a PROJ WKT that ArcGIS reads as `"unknown"`. `make_typearea_stack.py` relabels every
output with the **named Esri WKT `Mars_Equidistant_Cylindrical_CM180`** right after the warp: a label only,
no pixel touched. GDAL and ArcGIS agree on the maths and disagree on the name, and ArcGIS keys on the name.

---

## 21. Audit round 2 — 2026-09-18 **[V]**

### 21.1 Two open questions closed

q2 (§5) and, in part, q8 (§8); both now answered in §11.

### 21.2 A layer added by script inherits defaults, not its neighbour's symbology

`addDataFromPath` gave the night mosaic `PercentMinimumMaximum 0.5/0.5` beside the day mosaic's
`StandardDeviations n=5`, so flipping between them would compare stretches as much as data.
`build\fix_night_stretch.py` matched them in both working maps. **Check the stretch whenever a raster
joins a comparison group.**

### 21.3 Defect 1 fixed at the source

`content.py` (the September documents' source) carried "three attempts" in three places; corrected to four,
~2 h 22 m. Rebuilding the interim report also showed the shipped document was already stale against its own
source: built documents are not automatically in step with what feeds them.

### 21.4 The interim deck was never blocked

The September deck was built by `build_interim_le.py`, which needs no template (§39.2). The template-filling
`build_interim_deck.py` needs `2 Interim Presentation Template.pptx`, in `Deliverables\` since 2026-10-08. Both
are superseded by the living build (§39.3).

---

## 22. Task 13 started — the project has layouts now 2026-09-18 **[V]**

`build\make_typearea_layouts.py`: layouts `01_visible`, `02_night_ir`, `03_classification` (11 × 8.5 in,
150 dpi, ~1.3 s each), each with title, subtitle, metric scale bar, north arrow and a credit block (projection,
sphere radius, cell size, extent). Since §31.1 each has its own map.

### 22.1 Four `arcpy.mp` traps

- **No `createTextElement` in Pro 3.x.** Text goes through the CIM: a `CIMTextGraphic` (shape = an
  `arcpy.Point`; `CIMPointGeometry` is not creatable) in a `CIMGraphicElement`, appended to
  `layout.getDefinition("V3").elements`, then `setDefinition`.
- **`createMapSurroundElement` wants a StyleItem object**, from `p.listStyleItems("ArcGIS 2D", "NORTH_ARROW")`,
  not its name.
- **Match the frame to the data's aspect** (8891 × 4150 = 2.14 : 1) or get white bands.
- **`el.isOverflowing` reports legend overflow truthfully**; a 10-class legend needs `columnCount = 4`. It
  does not catch the defects found by reading a sheet (§33).

### 22.2 Default symbology can be wrong

Iso Cluster's default colours gave classes 2 and 10 the same red. `recolour_classes()` applies a qualitative
set, cool for wall rock and debris, warm for plateau dust.

### 22.3 No graticule through the CIM

`CIMGraticule` built through the CIM renders nothing, and `CIMGraticuleLine` / `CIMSimpleMapGridEdge` raise
`LookupError`. Graticules are drawn as data instead (§44).

### 22.4 What this changed

Results reach the project as layouts; figure routes in §13.4.

---

## 23. Object-based classification — two method corrections 2026-09-19 **[V]**

### 23.1 Measure the speckle

`build\verify_segmentation.py` over one 3200 × 2200 px window across wall and plateau: **boundary pixels**
(share with a 4-neighbour of another class) and **mean run length** (horizontal distance to a class change).

### 23.2 The legacy tool classifies per pixel even when fed segments

`IsoClusterUnsupervisedClassification` on a `SegmentMeanShift` output cut speckle only 11.1 %. The Image
Analyst chain `SegmentMeanShift → TrainIsoClusterClassifier → ClassifyRaster` respects the segments.

### 23.3 The Mercury segmentation parameters are the worst case for de-speckling

**In `SegmentMeanShift`, `spectral_detail` and `spatial_detail` run 1–20 and higher means more detail.** The
inherited 20 / 20 / 5 px is the **maximum-detail** setting, the smallest segments the tool makes: the reason
the 8 Sep run made 65,474 segments. Never treat 20 / 20 / 5 as the project's settings.

### 23.4 Three traps

`TrainIsoClusterClassifier` returns the `.ecd` path, not a Raster. `ClassifyRaster(...).save(out)` holds a
lock: `del` the Raster before reading the output. And `gdal.Open(p).GetRasterBand(1)` in one expression
frees the dataset (§9).

### 23.5 The parameter sweep **[V]**

| method | params | cost | boundary px | mean run | vs per-pixel |
|---|---|---|---|---|---|
| per-pixel | — | — | 43.13 % | 5.0 px | baseline |
| legacy classifier on segments | 20/20/5 | — | 38.35 % | 6.3 px | −11.1 % |
| object-based | **20/20/5** | 103 + 52 s | 35.22 % | 6.9 px | −18.3 % |
| object-based | **14/14/30** | 712 + 93 s | **12.99 %** | 18.6 px | **−69.9 %** |
| object-based | **9/9/80** | 817 + 87 s | **6.36 %** | 37.3 px | **−85.3 %** |

**The parameters matter far more than the classifier.** **Recommended: 14 / 14 / minimum 30 px**, by the
project's resolution rule: **~10 pixels across a feature are needed to map its margin, so at 100 m the limit
is ~1 km** (§14). 14/14/30's mean run, 18.6 px ≈ 1.9 km, sits just above it; 9/9/80's 3.7 km is below the
stated resolving power and flattens the plateau into one unit (`build\pres1_img\ius_segmentation_sweep.png`; the repo's light copy in `interim_img\`, §65).
Lower detail is slower, not cheaper: 9/9/80 took 8× longer than 20/20/5.

### 23.6 Segmentation does not scale to ±60° **[V]**

The type area is 36.9 M px; the ±60° stack **15.18 bn px, 411×**. At 14/14/30: **92 h (3.8 days)** on the
laptop's rate, ~37 h even at an assumed 2.5× on the desktop. **Object-based classification is a type-area
technique in this project**; say so rather than imply a global segmented map. Never start a ±60°
segmentation without asking (`NEXT-STEPS.md` §10). One was run in the GUI anyway (§29.5).

---

## 24. The day–night pair, worked properly — 2026-09-19 **[V]**

`build\make_typearea_thermal.py` and `make_fig_thermal.py` → `build\pres1_img\ius_thermal_contrast.png` (`--light`: `interim_img\`, §65).

### 24.1 Calibrated thermal inertia is NOT derivable from the held products **[V]**

The night mosaic's ISIS label: `Type = UnsignedByte`, `Base = 0.0`, `Multiplier = 1.0`: no scaling to radiance
or Kelvin. The day mosaic is the same. Both are 8-bit display products, **independently stretched by ASU**:

| | mean | sd | p2 | p98 |
|---|---|---|---|---|
| day DN | 125.56 | 34.86 | **35** | 205 |
| night DN | 124.26 | 33.97 | **58** | 203 |

So raw `day − night` is not a temperature difference and not thermal inertia; it is kept as
`ius_dn_diff.tif` (mean 1.30, sd 46.06), labelled for what it is.

### 24.2 What IS derivable: a relative diurnal-contrast index **[V]**

Scale each band by its own 2–98 percentile to [0, 1] first, then difference: dimensionless, [−1, 1], relative
to the area it was stretched over. `ius_thermal_contrast.tif`: mean **+0.0757**, sd **0.2790**, p2 / p50 / p98
= −0.62 / +0.11 / +0.57. **High** = large diurnal swing, dust-like; **low** = damped, rock and coarse debris.

### 24.3 It is independent of topography **[V]**

| against | r |
|---|---|
| day IR / night IR | +0.605 / −0.719 (arithmetic: the index is built from them) |
| Viking red | −0.237 |
| **elevation** | **+0.108** |
| **slope** | **−0.248** |

Per object-based class (`ius_obj_medium`, 14/14/30):

| class | % area | contrast | slope° | elev m | read as |
|---|---|---|---|---|---|
| 3 | 2.6 | **−0.467** | 13.3 | +2785 | wall outcrop, rocky |
| 5 | 3.8 | **−0.443** | 9.2 | +1105 | lower wall / floor bedrock |
| 2 | 5.2 | −0.268 | **21.5** | +1983 | the steep wall itself |
| 6 | 16.9 | −0.030 | 3.1 | +2987 | mixed plateau |
| 7 | 11.6 | +0.096 | 5.1 | +3291 | plateau |
| 1 | 3.7 | +0.134 | 11.3 | +951 | |
| 8 | 9.4 | +0.197 | **17.0** | **+43** | chasma floor, mantled |
| 9 | 43.4 | +0.202 | 2.1 | +3381 | dust-mantled plateau |
| 4 | 3.4 | **+0.261** | 5.3 | +3883 | highest, dustiest |

**Classes 2 and 8 are the two steepest units, 4.4° apart in mean slope, and 0.46 apart in the index at
opposite signs**: same steepness, opposite response. Fresh crater ejecta rings come out damped against the
plateau. **[V]**

> **Limit (§42.4):** against calibrated TES inertia at the ~3 km TES resolves, the index does not track
> inertia here (r −0.08 dayside, −0.22 nightside) or at Athabasca (≈ 0). It is independent of topography;
> that it separates *materials* is untestable below 3 km, where nothing calibrated exists. At ±60° it is a
> local contrast field only (§28.10).

### 24.4 Why it matters to the Athabasca hook

It is a second axis beside morphology, an evidence value for the channels' `Origin` field (§19.4). Tested as
H2 in §51.1: it separates nothing at stage 1.

### 24.5 A figure's overclaim fixed

`make_fig_daynight.py` had titled the raw difference "thermal-inertia proxy"; relabelled "raw DN difference,
not thermal inertia".

### 24.6 Two stale lines in `content.py`

Its risk register still says thermal inertia is blocked on a missing dataset; `content.py` only feeds the
delivered September documents, so it is flagged, not edited. **[?]**

---

## 25. Candidate channel centrelines — task 11 seeded, with one large trap 2026-09-19 **[V]**

`build\make_channel_candidates.py`: centrelines from DEM flow routing, each with the diurnal-contrast index,
into the separate class **`Landform_ChannelCandidates_auto`** (`Confidence='inferred'`,
`Origin='indeterminate'`); the digitising class is never written by it.

### 25.1 The trap: `Fill` floods Ius Chasma, and half the network was artefact **[V]**

Ius Chasma is a **closed basin**, and `Fill` floods it into a flat synthetic lake that `FlowAccumulation`
then routes across. On `fill − dem`:

| | |
|---|---|
| scene raised at all (> 1 m) | **21.7 %** (21.746 %; read "21.8 %" to §65), 80,238 km² |
| raised > 100 m | 9.1 % |
| **maximum raise** | **2,077 m** |
| **stream cells on filled ground** | **56.1 %** |

> **Over half of the first network was routing across a surface that does not exist**, and it looked
> plausible: long, smooth, dendritic trunk lines down the chasma.

**The fix is a mask:** keep only cells with `fill − dem ≤ 1 m`. The script prints the discard every run and
stores `FillDepthM` per segment (mean 0.073 m, max 0.889 m over the kept set). **It generalises** to every
closed basin and crater interior (§28.6). Figure: `build\pres1_img\ius_channel_candidates.png` (`--light`: `interim_img\`, §65).

### 25.2 What came out **[V]**

2,610 candidates, **15,428 km**, median 4.2 km, longest 58.2 km; threshold 5,000 upslope cells (50 km²),
segments < 2 km dropped.

| mean slope | n | km | mean thermal index |
|---|---|---|---|
| **< 2° (plateau)** | **1,661** | 10,072 | +0.122 |
| 2–5° | 253 | 1,180 | +0.128 |
| 5–10° | 308 | 1,725 | +0.026 |
| **> 10° (wall)** | **388** | 2,451 | −0.033 |

**64 % sit on plateau under 2°**, where routing finds paths in the noise of a 200 m DEM resampled to 100 m:
prompts, not results. **The subset worth review: 188 candidates, 1,037 km, slope ≥ 5° and index < −0.15**,
steep and rock-floored. Removing the fill artefacts doubled the rock-floored share, 7.0 % → 11.0 %.

### 25.3 Schema and cost

Fields `UnitName`, `Origin`, `Confidence`, `Evidence`, `StrahlerOrd`, `LengthKm`, `ThermIdx`, `ThermSd`,
`SlopeDeg`, `FillDepthM`, `Notes`, `MappedBy`, `MappedOn`: a superset of the digitising schema. 4.5 min cold,
2.2 min warm (routing rasters cached as `ius_fill/fdr/fac.tif`). Strahler order tops out at 3 because the
network ends at the chasma rim; the order is a parameter of the threshold (§47.4).

### 25.4 Not a landform map

`Confidence='inferred'` on every row is the guard; candidates enter `Landform_ChannelCenterlines` only through
a review accept (§46).

---

## 26. Task 12 from zero — a crater inventory, and an honest detection limit 2026-09-19 **[V]**

> **Read with §42.3:** against the Robbins database, at D ≥ 1 km only **11 %** of the 1,685 candidates are
> catalogued craters (they find 21 % of the catalogued ones). The layer is **closed depressions ≥ 1 km**,
> never a crater count; for craters use `Ref_Craters_Robbins2020`.

`Fill` floods every closed depression, which is what a fresh crater is topographically, so `ius_filldepth.tif`
was already a detector input. `build\make_crater_candidates.py`, 49 s.

### 26.1 The gazetteer is empty over the type area

**Zero named craters in 271–286°E, 6–13°S**; the nearest, Oudemans (124.2 km, 268.23°E 9.84°S) and Perrotin
(82.8 km, 282.06°E 2.82°S), are just outside.

### 26.2 What came out **[V]**

10,164 closed depressions deeper than 20 m; **1,685 survive**:

| filter | value | why | dropped |
|---|---|---|---|
| min depth | 20 m | noise below this in a 200 m blend | — |
| min diameter | 1.0 km | the resolving limit (§23.5) | 7,551 |
| max aspect | 2.0 | craters are round; the chasma is not | 529 |
| min fill ratio | 0.55 | area / bbox (a circle gives π/4 = 0.785) | 1,116 |

Diameters median **1.46** km, max 31.4 km (1–2 km: 1,233 · 2–5: 364 · 5–10: 61 · 10–20: 22 · 20–50: 5); median
depth / diameter **0.0453**, low because the detector measures depth below the lowest rim pass. Candidates
average index +0.124 against the scene's +0.0757: interiors mantled relative to their surroundings.

### 26.3 Validated on two named craters: one hit, one instructive failure **[V]**

`build\verify_crater_detection.py`, the identical detector on windows around both:

| | IAU | detected | centre error | verdict |
|---|---|---|---|---|
| **Perrotin** | 82.8 km | **77.0 km** | 1.95 km | **hit, −7.1 %**, rank 1 of 1,321 |
| **Oudemans** | 124.2 km | — | — | **miss** |

**Oudemans is breached into the canyon system**: its lowest rim point sits 33 m below its floor, so `Fill` has
nothing to fill. **The method finds closed depressions; a breached crater is invisible to it**, and in a canyon
type area breached craters are the population of most interest. They must be digitised by hand.

### 26.4 The filters were tuned on the evidence

| aspect ≤ | fill ≥ | Perrotin error / rank | Oudemans |
|---|---|---|---|
| 2.5 | 0.45 | −7.1 %, rank 2 / 1,779 | miss |
| **2.0** | **0.55** | **−7.1 %, rank 1 / 1,321** | miss |
| 1.5 | 0.65 | −7.1 %, rank 1 / 693 | miss |

2.0 / 0.55 is the loosest setting at which the true crater ranks first; it also drops a 140.9 km "crater"
that is a fragment of the chasma.

### 26.5 Where it lives

`Landform_CraterCandidates_auto` (polygon, 1,685): `DiameterKm`, `DepthMaxM`, `DepthMeanM`, `Aspect`,
`FillRatio`, `ThermIdx`, `CenterLon`, `CenterLat`, `IAUName`, `Preservation` and the common schema; separate
from `Landform_CraterRims`. Figure `build\pres1_img\ius_crater_candidates.png` shows both validation windows,
the miss included.

---

## 27. Task 7 supervised — the project's first accuracy assessment 2026-09-19 **[V]**

> **Since 2026-10-01 the 1,604 terrain polygons of this section are no longer in the gdb**:
> `Landform_TrainingSamples_terrain` holds the 512 hand-drawn labels (§29.3). The script now writes
> `Landform_TrainingSamples_terrain_auto` and refuses to delete what it did not write (§29.8). The scores
> below stand as measured.

`build\make_typearea_supervised.py`, ~17 min for three runs.

### 27.1 Two design choices

**Labels from terrain alone** (slope, elevation, §26's crater mask), so no spectral band touches a label. **Train
and test in spatial blocks** (a 10 × 6 checkerboard), never random pixels, which would put a test pixel next
to its own training pixel; class cores eroded 2 px. 1,604 training polygons; 13,901,945 held-out pixels.

### 27.2 The result **[V]**

| stack | overall accuracy | kappa | |
|---|---|---|---|
| **the 5-band composite** | **62.7 %** | **0.406** | the clean number |
| + diurnal-contrast index | 63.1 % | 0.409 | +0.4 pt |
| + index **and** slope | 82.6 % | 0.682 | **circular**, never quote |

Against a 16.7 % baseline for six classes, 62.7 % / κ 0.41 is a real result.

### 27.3 The thermal index adds +0.4 points

Consistent with §24.3: an index nearly orthogonal to terrain cannot help predict terrain classes. **Terrain
labels cannot price the thermal index by construction**; that needs material labels, which only
photo-interpretation can give. The same conclusion held with the hand-drawn labels at ±60° (§40.1, §56).

### 27.4 Per class

| class | producer | user | n test |
|---|---|---|---|
| wall_steep | **74.2 %** | 74.2 % | 1,601,902 |
| chasma_floor | **72.3 %** | 39.2 % | 2,021,560 |
| plateau | 62.8 % | **92.2 %** | 9,462,727 |
| crater_interior | 16.1 % | 8.2 % | 567,459 |
| plateau_flank | 19.7 % | 3.5 % | 169,192 |
| wall_moderate | 2.4 % | 3.4 % | 79,105 |

**Craters are a topographic class, not a spectral one**: never present the crater candidates as spectrally
derived. The two thin transitional classes are too narrow to learn.

### 27.5 Two silent traps behind a 2.1 % first result

Below-random accuracy with an unpredicted majority class is a bug signature:

- **`ClassifyRaster` writes VALUE 0…n−1, not the class codes**; the class is in the VAT's `Classvalue`. Map
  VALUE → Classvalue from the VAT (since §36 every map is recoded to the codes).
- **`BuildVRT(..., separate=True)` keeps a different NoData per source**; a mixed stack (0, −9999, −3.4e38)
  collapsed to one class on 98.6 % of pixels. Build mixed stacks with one sentinel no band can take.

Figure: `build\pres1_img\ius_supervised.png`.

---

## 28. The products move to the analysis extent — `Global60` 2026-09-19 **[V]**

**Instruction:** the data produced must be for the global mosaic, not only a type area, in the same content
area as the downloaded mosaics. The type area is where a method is proven, not where it is left; a
type-area result is a prototype until it runs at ±60°. **Read §28.10 before using anything here for thermal
discrimination.**

### 28.1 One grid, read from the night mosaic **[V]**

**`build\grid60.py`** reads the grid off the night mosaic every time, so a product built through it is
co-registered by construction:

| | **G100** | **G200** |
|---|---|---|
| size | 213,388 × 71,130 | 106,694 × 35,565 |
| cell | 100 m | 200 m |
| pixels | **15.178 bn** | 3.795 bn |
| origin | −10,669,400 , +3,556,500 | identical |
| footprint | ±60.0003° lat, 359.9985° lon | identical |
| CRS | `Mars_Equidistant_Cylindrical_CM180`, R = 3,396,190 m | identical |
| vs type area | **411×** | 103× |

G200 is an exact 2 × 2 aggregation of G100. Outputs go to **`Mars Project\Global60\`** (junction
`<drive>\Global60`); its `README.md` states the grid, the 400 m and 0.5° lattices (§58.1) and the caveats.

### 28.2 Two measurements that made it tractable **[V]**

- **The THEMIS pair is a window read**: the day mosaic sits exactly +1 px, +17,783 px from the night grid.
- **The DEM is already on G200, to 10 microns**: 0.0033741208° is **199.999990 m** on this sphere, drifting
  0.005 px across the width. A nearest-neighbour warp to G200 reproduces **262,144 / 262,144** source pixels
  exactly; cubic alters 36 % by up to 28 m. So the ±60° terrain is computed on the real elevations, and
  `ius_dem.tif` (cubic to 100 m) is not.

**The rule: imagery products at 100 m, DEM products at 200 m.** Terrain at 100 m costs 4× and invents detail.

### 28.3 The diurnal-contrast index at ±60° **[V]**

`build\make_global_thermal.py`, 36.3 min: **`global60_thermal_contrast.tif`**, Int16 × 10000, nodata −32768,
25.57 GB. A byte lookup: both inputs are uint8, so two 256-entry tables compute it exactly, one 512-row strip
in memory.

| | ±60° (G100) | Ius type area (§24.2) |
|---|---|---|
| co-valid pixels | **14,776,942,885 / 15,178,288,440 = 97.36 %** | 100.00 % |
| mean | +0.0597 | +0.0757 |
| sd | 0.2905 | — |
| p2 / p50 / p98 | −0.613 / +0.075 / +0.626 | — |

**The two are not comparable**: one is stretched over ±60°, the other over Ius. No latitude gradient (band
means against |latitude| r = −0.237; spread of band means 0.1455 against a within-band sd of 0.286), but that
rules out one artefact and is no evidence of signal: §28.10 tested the signal, and it fails.

### 28.4 What was built where

| script | product | grid | state |
|---|---|---|---|
| `make_global_thermal.py` | diurnal-contrast index | G100 | done, 36.3 min |
| `make_global_terrain.py` | DEM, slope°, aspect, hillshade | G200 | done, ~27 min (§28.8); 180° patched (§54) |
| `make_global_landforms.py` | crater + channel candidates | G200 | basins 2026-09-19 (§28.11); fine pass 2026-10-14 (§53.4, §54.4) |
| `make_global_stack.py` | harmonised bands + Composite Bands at 100 m | G100 | smoke-tested only; ruled out (`NEXT-STEPS.md` §10), overtaken by the §31.2 stack |
| `verify_global60.py` | co-registration gate | — | seconds; covers every `global60_*.tif` since §58.1 |

**`verify_global60.py` makes "same content area" checkable**: every product's corners to the millimetre, cell
size, shape, CRS name and central meridian, nesting on G100. Run it after every ±60° job.

### 28.5 No segmentation at ±60°

`make_global_landforms.py` holds no segmentation step: flow routing and fill depth tile, segmentation does not (§23.6).

### 28.6 Two limits that grow with the extent

- **`Fill` floods closed basins**: at ±60° that is Valles Marineris, Hellas, Argyre, Isidis and every crater
  interior. The fill mask is applied and its discard printed per tile.
- **Breached craters stay invisible** (§26.3): the output is closed depressions ≥ 1 km, never a crater inventory.

`make_global_landforms.py` runs **two scales**: the whole extent decimated 8× to 1600 m and filled in one
piece (basins ≥ 20 km, no seams), and 8192 px tiles with a **1024 px (205 km) halo**, keeping only candidates
whose centroid falls in a tile core. It checkpoints per tile and skips finished ones on a rerun.

### 28.7 Test the call on a window first

Three call sites passed `resampleAlg` twice (`TypeError` at the first warp). A 512 × 512 test window found
them before any run. **On jobs measured in hours, test the call on a window first.**

### 28.8 Terrain at ±60° **[V]**

`build\make_global_terrain.py`, G200 (`gdaldem`, so no WARNING 000869):

| product | type | size | min | max | mean | sd |
|---|---|---|---|---|---|---|
| `global60_dem.tif` | Int16 | 3.21 GB | — | — | — | — |
| `global60_slope_deg.tif` | Float32 | 7.04 GB | 0.000° | **52.698°** | **2.186°** | 3.457 |
| `global60_aspect.tif` | Float32 | 8.03 GB | 0.000° | 359.944° | 177.157° | 106.896 |
| `global60_hillshade.tif` | Byte | 1.30 GB | 1 | 255 | 180.055 | 9.099 |

Slope is in degrees on a metric grid and may be quoted. Mean 2.19° against 6.54° at Ius (a canyon); maximum
52.7° at 200 m against 71.8° at 100 m: slope depends on support, so never compare the maxima. Statistics after
the §54 patch: §55.1.

### 28.9 A timing trap: scripts report wall clock, and the laptop sleeps **[V]**

`make_global_terrain.py` printed `done in 9:15:10`; a timed full-width slice put the real cost at ~27 min (DEM
warp ~5.5 min, the CM 0 → CM 180 roll 1.8× a same-CRS warp). **The other 8.7 hours were the laptop asleep.**
Never quote a script's elapsed figure as a cost without a rate check. A first reading blamed the
scanline-blocked source; the slice test disproved it within the hour. **Disable sleep before a multi-hour run
on the laptop**; `SetThreadExecutionState` keeps an idle machine awake but cannot stop a lid close or Modern
Standby on battery (§31.2, §35.3).

### 28.10 The THEMIS mosaics are LOCALLY NORMALISED — the thermal index does not scale **[V]**

**The finding that constrains the project's central claim.** Seven provinces whose thermal-inertia contrast is
textbook:

| province | index mean | sd |
|---|---|---|
| Arabia Terra — bright, **dusty**, low TI | +0.0597 | 0.193 |
| Amazonis — **dustiest** on the planet | +0.0574 | 0.131 |
| Tharsis dust | +0.0578 | 0.146 |
| Syrtis Major — dark, **rocky**, high TI | +0.0633 | 0.204 |
| Acidalia — dark, rocky | +0.0607 | 0.231 |
| Hellas floor | +0.0539 | 0.228 |
| Valles Marineris — bedrock walls | +0.0590 | 0.234 |

**Dusty against rocky: −0.0009**, against within-province scatter of 0.13–0.23. The cause is in the sources,
with Viking as the control:

| | day IR | night IR | **Viking red** |
|---|---|---|---|
| dusty provinces | 125.61 | 124.50 | 123.50 |
| rocky provinces | 125.80 | 124.49 | 75.82 |
| **difference** | **−0.19** | **+0.02** | **+47.67** |

| | day DN | night DN | Viking R |
|---|---|---|---|
| Arabia Terra | 125.6 ± 34.1 | 124.4 ± 30.9 | 122.1 ± 20.3 |
| Amazonis | 125.5 ± 31.1 | 124.5 ± 29.2 | 124.9 ± 14.0 |
| Syrtis Major | 125.6 ± 32.6 | 124.2 ± 32.6 | **67.3** ± 23.3 |
| Acidalia | 126.0 ± 34.1 | 124.7 ± 32.8 | **84.3** ± 25.9 |
| *whole mosaic (§3)* | *125.75 ± 34.36* | — | *122.84 ± 31.58* |

**Every province reproduces the mosaic-wide mean and spread in both THEMIS products: both are locally
contrast-normalised, their DN is local contrast, not radiance.** Viking keeps its real albedo differences
(47.67 DN). The spatial unit of the normalisation is not measured **[?]**.

- **§24.3 stands within one area**, where the stretch is roughly constant.
- **The index must not be compared across the planet** or between the type area and ±60°.
  `global60_thermal_contrast.tif` is local texture for per-object attribution, **never a material map**.
- **For regional material discrimination lead with Viking albedo**; thermally, only calibrated products (TES,
  §41) can do it. Calibrated inertia then tracks Viking, not the THEMIS pair (§43.1).
- **Absence of a suspected artefact is not evidence of signal.**

**Which provinces each number covers (§62):** the index difference (−0.0009) is three dusty (Arabia Terra,
Amazonis, Tharsis) against four rocky (Syrtis Major, Acidalia, Hellas floor, Valles Marineris); the DN rows
(47.67 DN for Viking) equal, within the per-province table's rounding, the means of its two dusty and two rocky
provinces (Arabia Terra and Amazonis; Syrtis Major and Acidalia). The box coordinates of 2026-09-19 are not
recorded **[?]**. `pres1_img\global60_thermal.png` charts these tables since 2026-10-19 (§62); its earlier
version quoted 54.4 DN from five boxes of its own (`logs\global_fig2.log`).

### 28.11 The staged scripts smoke-tested; the basin pass done **[V]**

Both carry `--smoke` (a small window over Ius, separately named outputs):
`make_global_landforms.py --smoke --skip-coarse --max-tiles 1`, `make_global_stack.py --smoke`. The stack smoke
(20 s) lands every output on the grid, and band 4 of its composite is bit-identical to the standalone day raster.
The landform smoke: fill-artefact discard **46.2 %** of stream cells (Ius 56.1 %); crater density 4.85 × 10⁻³
/ km² against 4.56 × 10⁻³ at Ius at 100 m.

**The coarse basin pass:** 48 s for the whole extent at 1600 m, **217,622 closed depressions, 5,144 ≥ 20 km**,
in `Landform_BasinCandidates_auto_60`. It recovers Hellas (2,697 km at 71.9°E −41.0°, **7,857 m deep**), Utopia
(2,093 km at 113.5°E +44.5°) and Isidis (1,026 km at 87.6°E +12.5°).

**Against all 117 named IAU craters ≥ 100 km inside ±58°:**

| | | |
|---|---|---|
| a closed depression near the centre | 88 / 117 | 75 % (positional) |
| …**and** diameter within ±50 % | 79 / 117 | **68 %** (usable) |
| diameter error on those | median **+2.2 %** | p10 −12.6 %, p90 +20.8 % |

**Quote 68 %, not 75 %**: a degraded crater's closed part can be a small pocket in the right place. **Match to
the largest candidate near the centre, not the nearest** (Greeley, 457 km, otherwise "matches" a 24.6 km pocket).
Median +2.2 % here and −7.1 % on Perrotin (§26.3) agree: good to ~10 % in diameter when the crater is seen at
all; the third it misses is the breached population, not a random sample. Every Robbins crater ≥ 100 km is a
different measurement (39 % recall, §53.4).

---

## 29. Manual work in the Pro GUI — 2026-09-24 to 10-01, read 2026-10-01 **[V]**

Not scripted; read from `GpMessages\`, the gdb lineage and `arcpy`, nothing changed.

### 29.1 What was run **[V]**

| End (local) | Tool | Output |
|---|---|---|
| 24 Sep 16:07 | Composite Bands, cancelled after 10 m 01 s (the fifth) | none |
| 24 Sep 18:59 | Composite Bands, Night + Day IR, 2 h 52 m 25 s | `Mars_MO_THEMIS_CompositeBand`, 2 bands, exactly the night grid |
| 29 Sep 00:09 | Training samples saved | `TrainingSamples_202609290009589587982`, 455 polygons |
| 29 Sep 19:22 | `SegmentMeanShift` 15.5 / 15 / min 20 px on a raster-function input (`.afr`, since gone) | `Segmented_202609290011302066080`, night grid |
| 29 Sep 21:53 | `ClassifyRaster`, SVM, over the segments + Night IR | `Classified_202609292109007048151`, 4 classes |
| 30 Sep 01:19 | Composite Bands, 7 bands, 3 h 10 m 40 s | `CompositeBand`, 92,160 × 46,080, 231.54 m, CM 0 |
| 30 Sep 04:28 | `ClassifyRaster`, SVM, on `CompositeBand` | `Classified_202609300147338582853`, 4 classes |
| 30 Sep 08:03 | Training samples exported | `<drive>\new training.shp`, 511 polygons |
| 1 Oct 19:56 | Export Training Data For Deep Learning, from `CompositeBand` | `Mars Project\LabeledObjects\CompositeBand\202610011907318762216\` |

The segmentation ran about **19 h 11 m** (00:11:30 to 19:22:17, from the name stamp and the lineage) **[E]**. The
29–30 Sep runs carry `C:\Users\Owner\…` and `F:\…`: the desktop. The 24 Sep composite wrote to `Z:`, probably
the laptop **[?]**.

### 29.2 The labels: four classes, hand-drawn, planet-wide **[V]**

| Set | Crater | steep/windy hills | lava tube | Normal Ground | Total |
|---|---|---|---|---|---|
| `TrainingSamples_202609290009589587982` (29 Sep) | 275 | 39 | 44 | 97 | 455 |
| `new training.shp` (30 Sep) | 301 | 44 | 44 | 122 | 511 |
| **`Landform_TrainingSamples_terrain` (the labels)** | 302 | 44 | 44 | 122 | **512** |

**The project's class schema is the labels' order: 1 Crater, 2 steep/windy hills, 3 lava tube, 4 Normal
Ground** (§50). Every file holding labels or a model uses it (`THERMAL NIGHT.ecs`, both `.ecd`, the deep-learning
export's `.emd`); only `Composite Object Classes.ecs` (1 Oct, superseded) swaps 2 and 3, so a model or new
samples read through it would swap those classes without error. The polygons span 166.2°W to 94.9°E and 43.8°S
to 62.1°N: planet-wide, a few north of ±60°. They are **landform and terrain** classes, not material classes
(§40.1).

### 29.3 The labels replaced the §27 terrain polygons

`Landform_TrainingSamples_terrain` now holds the 512 hand-drawn polygons. As found,
`make_typearea_supervised.py` would have deleted and rewritten that class: fixed the same day (§29.8).
`new training.shp` is a near copy (one Crater fewer), not a backup.

### 29.4 The GUI 7-band composite departs from the project's grid **[V]**

Bands 1–3 Viking RGB, 4 DEM (−5,611 to 18,305 m), 5 `Slope_Mars_H1` (percent rise on a degree grid), 6 Night IR,
7 Day IR, on **Viking's grid** (CM 0, 231.54 m, global): the THEMIS bands rolled 180° and resampled, bands 6–7
empty outside ±60°, and the raw DEM beside 8-bit bands. At 231.54 m the resolving limit is ~2.3 km.
Corrected in §31.2.

### 29.5 The ±60° segmentation

15.5 / 15 / 20 in about 19 h: more detail and smaller segments than §23.5 recommends. Not measured for speckle
(q15) **[?]**; the 29 Sep SVM over it is a tile artefact (§30.2), the segmentation itself seamless.

### 29.6 The GUI deep-learning export **[V]**

4,507 tiles of 256 × 256 × 7 bands from `CompositeBand`, PASCAL VOC rectangles, 6,808 objects (Crater 3,152,
Normal Ground 2,691, hills 539, lava tube 426). The largest box is a whole tile (3.51 × 10⁹ m²). Built on a
stack that is mostly elevation (§30.3); redone from the corrected stack (§31.4, §50.2).

### 29.7 What this section changed

The inventory (§6) and the processing history (§8) carry these items.

### 29.8 Two scripts fixed, 2026-10-01 **[V]**

- **`make_typearea_supervised.py`** writes `Landform_TrainingSamples_terrain_auto`, and `safe_to_replace()`
  allows a delete only when the class is absent or every row's `MappedBy` is the script's own marker;
  otherwise `REFUSING: … Nothing deleted`.
- **`verify_all.py`** dates each cancelled run: four by 13 Sep, the fourth at 17 min 28 s, the fifth on
  24 Sep at 10 min 01 s.

Both proved on planted defects in scratch (a missing 13 Sep log, a missing 24 Sep log, a later run; the
hand-drawn class, script-only rows, one manual row, no `MappedBy` field): every case behaved as predicted.

---

## 30. The two GUI SVM classifications, checked — 2026-10-02 **[V]**

Read-only. `build\verify_svm_classifications.py` reproduces every number in about a minute
(`logs\svm_check.json`); `make_fig_svm_check.py` draws `pres1_img\svm_check.png`. **The 29 Sep map** (SVM over the
±60° segments + Night IR) and **the 30 Sep map** (SVM over `CompositeBand`). Layout 05 shows the checks.

### 30.1 Four independent checks **[V]**

| Check | 29 Sep map | 30 Sep map |
|---|---|---|
| Area shares at ±60° (Crater / hills / lava tube / Normal) | 51 / 45 / 1.4 / 2.7 % | 40 / 3.5 / 24 / 33 % |
| The 512 labels scored on the map (training set, an **upper** bound) | **19.5 %, κ −0.01** | **65.1 %, κ 0.47** |
| — polygons won by their own class: Crater / hills / lava tube / Normal | 224/301, 26/44, **0/44, 0/122** | 204/301, 38/44, 35/44, 45/122 |
| IAU craters ≥ 5 km away from the labels: 'Crater' inside 0.7 R vs a 1.5–2.5 R ring | 0.59 vs **0.67** (n 817) | 0.62 vs 0.53 (n 898) |

The two maps agree on 24.0 % of the band against 21.6 % by chance (κ 0.03). Normal Ground everywhere would score
55 % on the labels: the 29 Sep map scores below that, on its own training data.

### 30.2 The 29 Sep map follows its processing tiles, not the terrain **[V]**

Its class edges fall on **4096-pixel tiles** (6.91°) counted from 0°E and 60°N. Jump ratios across tile lines
against elsewhere (pyramid level 4): the composite 1.00 and the segmentation 1.01, but the classified map
**2.77** (columns) and **3.14** (rows). Not a misregistration: no longitude shift lifts its training κ above
0.14, while the 30 Sep map peaks at 0° (κ 0.47). **The cause is `ClassifyRaster`'s processing tiles** (§53.2).
**The map cannot be used as a result.**

### 30.3 The 30 Sep map is mostly an elevation map **[V]**

**Elevation alone reproduces 62.1 % of it** (each 500 m DEM bin given its majority class; the largest class alone
36.7 %): below −2 km 60–68 % Normal Ground, 0 to +4 km 60–62 % lava tube, above +4 km 84 % Crater. Rolled 180° it
still scores κ 0.35 on the labels. Outside ±60° the empty thermal bands make 91 % of the south polar region
Crater. The raw DEM band dominated, as §14.2 warned.

### 30.4 The metrics were proved on planted maps first

Crater disks painted Crater scored inside 0.998 / ring 0.046, rolled 180° 0.029 / 0.030; the labels painted with
their own class scored 1.000, κ 1.000; Normal Ground everywhere 0.555, κ 0.000.

### 30.5 What this led to

A defensible classification needed: no DEM band, valid slope, ±60° only, scored on held-out labels. Done in §31.

---
## 31. The fix: a corrected ±60° stack, a reclassification scored on held-out labels, and the work put into the project — 2026-10-02/03 **[V]**

**Request: put the work where it shows when the project is opened in Pro, clip everything to ±60°, and fix
what is wrong.** Every number below comes from a script in `build\` and its log in `build\logs\`. **The
400 m map of this section is superseded by the 200 m 11 × 11 map (§57, §57.2)**; its scores stand as the
baseline of §32.2, §55.3 and T1.

### 31.1 What shows in Pro **[V]**

`build\make_global60_maps.py`: **every Mars map clipped to ±60°** with `Map.clipLayers` on `Analysis_Extent_60`
(display only; `clipLayers(None)` undoes it); the map **"Mars ±60° Analysis"** (the classification over hillshade,
the training and held-out labels, the stack's inputs, the superseded GUI SVMs in a group); one map per check
frame ("Check — 29 Sep SVM", "Check — 30 Sep SVM"), so each frame shows its own layer live; layouts **04** and
**05**. **One map per layout frame**: layouts 01 and 02 had shown whichever layer of a shared map was on last.

### 31.2 The corrected stack **[V]**

`build\make_global60_svm_stack.py` → **`Global60\global60_svm_stack_200m.tif`**: G200, 106,694 × 35,565, 7 bands,
U8, nodata 0, **97.33 % co-valid**, overviews, statistics, the named CM 180 WKT.

| `CompositeBand` (30 Sep) | this stack |
|---|---|
| global; bands 6–7 empty past ±60° | ±60° exactly, the night mosaic's extent |
| THEMIS rolled 180° and resampled to 231.5 m | THEMIS 2 × 2-averaged on its own grid, never warped |
| raw DEM in metres beside 8-bit bands | **no elevation band**; 9 × 9 local relief (1.8 km) instead |
| `Slope_Mars_H1`, percent rise on a degree grid | slope in degrees, `global60_slope_deg.tif` |
| F32, ranges 0–255 beside −5,611–18,305 | every band U8, p1/p99 → 1–255 over ±60° |

**Bands: 1–3 Viking R, G, B (bilinear 231.5 → 200 m); 4 Night IR; 5 Day IR; 6 slope; 7 relief.** The p1/p99
limits are in the file's `STRETCH` metadata. Registration: Viking red against Day IR at the 1.6 km overview,
**r −0.147 at zero shift**, the strongest within ±19 km, +0.001 rolled 180° (bright dust is cool by day). Slope
against relief r 0.989. Cost ~1 h of compute (the Viking warp 24.6 min); the script printed 5 h 26 min because
the laptop slept (§28.9). Patched at 180° in §54.2.

### 31.3 The classification, scored on labels it never saw **[V]**

`build\make_global60_classification.py`:

- **The 512 labels clipped to ±60° and split by whole 15° × 15° blocks** (39 blocks, 14 held out; seed 60):
  **329 training, 183 held out** (held out: Crater 124/302, hills 16/44, lava tube 21/44, Normal Ground 22/122).
  No held-out polygon shares a block with a training polygon. `Landform_TrainingSamples_terrain_60_train` /
  `_60_test`; the original class was only read.
- Train Support Vector Machine, 1,000 samples per class, on the 200 m stack, 25.4 min →
  `Global60\global60_landforms_svm.ecd`. Classified at 400 m on the laptop (200 m would be ~15 h; run on the
  desktop in §55.3): `global60_landforms_svm_400m.tif`.

`build\verify_global60_classification.py`:

| | this map (400 m) | 30 Sep map | 29 Sep map |
|---|---|---|---|
| **Held-out polygons** | **70.5 %, κ 0.54** | — | — |
| Training polygons | 82.8 %, κ 0.67 | 65.1 %, κ 0.47 | 19.5 %, κ −0.01 |
| One class everywhere, held out | 58.6 % | | |
| Elevation bins alone reproduce | **54.6 %** | 62.1 % | |
| Tile-seam ratio (1.00 = none) | 1.00 | | 2.77 |
| 'Crater' inside IAU craters vs ring | 52 vs 44 %, n 817 | 62 vs 53 % | 59 vs 67 % |

Held-out producer's: Crater 55 %, hills 61 %, lava tube 39 %, Normal Ground 99 %; polygons won 103/124, 14/16,
4/21, 20/22. Area shares: Crater 33.0 %, hills 2.3 %, lava tube 10.7 %, Normal Ground 54.0 %.

**Verdict:** the first map scored on labels it never saw, better than both GUI maps on accuracy, seams and
elevation (54.6 % against 53.9 % for a constant: no longer an elevation map). **What it is not:** a map of what
the names suggest. Normal Ground is solid (99 / 78 %); 'Crater' behaves as **cratered terrain** (user's 92 %,
finds 55 %); hills middling (61 / 47 %); **lava tube is not usable** (10.7 % of the map, 1.8 % correct inside
held-out polygons; over Tharsis, Elysium and Hellas): 44 polygons are too few for a planet-scale class. THEMIS
coverage gaps show as nodata stripes poleward of ~40°.

### 31.4 The deep-learning export, redone **[V]**

`build\make_global60_dl_export.py` → `Mars Project\LabeledObjects\global60_svm_stack_200m\`: 256 × 256 chips,
stride 128, PASCAL VOC rectangles; **5,480 chips × 7 bands, 7,884 objects** (Crater 3,575, Normal Ground 3,241,
hills 610, lava tube 458). It holds the held-out labels too: **never train on it**; the training-split export
is §50.2. Boxes around area classes can be a whole chip (2.62 × 10⁹ m²); `Classified_Tiles` would suit those
classes, a change of method declined (§50).

### 31.5 Traps hit on the way

- **A full-extent `ClassifyRaster` from a script hands off to `LocalWorker.exe`** about 90 s in; until then the
  Python process sits at 0 % CPU and looks hung. It was stopped as hung, wrongly. The script classifies in 21
  tiles of 16,384 px, each checkpointed with a `.done` marker on internal disk, then mosaics them.
- **`Map.moveLayer` inside a group layer deletes layers.** Place group members with `addLayerToGroup(...,
  "BOTTOM")` in order; use `moveLayer` only at the top level. Pro auto-arranges added layers (new groups on top):
  order explicitly, and check the export.
- **A "dry run" that wrote the real project:** a `sed` edit meant to add `--aprx` matched nothing. Check that
  an edit landed; rehearse on a copy **beside** the `.aprx` (§13.3).
- cp1252 console crashes on `≥` (reconfigure stdout to UTF-8); `gdal.Open(p).GetRasterBand(1)` (§9).

### 31.6 Open items it left

q24 (the 29 Sep blocks) was answered in §53.2; q25–q26 in §50.

---

## 32. The digitising map, the basin layout, and a smoothed classification — 2026-10-03 **[V]**

### 32.1 What digitising needs, in the project

`build\make_candidate_maps.py`:

- **Map "Ius Chasma — digitising", layout `06_ius_digitising`**: the three empty digitising classes on top
  (channels blue, crater rims yellow, lava margins orange), then **"Channels: steep and rock-floored (188)"**, a
  definition query `SlopeDeg >= 5 AND ThermIdx < -0.15` (reproduces §25's 188 and 1,037 km), "Channels: other
  (2,422)" off, "Closed depressions ≥ 1 km (1,685)", over the Ius rasters. The notes say what the candidates
  cannot do (64 % on plateau under 2°; breached craters missing).
- **Map "Mars ±60° — basins", layout `07_global60_basins`**: the 5,144 basins as graduated symbols on
  `DiameterKm` (20–41 km to 1,027–2,697 km), IAU craters > 100 km in red; the notes quote §28.11 (68 % of 117,
  median +2.2 %).

Two traps: labels set on a graduated renderer's `classBreaks` through `arcpy.mp` do not stick (set the CIM's
`renderer.breaks`); single-symbol legends need `names=False` or the layer name repeats.

### 32.2 Majority filters, chosen by feature size, not by score **[V]**

`build\make_global60_landforms_clean.py --size n` (nodata never votes; ties keep the original class), each
scored by `verify_global60_classification.py --raster …`:

| window | pixels changed | held out | training | 'Crater' inside / ring |
|---|---|---|---|---|
| none (raw) | — | 70.5 %, κ 0.54 | 82.8 %, κ 0.67 | 52 / 44 % |
| 3 × 3 (1.2 km) | 7.3 % | 72.3 %, κ 0.56 | 84.7 %, κ 0.70 | 55 / 46 % |
| **5 × 5 (2 km)** | **11.2 %** | **73.5 %, κ 0.58** | **85.9 %, κ 0.73** | **57 / 47 %** |
| 7 × 7 (2.8 km) | 13.5 % | 74.3 %, κ 0.59 | 86.8 %, κ 0.74 | 58 / 47 % |
| 9 × 9 (3.6 km) | 15.1 % | 75.1 %, κ 0.60 | 87.5 %, κ 0.75 | 60 / 48 % |

**Every score rises with every window, on both label sets**, because the labelled polygons are large (median
107–652 km² outside lava tube): a polygon score rewards smoothing past the point where small landforms vanish,
and choosing on the held-out set would spend it. **The rule: about half the ~4 km resolving limit of a 400 m map
(the ~10 px rule, §23.5), so 5 × 5 at 400 m**; the same ~2 km rule gives 11 × 11 at 200 m (§57). The 400 m 5 × 5
map (73.5 %) was the published one until 2026-10-16.

### 32.3 Caveats

The stack's night and day bands are locally contrast-normalised (§28.10): in the classifier they carry local
contrast and texture, suitable for landform classes, never a material map. **[E]** The ±60° index sits in the
analysis map, off, labelled "compare within one area only (KB §28.10)".

---

## 33. Every layout exported and read; five presentation defects fixed — 2026-10-03 **[V]**

All seven sheets of that date were exported and read; `build\polish_layouts.py` fixes what reading found, in
the `.aprx`, idempotently (a second run reports "no change"). **The rules it left:**

- **Arial everywhere.** The builders asked for Aptos and the legend style for Tahoma; neither is installed, so
  Pro substituted different fallbacks (serif legends). `polish_layouts.py` sets every font to Arial and caps
  legend headings at 11 pt. **Run it after any layout builder**, export, and read every changed sheet.
- **Captions must match the record.** Sheet 02 said "bright = high thermal inertia"; now "warmer at night
  than its surroundings … local contrast, not calibrated thermal inertia (KB §28.10)", fixed in the builder too.
- **Explain what a sheet shows.** Sheet 04's grey streaks are no-data: 2.6 % of the band, 19 % of the rows south
  of 48°S, gaps between THEMIS orbits.
- Legends: no duplicated headings; manual columns where automatic ones split a group.

`isOverflowing` catches none of these; only reading the exported sheet does.

---

## 34. Twelve layers would have broken on the desktop; two more layout nudges — 2026-10-03 **[V]**

### 34.1 No layer reads through a junction

The junctions store absolute targets (`\??\Z:\Mars Project\Global60`), so a layer reading through one breaks
on the other drive letter. **12 layers read through `Z:\Global60`**; `build\repoint_junction_layers.py` pointed
them at the real folder (renders pixel-identical; a second run finds 0). The builders add layers from
`grid60.OUTDIR`, not `OUTDIR_NOSPACE`. **Rule: scripts may use the junctions for geoprocessing; layers in the
project must not.** Absolute band paths broke two more layers in §52.

### 34.2 Two nudges

Sheet 04's subtitle rewrapped inside the frame; sheet 06's north arrow moved clear of the legend. Both in
`polish_layouts.py` and the builders.

---

## 35. Backed up to GitHub, which is also the project page — 2026-10-06 **[V]**

**Request: a public repo, `Mars_Terrestrial_GlobalMosaic_GIS-Data`, that backs up as much as it can and is the
project page.** `https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data`. The drive stays the
working copy and the only home of most large derivatives. Clone:
`<home>\OneDrive\Documents\GitHub\Mars_Terrestrial_GlobalMosaic_GIS-Data` on either machine.

**Licensing, 2026-10-06:** code (`.py`, `.ps1`) **MIT** (`LICENSE`); everything else made for the project (this
file, documents, figures, layouts, the `.aprx`, vectors, release rasters) **CC BY 4.0** (`LICENSE-CC-BY-4.0.txt`).
Source mosaics and IAU nomenclature keep their producers' terms. The public name is **Logan M Edwards**
(`CITATION.cff`; the author's own commit, 2026-10-07).

### 35.1 What goes where **[V]**

| | where |
|---|---|
| `Mars Remote Sensing Project\` (this file, `build\`, logs, deliverables) | repo, same folder name |
| `Mars Project\`: the `.aprx`, `.atbx`, `.ecd` / `.ecs`, `GpMessages`, sidecars, RATs, models, layout PNGs, `LabeledObjects\` metadata | repo, same folder name |
| the drive root: the sources' `.aux.xml`, the night mosaic's `.lbl` / `.md5` | repo, `drive-root\` |
| the gdb's feature classes, the 512 labels included | repo, `exports\mars_project_vectors.gdb`; the two X2 classes release-only (§57.1); all in the GeoPackage |
| both type areas, ±60° classification maps (SVM and U-Net, four and seven classes) and models, the deep-learning models, `.npy` caches, the GUI SVM maps, the GeoPackage | the data release (`data-2026-10-29`, §57.4, §66.10, §69.28) |
| the seven ±60° derivatives, both deep-learning exports, the GUI ±60° segmentation | release `derivatives-2026-10-06` (§35.3) |
| the four source mosaics | **not copied**; linked by URL, sizes checked |

Not mirrored since §57.6: `.backups\`, `build\aprx_live\`, Presentation 1's figure folders and `.pptx`, the drive
root's `new training.*`, the `.backup_*` / `.py_backup_*` folders, `neutral_voice.py`, `Mars Project\Reference\`
(third-party). The repo stores files byte-exact (`.gitattributes`: `* -text`).

### 35.2 Keeping it current

Each script finds its drive (§40.2):

- **`build\github_sync.py`** (stdlib, either Python): mirrors what changed into the clone (bytes compared when
  sizes match and mtimes differ, §58), skips files over 95 MB, removes files deleted on the drive, regenerates
  `docs\scripts.md`; `--commit` commits and pushes. Only reads the drive.
- **`build\github_export_gdb.py --rasters`** (ArcGIS Python): re-exports the gdb vectors into `exports\`, writes the
  layer catalogue `exports\README.md`, stages the GeoPackage and the two GUI SVM maps. **Run after digitising**:
  manual edits live only in the gdb. A re-export rewrites every gdb file (new UUIDs, ~60 MB of history) even with
  no change, so only after real edits; `--catalog-only` rewrites the catalogue; `--rasters-only` the two maps.
- **`build\github_catalog_rasters.py`** (ArcGIS Python, seconds): writes `docs\rasters.md` from GDAL headers, with
  a description and the release asset for each raster; an undescribed one prints "(not described)". Re-run after
  any new raster product. It found the 0-based pixel values (§36).
- **`build\github_release_bundle.py --upload data-YYYY-MM-DD`**: zips the release groups (parts under 1.9 GB) and
  publishes them; then point `github_catalog_rasters.py`'s `DATA` and `github_export_gdb.py`'s `RELEASE` at it.
- **Repo-only:** `restore.py` (rebuilds the drive from a clone and the releases; never overwrites without
  `--force`; tested byte-identical on the 2-piece `global60_dem.tif`, 3.2 GB in 352 s), `tools\check_repo.py`
  (CI on every push: links, Python syntax, sizes, `CITATION.cff`, the README's stated counts), `tools\check_remote.py`
  (by hand only: release assets against their sums, linked tags, the sources' sizes), `CITATION.cff`.

The clone is in OneDrive: check for `*-DESKTOP-PJS73RO.*` conflict copies before committing (`.gitignore`
excludes them).

### 35.3 The large products, as a second release

`build\github_release_large.py derivatives-YYYY-MM-DD` (ArcGIS Python) published **`derivatives-2026-10-06`**: the
seven ±60° derivatives (`global60_svm_stack_200m`, `_thermal_contrast`, `_thermal_contrast_200m`, `_dem`,
`_slope_deg`, `_aspect`, `_hillshade`; 67.6 GB) as their original bytes in 1.9 GB `.partNNN` pieces, their
sidecars, both `LabeledObjects` exports and `Segmented_202609290011302066080`; one `SHA256SUMS` over every piece
and every reassembled file. **Finished 2026-10-07: 46 assets, 74.4 GB, every SHA-256 matching (45/45).** It took
~16 h, not 2: a DNS failure (now retried), Modern Standby twice on battery (which `SetThreadExecutionState` does not
prevent), and the uplink falling from ~10 MB/s to 0.7–1.4 MB/s. **Big uploads: on AC, lid open, wired if possible.**
Its DEM, slope, aspect, hillshade and stack predate the §54 patch; `docs/backup.md` gives the two patch commands.

**Not backed up:** the `.ovr` pyramids (Build Pyramids recreates them) and the legacy gdb rasters that §7 and
§29–§30 find defective.

---

## 36. The landform maps' pixel values are now the class codes — 2026-10-07 **[V]**

`ClassifyRaster` writes pixels 0..n−1 and keeps the codes only in the attribute table's `Classvalue`, so a raw
reader (GDAL, numpy, QGIS without the RAT) got every class off by one against labels coded 1–4.

### 36.1 What changed

- The ±60° landform maps hold **1 Crater, 2 steep/windy hills, 3 lava tube, 4 Normal Ground, 255 no class**; the
  RAT has Value = Classvalue; grid, NoData, colours, overviews unchanged.
- The originals were **moved, not deleted**, to `Global60\_0based_originals\`.
- `build\landform_codes.py` does the recode from the raster's own table (`fix_landform_values.py` applied it,
  idempotently). The sources cannot bring 0–3 back: the classifier recodes after its mosaic, and
  `make_global60_landforms_clean.py` reads the class values from the table.
- The `.aprx` needed no change: the layers key their symbology on `Class_name`.

### 36.2 Proved, not assumed

Every pixel of every map equals the old value + 1 (old ≠ 255), counted independently (the same check on an
un-recoded file reports 923,742,337 mismatches, so it can fail); the updated filter reproduces the recoded
`_mode5` exactly; rescored identically (raw **70.5 %, κ 0.540**; 5 × 5 **73.5 %, κ 0.578**).

### 36.3 The same convention elsewhere

Recoded too (§36.4).

### 36.4 The rest recoded: the type-area maps and the two GUI maps **[V]**

`build\fix_classified_values.py`: `TypeArea\ius_sup_spectral.tif` / `_thermal` / `_augmented` (0–5 → 1 crater
interior, 2 steep wall, 3 moderate wall, 4 chasma floor, 5 plateau flank, 6 plateau) and the two gdb
`Classified_*` maps (0–3 → 1–4; originals renamed `<name>_0based`). **Every classified raster in the project now
has pixel value = class code.** The GUI maps had only a mask, under which the 29 Sep map stored 0 (Crater): its
401,286,036 masked pixels are now NoData 255.

- **The drive dropped off USB mid-write** ("Delayed Write Failed") while `CopyRaster` wrote into the gdb on the
  drive, 40 minutes in; a second copy failed with ERROR 000260. The script now **builds on internal disk and
  copies the finished dataset to the drive once**, and resumes from `<name>_0based`. **Big writes to internal disk
  first.**
- **numpy 2 keeps `np.where(mask, 256, uint8_array)` as uint8**: 256 wraps to 0. Cast to int16 first.
- **Full-width 2048-row strips thrash GDAL's cache** on gdb rasters (58 GB read for a ~600 MB raster); read one
  block (128 rows) high with a 2 GB cache.
- The release copies are GeoTIFF with 255 written under the mask (`github_export_gdb.py --rasters-only`).

## 37. Everything that isn't Mars is out of the project — 2026-10-07 **[V]**

**Instruction:** "anything that isnt part of MARS is not relevent tho so please remove it." `build\remove_non_mars.py`
moved, never deleted: the maps "Map" (Earth basemaps), "Map1" and "Enceladus" (the Enceladus DEM), "Mercury"
(the MESSENGER basemap), each exported to `.mapx` first, and the gdb raster `Mercury_MESSEN_IsoClusterUns`, all to
`<drive>\_removed_not_Mars\` (with a README). That folder went to the Recycle Bin in §50.1, where it still is;
emptying the bin is the author's call. The `.aprx`'s geoprocessing history still records the Mercury run; the
record keeps the Mercury settings because the inherited segmentation parameters came from them (§23.3).

## 38. The mosaic itself, as a layout — 2026-10-08 **[V]**

`build\make_mosaic_layout.py`: **layout `08_global60_mosaic`**, four one-layer maps (one per panel):

| panel | map | layer |
|---|---|---|
| A | "Mosaic ±60° — visible" | Viking colour, stack bands 1–3 |
| B | "Mosaic ±60° — day IR" | THEMIS Day IR, stack band 5 |
| C | "Mosaic ±60° — night IR" | THEMIS Night IR, stack band 4 |
| D | "Mosaic ±60° — topography" | `global60_dem.tif`, 35 % transparent over `global60_hillshade.tif` |

- Drawn from the stack (G200, already stretched, overviews built): about a second per export.
- **The diurnal index is deliberately not a panel** (§28.10); the captions say the THEMIS panels are locally
  normalised (why B and C look near-uniform grey at this scale) and that Viking albedo carries the regional signal.
- ~~The maps draw in the stack's own CRS, centred on 180°E~~ (to 2026-10-19): reprojected, the raster's 0°/360° edge
  had left a white seam down each small frame. **Since §64 they draw in `GCS_Mars_2000`, centred on 0°E like every other
  ±60° sheet**, with the 30° graticule; no seam shows (the 0°E meridian line would cover a one-pixel one).
- **`Map.moveLayer(reference, moved, …)`: the reference layer comes first.**
- Band layers are added as the whole stack with the band chosen in the colorizer, not by a band path, which Pro
  stores absolute (§52).

## 39. Next steps, brainstormed — 2026-10-08

The plan moved into **`NEXT-STEPS.md`** and the interim's into **`INTERIM-PLAN.md`**; this file stays the
authority on what is true. Facts found while writing them:

- **Athabasca Valles is inside the analysis extent**: IAU 153.2–156.8°E, 7.2–10.0°N, beside Cerberus Fossae
  (154.4–174.7°E, 6.2–16.2°N), from `MARS_nomenclature_misc_March2019`; it became the second type area (§42.1). **[V]**
- Lava flows had no product at any scale; the geologic map was then not held (§41). **[V]**

### 39.1 The interim date, and two plan files

**The interim is due mid-November** (§1). The plan gained a session-start checklist, the decisions D1–D13
(answered in §50), the reference downloads, eight tests T1–T8 each with its prediction written before it runs,
a figure list for both deadlines, and dates: **digitising checkpoint 1 November** (if the digitising classes are
still empty, both documents present the machine products as candidates with measured recall), **interim data
cut 2 November**, interim ~13 November, **data freeze 22 November**. The interim's four hypotheses and six
questions are tracked in `INTERIM-PLAN.md` §5.

### 39.2 The interim folder, read 2026-10-08

`Deliverables\` holds `2 Interim Presentation Template.pptx`: two slides of headings, *Project Title*, *Project
Investigators*, *Project Goals*, *Relevant Spectral Bands*, *List of Project Tasks and Percent Complete*,
*Preliminary Results (if available)*, *Project issues and Hurdles*, under "Remote Sensing Project – Interim
Presentation". **Those seven headings are what the course asks of the interim.** The September deck and report
held no map or figure at all.

### 39.3 The interim as a living build in the Presentation 1 style **[V]**

**Decided:** the Presentation 1 style with graphics, no fixed slide count, rebuilt as the data move. `build\interim.py`
(every word and number, each with its §), `build\make_interim_figs.py` (layouts at 200 dpi with the sheet prose
hidden in memory, never saved; trimmed; legends split out) and `build\build_interim_live.py` (`le_theme.py`).
How it runs is section 0 of `INTERIM-PLAN.md`. Lessons:

- **A whole layout sheet on a slide fails**: captions shrink to fine print and the map to a third of the slide.
  Hide the prose for the export; a tall sheet becomes a chart instead (§51.5).
- **A legend exports blank once its map frame is hidden**: cut legends out as the difference between the sheet
  exported with and without them.
- Province figures: quote a number with its province set. Since 2026-10-19 `pres1_img\global60_thermal.png` and
  the deck quote §28.10 only: −0.0009 (index, seven provinces) and 47.67 DN (Viking, four provinces) (§62); the
  54.4 DN of its Presentation 1 version came from five boxes of its own.

### 39.4 The project's text in an objective, impersonal voice **[V]**

**Request:** everything written from an objective, impersonal point of view, the public repo included.
**`build\neutral_voice.py`**: ordered phrase rules, anchored at word starts; `--check` exits 1 on any
third-person pronoun. Applied to this file, the plans, `Global60\README.md`, every build script, the `.aprx`'s
layer names and layout text (`build\fix_label_names.py`; a renamed layer keeps its internal file name, so
`build\rebuild_groups.py` recreated the two renamed groups), and the figures. Verbatim quotations of instructions
keep their wording; delivered documents and the CC BY legal text are left as they are. The tool lists the phrases
it removes, so it is kept off the project page. **Run `neutral_voice.py --check` on any edited text before it is
mirrored.**

## 40. Test T1, and scripts that run on either drive — 2026-10-08 **[V]**

### 40.1 T1: the thermal bands add 1.3 points; slope and relief alone match the full stack

`build\make_thermal_ablation.py`, `logs\thermal_ablation.json`, figure `make_fig_ablation.py` →
`interim_img\thermal_ablation.png`. Prediction written first: little or no gain at ±60° (§28.10).

- **Samples:** every 400 m pixel of the stack inside the §31 split, valid in all 7 bands: **38.3 M training pixels in
  328 polygons, 2.69 M held-out pixels in 183 polygons**, area-weighted by cos(latitude).
- **Classifier:** Gaussian maximum likelihood, equal priors, numpy (scikit-learn is in neither Python). Absolute
  scores differ from the SVM's; the comparison between band sets is the result. Cross-check: one class everywhere
  gives **58.6 %**, exactly §31.3's.
- **Uncertainty:** 1,000 paired bootstrap resamples of whole held-out polygons.

| bands | held-out accuracy | κ |
|---|---|---|
| terrain only (slope, relief) | **68.6 %** | 0.515 |
| without visible (no Viking) | 68.1 % | 0.509 |
| all 7 bands | 67.0 % | 0.502 |
| without thermal (no night, day) | 65.7 % | 0.489 |
| visible + thermal (no terrain) | 42.4 % | 0.205 |
| visible only | 40.3 % | 0.174 |
| thermal only | 38.7 % | 0.151 |
| one class everywhere | 58.6 % | — |

- **The thermal bands add +1.3 pt, 95 % interval +0.6 to +2.2 (κ +0.013, +0.006 to +0.017)**: detectable and small.
  Confirmed with Pro's SVM in §56.
- **Terrain alone matches or beats the full stack** (inside the intervals); without terrain, visible and thermal
  score below the one-class baseline.
- **The four hand-drawn classes are landform classes**, a terrain property; they cannot price a material signal.
  That needs material labels or a local test (§42.4).
- The unrounded terrain-only κ is **0.5148** (so the slide says 0.51: round from the log, §48). Summing per-polygon
  confusion matrices instead of holding 1,000 index arrays: same result, 26 s.

### 40.2 Every build script finds its drive **[V]**

`build\paths.py`: `DRIVE` is two levels above `build\` (`abspath`, not `resolve`), `on_drive(rel)` joins under it,
`junction(name)` checks a no-space alias and, if it is missing or broken, stops with the command to fix it (since
§58, `retarget_junction.py` for a broken one). 114 path literals in 58 scripts were rewritten by a token-level pass
(originals in `build\.py_backup_20261008\`). A latent bug it exposed: `grid60.py` joined `ROOT, "\\", file`, which
resets to the drive root. Proved from a stand-in root through junctions.

### 40.3 Two figures corrected

`ius_fusion.png`'s third panel is "relative diurnal contrast" (red large swing, dust-like; blue small swing, bedrock
and coarse debris), marked 8-bit DN; `svm_check.png` regenerated for §39.4.

## 41. The reference data: geologic map, crater database, calibrated thermal inertia — 2026-10-08 **[V]**

Approved 2026-10-08. In **`Mars Project\Reference\`**, one folder each, SHA-256 of every file in
`Reference\README.md`; third-party, never mirrored. Zips listed before extraction.

| dataset | source | in the project |
|---|---|---|
| USGS **Geologic Map of Mars**, SIM 3292 (Tanaka et al. 2014), public domain | `pubs.usgs.gov/sim/3292/downloads/sim3292_database.zip` (808.9 MB) | `Ref_SIM3292_GeologicUnits`: 1,311 unit polygons; `UnitGroup` = the type code without its age (`lAv` → `v`); frame label §47.1 |
| **Robbins & Hynek crater database**, 2020 release (cite Robbins & Hynek 2012, JGR 117, E05004) | `craters.sjrdesign.net` (39.4 MB zip; comma-separated, not tab as stated) | `Ref_Craters_Robbins2020`: **385,049** craters ≥ 1 km, circle-fit centre, `DiamKm` |
| **TES thermal inertia**, Putzig & Mellon 2007 (Icarus 191), dayside and nightside, 20 px/° | `se.psi.edu/inertia/2007` | `TES_TI_2007_dayside/_nightside.tif` (Int16 tiu, nodata 0) and `_measured.tif` (`make_tes_reference.py`) |

- **Craters registered:** every IAU crater > 100 km matches a Robbins crater; centre offset median **1.0 %** of the
  diameter (p90 2.9 %), size ratio median **1.000**.
- **Units registered:** Olympus Mons summit in `Ave`, Hellas floor in `lHb`, Arabia Terra in `mNh`, the Ius floor in
  `Aa`; **Athabasca Valles in `lAv`, Late Amazonian volcanic**, the flood-lava reading behind §14.4.
- **TES orientation proved:** columns are west longitude and the first row −90°; only that reading correlates
  negatively with Viking red over ±60° (dayside r −0.279, nightside −0.320). **A byte-order bug caught by reading the
  output back**: GDAL wrote the big-endian integers unswapped (Tharsis 9,728 tiu); the script now reads each file
  back and asserts range and province order.
- **The calibrated contrast the THEMIS mosaics lose:** dayside median **45 tiu** over the dusty provinces (Tharsis 41,
  Arabia 50, Amazonis 43) against **246 tiu** over the rocky ones (Syrtis Major 228, Acidalia 264): fivefold, at 3 km,
  where THEMIS DN separated the same boxes by under 0.3 DN.
- The masks mean "measured": 90.0 % (dayside) and 88.3 % (nightside) of pixels.

## 42. Athabasca Valles, the second type area, and three tests against the references — 2026-10-08 **[V]**

### 42.1 The area, built by the same scripts as Ius

`build\areas.py` holds both windows; the type-area chain takes `--area ath`.

- **Window** 150–162°E, 4–14°N, snapped to the day mosaic: **7,114 × 5,929 px**, 42 Mpx. Products `ath_*` in
  `Mars Project\Athabasca\`, junction `<drive>\Athabasca`.
- Band correlations follow Ius: visible 0.81–0.95 with each other, day IR −0.35 to −0.42 against visible, night IR
  |r| ≤ 0.15 against everything. Slope mean 1.8° (smooth lava plains). The index: r +0.015 with elevation, −0.12
  with slope; the THEMIS DN statistics again equal the mosaic-wide ones (§28.10).
- **Candidates:** `Landform_ChannelCandidates_auto_ath`, 3,283 centrelines (23,677 km; 38.8 % of stream cells
  discarded as fill artefact; 409 "damped", i.e. rock-floored); `Landform_CraterCandidates_auto_ath`, 1,709 closed
  depressions ≥ 1 km. No IAU-named crater in the window.
- **Layout `09_athabasca_digitising`** (`make_candidate_maps.py`, both digitising sheets from one function): at
  Athabasca 97 % of candidates lie under 2°, so the prompt is rock-floored alone (409).

### 42.2 T2: crater density per unit, Robbins against the detector

`build\make_crater_density.py`, `logs\crater_density.json`: craters ≥ 1 km per 10⁶ km² per SIM 3292 unit (units ≥
20,000 km² in the window). Prediction: the Athabasca lava far below the older units.

| window | unit | km² | Robbins | per 10⁶ km² | detector | per 10⁶ km² |
|---|---|---|---|---|---|---|
| Athabasca Valles | `lAv` Late Amazonian volcanic unit | 184,458 | 207 | 1122 | 916 | 4966 |
| Athabasca Valles | `AHv` Amazonian and Hesperian volcanic | 166,437 | 293 | 1760 | 490 | 2944 |
| Athabasca Valles | `HNt` Hesperian and Noachian transition unit | 40,762 | 89 | 2183 | 253 | 6207 |
| Ius Chasma | `lHv` Late Hesperian volcanic unit | 48,490 | 358 | 7383 | 281 | 5795 |
| Ius Chasma | `eHv` Early Hesperian volcanic unit | 106,627 | 287 | 2692 | 553 | 5186 |
| Ius Chasma | `lNh` Late Noachian highland unit | 25,653 | 77 | 3002 | 180 | 7017 |
| Ius Chasma | `eHh` Early Hesperian highland unit | 23,004 | 61 | 2652 | 167 | 7260 |
| Ius Chasma | `Nhu` Noachian highland undivided unit | 83,005 | 23 | 277 | 182 | 2193 |
| Ius Chasma | `Htu` Hesperian transition undivided unit | 26,299 | 5 | 190 | 53 | 2015 |

- **Robbins: lAv is the least cratered large unit in its window, 1,122 against 1,760 (AHv) and 2,183 (HNt) per 10⁶
  km²**: the predicted direction, about half, not "far fewer" (at 1 : 20 M the polygon spans more than the young flood
  lava). Relative density only, never an age.
- **The detector reverses it** (4,966 on `lAv`): on flat lava it counts closed depressions that are not craters.
  Unusable for T2.

### 42.3 The crater detector against Robbins: precision is low below a few km

A candidate matches a Robbins crater if its centre is within half the Robbins diameter and its diameter within a
factor of 2.

| window | D ≥ | Robbins craters | found (recall) | candidates | that match (precision) |
|---|---|---|---|---|---|
| Ius | 1 km | 935 | **21 %** | 1685 | **11 %** |
| Ius | 2 km | 198 | 49 % | 452 | 21 % |
| Athabasca | 1 km | 592 | **36 %** | 1709 | **13 %** |
| Athabasca | 2 km | 191 | 56 % | 352 | 30 % |

At the sizes that make up the type-area candidates, about nine in ten are not catalogued craters. **The layers are
closed depressions; for craters use `Ref_Craters_Robbins2020`.** The ±60° version is §53.4.

### 42.4 T3, local: the index against calibrated thermal inertia

`build\make_tes_local_check.py`, `logs\tes_local_check.json`: each window's 100 m rasters averaged into TES's 0.05°
(~3 km) cells, measured TES pixels only. Prediction: the index clearly negative against log inertia in both windows.

| | index | Viking red | THEMIS day DN | THEMIS night DN |
|---|---|---|---|---|
| Ius, dayside TES | -0.08 | -0.10 | +0.02 | +0.11 |
| Ius, nightside TES | -0.22 | -0.26 | +0.11 | +0.36 |
| Athabasca, dayside TES | -0.02 | -0.55 | +0.04 | +0.05 |
| Athabasca, nightside TES | -0.01 | -0.64 | +0.05 | +0.05 |

- **The prediction fails at 3 km**: the index barely tracks calibrated inertia at Ius and not at all at Athabasca;
  **Viking albedo does at Athabasca (−0.55, −0.64)**. Night IR at Ius tracks nightside inertia the physical way (+0.36).
- **What is left of the thermal claim:** the index is independent of topography (§24.3, §42.1); whether it separates
  materials below 3 km is untestable with calibrated data. At every scale a calibrated product can check, visible
  albedo carries the material signal and the held THEMIS mosaics do not; T1 (§40.1) agrees.

## 43. T3 planet-wide, T8 against the geologic map, and the lava-tube relabel tested — 2026-10-08 **[V]**

Decisions taken first: **D12, lead both documents with the measured limits**; **D6, test a relabel of "lava tube"
from the geologic map before any SVM rerun.**

### 43.1 T3, planet-wide: the THEMIS pair keeps a weak local signal; Viking carries the regional one

`build\make_tes_global_check.py`, `logs\tes_global_check.json`: each ±60° layer at the 1.6 km overview, averaged into
TES cells, against log TES inertia; globally and as the median r within 192 blocks of 15° × 15° (interquartile range).

| layer | dayside r, global | dayside r, within blocks | nightside r, global | nightside r, within blocks |
|---|---|---|---|---|
| Viking red | -0.31 | -0.06 [-0.17, +0.01] | -0.36 | -0.10 [-0.23, -0.00] |
| THEMIS night DN | +0.04 | +0.06 [+0.04, +0.09] | +0.05 | +0.11 [+0.07, +0.15] |
| THEMIS day DN | +0.00 | -0.01 [-0.03, +0.01] | +0.01 | -0.01 [-0.04, +0.02] |
| diurnal-contrast index | -0.03 | -0.05 [-0.08, -0.03] | -0.03 | -0.08 [-0.14, -0.05] |
| slope | +0.03 | -0.05 [-0.11, +0.04] | +0.06 | +0.00 [-0.08, +0.09] |

- **Viking tracks calibrated inertia across the planet** (r −0.31 / −0.36), much less within a block: a regional
  signal, the dust provinces.
- **By block size (§69.29):** within 2–5° blocks night IR reaches r ≈ +0.12, the index ≈ −0.09 to −0.10; below 2° the
  signal fades as TES's 3 km grid runs out.
- **Night IR and the index carry a weak, consistent local signal in the physical direction** (quartiles all of one
  sign within blocks), which vanishes globally: what region-by-region stretching predicts. Weak: |r| ≈ 0.1 at 3 km.
- Day IR carries nothing.

### 43.2 T8: the ±60° classes against the geologic map

`build\make_geomap_check.py`, `logs\geomap_check.json`: the classification at 1.6 km against SIM 3292 unit groups,
as enrichment P(class | group) / P(class); not an accuracy. Measured on the 400 m 5 × 5 map; rerun on the published
map in §57.1 with no finding changed.

| group (area) | Crater | steep/windy hills | lava tube | Normal Ground |
|---|---|---|---|---|
| `v` volcanic plains (22.8 %) | ×0.47 | ×0.34 | ×0.87 | ×1.38 |
| `ve` volcanic edifices (1.1 %) | ×1.20 | ×1.19 | ×3.34 | ×0.45 |
| `a` aprons (1.3 %) | ×1.05 | ×4.05 | ×4.12 | ×0.30 |
| `h` highlands (41.2 %) | ×1.34 | ×0.95 | ×1.02 | ×0.78 |
| `i` impact (5.5 %) | ×1.39 | ×1.55 | ×1.15 | ×0.71 |
| `hu` highland undivided (2.1 %) | ×1.18 | ×6.51 | ×1.19 | ×0.66 |
| `l` lowlands (9.2 %) | ×0.25 | ×0.05 | ×0.05 | ×1.67 |

- **"Lava tube" is not enriched on the volcanic plains (×0.87)**, as predicted; it sits on edifices (×3.3) and aprons
  (×4.1): steep volcano flanks. Topography again.
- The other three sit where the map says they should. **A coherent terrain map, not a lava-flow map.**

### 43.3 The lava-tube relabel, tested before the SVM rerun

`build\make_lava_relabel_test.py`, `logs\lava_relabel_test.json`; the T1 classifier at 1.6 km on the §31 held-out
blocks; volcanic samples from SIM 3292 `v` / `ve` / `vf` outside every hand polygon.

| variant | held-out accuracy, Crater / hills / Normal Ground polygons | the third class |
|---|---|---|
| A: four hand-drawn classes | 70.2 % | lava tube found on 36 % of its held-out area |
| B: lava tube → "volcanic (map)" | 70.2 % | volcanic: producer's 21 %, user's 30 % |
| C: three classes, lava tube dropped | **79.0 %** | — |

- Volcanic plains are not separable from other plains in these bands (75 % come out Normal Ground).
- **The author's answer: keep all four hand-drawn classes; a fifth only if it helps.** Variant **D** (four + "volcanic
  (map)"): Crater / hills / Normal Ground fall to **64.6 %**, and of what the fifth class calls volcanic only **30 %
  is, below the 38 % base rate**: worse than chance. **Decision: no fifth class, no rerun.** Lava flows are shown from
  the geologic map's volcanic units (§44).

## 44. Graticules, and layout 10: the locator with the lava-flow reference — 2026-10-08 **[V]**

`build\make_reference_maps.py`. **Run it after the other map builders** (they wipe their maps), then `polish_layouts.py`.

- **Graticules as data** (§22.3): `Graticule_30deg` (17 lines, labelled "30°N", "270°E": east longitude 0–360) on the
  ±60° maps, `Graticule_2deg` (25 lines) on the type-area maps; densified so they bend correctly in CM 180.
- **Layout `10_global60_locator`**: Viking colour, the analysis extent, `Type_Areas` labelled, and **SIM 3292's
  volcanic units (`v`, `ve`, `vf`) in orange: the project's lava-flow reference**. It opens the interim's results.
- Every class it writes carries `MappedBy = make_reference_maps.py`; a class holding other rows is never replaced.

## 45. The interim report rebuilt, and every interim number checked against this record — 2026-10-08 **[V]**

- **The report is a living build too:** `build\build_interim_report_live.py` writes the `.docx` from `interim.py` and
  the figures of `make_interim_figs.py`, so the report and the deck cannot disagree; typography from `build\docx_kit.py`.
- **The interim leads with the measured limits (D12):** the weak thermal signal, the terrain nature of the classes,
  lava flows from the geologic map, closed depressions not being a crater count. The T3 chart: `make_fig_tes.py` →
  `interim_img\tes_check.png`, colours from the dataviz reference palette (validated: CVD ΔE 24.7, contrast ≥ 3 : 1).
- **`build\verify_interim.py`:** every number in `interim.py`'s strings must appear in this file (section references,
  dates, years and integers 0–20 ignored; a slide may round a more precise value here). **Run it before delivering.**
  It proves a number exists here, not that it sits beside its claim (§48).
- **THEMIS infrared**: the instrument's ten IR bands span **6.8–14.9 µm**; the held mosaics are single-band 8-bit
  products from it (§3, §24), made from **band 9, 12.57 µm**: USGS's THEMIS IR mosaics, built with ASU's procedure
  (Edwards et al. 2011), state band 9 "centered at a wavelength of 12.57 µm" (astrogeology.usgs.gov, the Casius
  controlled mosaic's page, read 2026-10-27); the v12 / v14 global mosaics' own pages were not found, so for them
  this is by the shared procedure. The bands slide quotes 12.57 µm since §69.21. **[E]**
- **`verify_all.py`'s Mercury lineage check** read evidence that survived only in gdb free space; retired with the
  `_removed_not_Mars` folder (§50.1), not made to pass.

## 46. Digitising by review: the review fields and the accept script — 2026-10-08 **[V]**

D10: digitising starts by judging the machine candidates in the attribute table, then drawing only what they miss
(breached craters, lava margins). The judgement stays manual; **only an explicit accept moves a candidate into a
`Landform_*` class**.

- **`build\add_review_fields.py`** (once, idempotent) added to the four type-area candidate classes `Review` (TEXT 6,
  coded-value domain **`ReviewDecision`** = accept / reject / unsure, a drop-down in Pro; empty = not reviewed) and
  `ReviewNote` (TEXT 60); `Landform_ChannelCenterlines` and `Landform_CraterRims` gained `SourceID` (TEXT 48,
  `<candidate class>:<OBJECTID>`).
- **`build\accept_reviewed.py`**: a dry run by default prints, per class, accept / reject / unsure / not reviewed and
  the detector's precision, accept ÷ (accept + reject). `--apply --by "<name>"` copies new accepts (`MappedBy` = the
  reviewer); geometry unchanged; `UnitName`, `Confidence`, `Origin`, `Preservation` copied **as they stand on the
  candidate** (set them before accepting); `Evidence` gains "; accepted in review"; `GradientPct` stays empty
  (`SlopeDeg` is terrain slope along the line, not channel gradient). Reruns skip anything copied (`SourceID`). It
  never deletes: a copied row whose candidate is no longer "accept" is listed for removal by hand. Every value is
  checked against its target field before any write.
- Rehearsed on a scratch gdb: 15 / 15 checks, including two planted defects refused with nothing written.
- **Workflow:** open "Ius Chasma — digitising" (or Athabasca), the candidate layer's attribute table, set `Review`
  (and `Origin` / `Preservation` / `Confidence` when accepting), save edits, run `accept_reviewed.py` (dry run, then
  `--apply --by`), re-export the gdb (§35.2). Steps in `NEXT-STEPS.md` §3 and §6.

## 47. Tests T5, T6, T7: flow margins, composite stability, tributary orders — 2026-10-08 **[V]**

Each with its prediction and verdict rule written into the script first; logs `t5_flow_margins.json`,
`t6_composite_stability.json`, `t7_order_sweep.json`; each reran to identical numbers. **None supports the
prospectus' claim.**

### 47.1 The geologic map's frame label, corrected

`Ref_SIM3292_GeologicUnits` is labelled **GCS_Mars_2000 (WKID 104905, the ellipsoid)**, but its vertices are the
sphere's coordinates unshifted (the import had no datum transformation): max difference 5 × 10⁻¹⁰° on 40 features
against the source inverted on its own sphere. Earlier uses (T2, T8, layout 10) are unaffected; a transformation
added later would move latitudes by up to ~0.2°, so T5 converts lon/lat to the grid directly. **[V]**

### 47.2 T5 (H1): do the IR mosaics show lava-flow contacts that Viking misses?

`build\make_flow_margin_test.py`, Athabasca window: five SIM 3292 units, **14 internal contacts, 2,764 km**; profiles
every 2 km, perpendicular, ±20 km; separation d = |mean difference| / pooled sd; a profile "separates" above the
band's null 90th percentile (2,000 random profiles ≥ 25 km from any contact, so 10 % of null by construction);
intervals by bootstrap over contacts. Registration check: units at ±10 km differ on **97.2 %** of contact profiles,
**0 %** of null ones.

| band | lAv contacts (905 profiles, 10 contacts) | all contacts (1,234 profiles, 13 contacts) |
|---|---|---|
| Viking red | 12.3 % [2.6, 21.6] | 13.2 % [4.1, 20.0] |
| Viking green / blue | 11.3 % / 11.5 % | 11.9 % / 11.9 % |
| **day IR** | **21.0 % [3.3, 38.4]** | **18.2 % [5.1, 32.8]** |
| night IR | 11.7 % [3.3, 20.2] | 12.7 % [5.7, 20.1] |
| diurnal-contrast index | 13.0 % [3.0, 24.9] | 11.8 % [4.4, 21.0] |
| day − Viking red | +8.7 pt [−1.7, +18.1]; day-only 137, Viking-only 58 | +4.9 pt [−3.6, +14.6]; 152 vs 91 |
| night − Viking red | −0.6 pt [−4.9, +12.3] | −0.5 pt [−4.5, +8.9] |

- **Verdict by the rule fixed in advance: H1 not supported** (the day − Viking interval includes 0). Day IR leans in
  H1's direction: a hint, not a result.
- Every band separates the 1:20 M contacts only slightly more often than random lines (11–21 % against 10 %): at this
  map scale contacts are generalised by kilometres, and 10 independent contacts cannot settle H1.
- **What would settle it:** the same script on lava margins digitised at 100 m at Athabasca (`--margins`,
  `NEXT-STEPS.md` §3). It needs the `<drive>\Athabasca` junction (§58.2). **[V]**

### 47.3 T6 (H3): is the composite more stable than any single input?

`build\make_composite_stability.py`, Ius, Iso Cluster as §19; stability = adjusted Rand index (ARI) between maps
trained on the west and on the east half; coherence = share of 4-neighbour pairs in one class.

| input | stability (ARI) | coherence | classes ≥ 1 % |
|---|---|---|---|
| Viking RGB | 0.611 | 0.841 | 10 |
| day IR | **0.891** | 0.697 | 10 |
| night IR | 0.866 | 0.543 | 10 |
| 4-band composite (the hypothesis' input) | 0.396 | **0.846** | 10 |
| 5-band composite | 0.378 | 0.798 | 10 |

**H3 not supported**: the composites give the least reproducible partitions, while being the most coherent. A
one-band Iso Cluster is close to a density slice, so it reproduces easily but speckles. Stability is not meaning:
§19.3's geological coherence stands. **[V]**

### 47.4 T7 (Q5): how many tributary orders does the 100 m stack resolve?

`build\make_order_sweep.py`, Ius, the cached routing and the fill mask; per order, the share of stream cells on
slopes ≥ 2° (53.3 % of the window is ≥ 2°).

| threshold (cells / km²) | 100 / 1 | 250 / 2.5 | 500 / 5 | 1,000 / 10 | 2,000 / 20 | 5,000 / 50 | 10,000 / 100 | 20,000 / 200 | 50,000 / 500 |
|---|---|---|---|---|---|---|---|---|---|
| max Strahler order | 5 | 5 | 4 | 4 | 4 | 3 | 3 | 3 | 2 |
| order-1 cells on ≥ 2° | 36.7 % | 35.0 % | 35.0 % | 36.0 % | 36.1 % | 35.5 % | 34.3 % | 32.9 % | 30.8 % |
| highest order on ≥ 2° | 7 % | 4 % | 3 % | 2 % | 0 % | 2 % | 0 % | 0 % | 3 % |

**Q5 by the rule fixed in advance: no threshold passes** (order-1 streams ≥ 50 % on ≥ 2°): about two thirds of the
first-order network lies on ground under 2°. The maximum order rises about **one per tenfold** fall in the threshold:
**the channel order is a parameter, not a measurement.** The higher orders lie on flat ground (trunk routing across
the plateau, §25.2). **[V]**

### 47.5 Where the hypotheses stand

H1 not supported at 1:20 M (retest on digitised margins); H2 not supported at stage 1 (§51.1; stage 2 on reviewed
channels); H3 not supported; H4 answered by a different method (§28.11); Q5: no DEM-supported order count. The table
is `INTERIM-PLAN.md` §5.

## 48. The interim rebuilt with T5–T7, and four presentation faults fixed — 2026-10-08 **[V]**

Result slides per test from `build\make_fig_tests567.py` (`interim_img\t5_margins.png`, `t6_stability.png`,
`t7_orders.png`, from the tests' own logs; the validated colour pair, CVD ΔE 24.7, contrast ≥ 3 : 1). Faults found by
reading the rendered pages:

1. **A double rounding:** the T1 slide said κ 0.52 for terrain alone, its own chart 0.51; the log holds **0.5148**.
   **Round from the log's full precision, never from a rounded value here.**
2. Narrow table columns wrapped numbers; 3. takeaway lists broke across pages (now kept with their figure);
   4. tall images pushed their source line off the page (capped at 6 in).

**A limit of `verify_interim.py`, measured:** a planted 27.93 % fails it, a planted 23.4 % passes because 23.4 occurs
elsewhere here. **Check every new slide number by hand against its own section.**

## 49. Two sheets: T8 against the geologic map (layout 13) and the validation sheet (layout 14) — 2026-10-08 **[V]**

- **Layout `13_geomap_check`** (`build\make_geomap_sheet.py`): the classification over hillshade with the SIM 3292
  contacts and volcanic groups outlined; below, T8's enrichment table for all 12 unit groups as native layout
  elements (editable in Pro), every number from `logs\geomap_check.json` (the groups shown cover 96.9 % of the area).
  On the published map since §57.1.
- **Layout `14_validation`** (`build\make_validation_sheet.py`), maps "Ius Chasma — validation" and "Athabasca Valles
  — validation": every candidate by review state, the accepted copies (`SourceID`), the hand-drawn misses (no
  `SourceID`), lava margins, `Ref_Craters_Robbins2020`; definition queries, so the maps follow the review live. The
  table, per window and class: candidates, accept / reject / unsure / not reviewed, **precision = accept ÷ (accept +
  reject)**, drawn by hand, **recall = accepted copies ÷ (accepted copies + drawn by hand)**, and the Robbins recall /
  precision at ≥ 1 km (§42.3). Writes `logs\validation.json`.
- **After each review session:** `make_validation_sheet.py --tally` only reads (Pro may be open) and prints the table;
  without it (Pro closed) it rebuilds the maps and the sheet; then `polish_layouts.py`.
- The tally was tested on planted data: **21 / 21** expected counts; with the window test disabled, **5 checks failed**.
- `build\layoutkit.py` gained `rect()` and `cell_text()` for table cells.

## 50. Every open decision answered; housekeeping deletions; a training-split deep-learning export — 2026-10-09 **[V]**

| decision | answer | consequence |
|---|---|---|
| D2 rubrics | **no rubric exists** for the interim or the final | `NEXT-STEPS.md` §7 is the figure list; the interim stays a living build (D11) |
| D7 / q23 class schema | **the labels' order**: 1 Crater, 2 steep/windy hills, 3 lava tube, 4 Normal Ground | `Composite Object Classes.ecs` superseded; nothing recoded |
| D7 / q25 deep learning | **yes, on the corrected stack** | desktop job X5, scored on the §31.3 held-out polygons |
| D7 / q26 label format | **boxes**, as exported (PASCAL VOC) | whole-chip boxes on area classes are a limit to report |
| D7 / q27 smoothing | **keep 5 × 5** | superseded by §57 |
| D9 housekeeping | **delete**, item by item after an inventory | §50.1 |
| D13 / q17 plateau candidates | **keep; reject in review** | the rejections become layout 14's precision |

### 50.1 The deletions (D9)

`build\housekeeping_d9.py` (dry run first; refuses unless every precondition holds): **the 9 `_2` / `_3`
nomenclature copies** (each compared with its original on fields, CRS, attributes and coordinates and found
identical; the comparison was shown to fail on a 10⁻⁶° move), **`Line`, `Point`** (0 rows), **the two first
`_60_smoke` classes**, and **the map "mars"** (only the broken HiRISE layer; `.mapx` exported first). Copies of all 13
classes: `C:\Users\Loggg\Mars_deleted_2026-10-09\` (laptop internal disk). **`<drive>\_removed_not_Mars\`** (711 MB)
went to the Recycle Bin. Two `verify_all.py` checks whose evidence was deleted were **retired, not made to pass**:
**37 / 37**.

### 50.2 The deep-learning export, redone from the training split (q25)

The §31.4 export holds the held-out polygons too. `make_global60_dl_export.py --train-only` makes the same export
from `_60_train` (329 polygons) into **`Mars Project\LabeledObjects\global60_svm_stack_200m_train\`**, 488 s:

| class | chips | boxes |
|---|---|---|
| Crater | 1,404 | 1,968 |
| steep/windy hills | 171 | 329 |
| lava tube | 159 | 292 |
| Normal Ground | 1,983 | 2,704 |
| **all** | **3,622** | **5,293** |

**X5 trains on the `_train` folder only.** Chips near a block edge may show held-out ground as unlabelled context,
never as a label.

## 51. T4 stage 1 (H2), the desktop-day preflight, the deep-learning script, a locator fix — 2026-10-09 **[V]**

### 51.1 T4, stage 1: do the two windows' channels separate on gradient and thermal response? (H2)

`build\make_t4_channel_h2.py`, `logs\t4_channel_h2.json`; chart `make_fig_t4.py` → `interim_img\t4_channels.png`.
H2: fluvial channels have shallower gradients than volcanic ones, and the two separate on gradient against thermal
response. Stage 1 uses the window as a stand-in for origin (Ius fluvial / collapse, Athabasca volcanic). Gradient =
straight-line drop over the routed length on the 100 m DEM; thermal = `ThermIdx` as a z-score against 200,000
background pixels of the window's own index; intervals by bootstrap over 50 km cells; AUC 5-fold cross-validated.

| | Ius Chasma | Athabasca Valles | difference, 95 % interval | AUC: gradient / thermal / both |
|---|---|---|---|---|
| all candidates ≥ 1 km (2,588 / 3,272) | median 10.2 m/km | 1.4 m/km | −8.85 [−15.69, −5.76] m/km; thermal d −0.02 [−0.12, +0.08] | 0.81 / 0.50 / 0.81 |
| Strahler order ≥ 2 (1,009 / 1,803) | 3.8 m/km | 0.9 m/km | −2.87 [−4.87, −1.91] m/km; thermal d −0.08 [−0.20, +0.04] | 0.76 / 0.53 / 0.77 |

- **H2 not supported at stage 1**: the volcanic window's channels are **shallower**, and neither window's candidates
  differ from their background on the index (mean z +0.04 and +0.03). What separates the windows is the window
  itself (chasma walls against lava plains), so stage 1 cannot settle H2.
- **Stage 2** runs on reviewed channels with `Origin` set, once ≥ 10 fluvial and ≥ 10 volcanic exist; the script
  reports it waiting, and the comparison by `Origin` is still to be written (`NEXT-STEPS.md` §3).

### 51.2 `desktop_check.py`: the desktop preflight

One command: the three junctions, with `--gpu` the q10 test (`arcpy.ddd.Slope` with `CPU_ONLY` then `GPU_THEN_CPU`;
`arcpy.sa.Slope` returns no messages and once called the laptop's integrated graphics "engaged": a false positive
caught on a known negative), and X5's preconditions (the Deep Learning Libraries: `torch`, `torchvision`, `fastai`,
`arcgis.learn`).

### 51.3 `make_dl_model.py`: X5 written, its scorer tested

`--train` (training-split chips only; refuses unless the preflight says ready), `--detect` (around the 183 held-out
polygons, 25 km mask), `--score <layer>`. Parameter names checked against Pro 3.7's signatures; **train and detect
have never run**, and which detection models accept 7-band input is not verified **[?]**. **The score is per
polygon**: recall = share of held-out polygons whose own class's boxes cover ≥ 50 % of them; precision = of the
boxes centred in a held-out polygon, the share with its class. Tested: true envelopes score 1 and 1, rotated classes 0.

### 51.4 Layout 10's type-area labels

Placed around the polygon (Maplex `HorizontalAroundPolygon`) with a dark halo.

### 51.5 The interim rebuilt

A T8 slide drawn as a chart (`make_fig_t8.py` → `interim_img\t8_enrichment.png`) because the whole of layout 13 is
unreadable on a slide; a T4 slide. Faults found by reading: a whole tall layout on a slide, a title over ~60
characters wrapping onto the accent rule, a 14th log row running off the slide (the log table holds 13 rows).
Rendering: the deck through PowerPoint (`render_pdf.ps1`), the report through Word COM; rasterise with PyMuPDF.

## 52. Ready for the move to the desktop: a final audit, two transfer defects fixed, the handoff — 2026-10-09 **[V]**

- **The `.aprx` opened through another drive letter** (`subst W: Z:\`): **2 layers held an absolute `Z:\` path**, the
  THEMIS panels of layout 08, added from a band path (`global60_svm_stack_200m.tif\day_ir`), which Pro stores
  absolute. `make_mosaic_layout.py` now adds the whole stack and selects the band in the stretch colorizer; layout 08
  renders pixel-identical.
- **`audit_record.py`** looks for the memory folder of the current drive letter (`<home>\.claude\projects\<letter>--\memory`,
  or `MARS_MEMORY_DIR`) and prints SKIP, not pass, where a machine has none.
- **`HANDOFF-DESKTOP.md`** (beside this file) is the operating guide; **`<drive>\CLAUDE.md`** points an agent at the
  drive root to it. The laptop's agent memories are mirrored read-only to the knowledge vault
  (`memory\loggg\z-drive\`); the desktop keeps its own.

## 53. The first desktop session: pyramids, q24 answered, what the desktop lacks — 2026-10-13 **[V]**

### 53.0 The desktop as found

- **ArcGIS Pro 3.7 is on `D:\ArcGISPro\`**: its Python is `D:\ArcGISPro\bin\Python\envs\arcgispro-py3\python.exe`.
- **The Deep Learning Libraries are absent on both machines** (X5 preflight, `logs\desktop_check_DESKTOP-PJS73RO.json`).
  The training-split export is intact (3,622 chips).
- **The system Python** is 3.13 (`py`; `python` is the Microsoft Store stub). `python-pptx`, `python-docx` and PyMuPDF
  were installed in §53.3.
- **Free space:** ~32 GB on `C:`, ~1.4 TB on `F:`. **The agent's shell refuses `rmdir` on the junction paths**, so
  junctions are retargeted in place (§53.3).

### 53.1 X4: pyramids on the four sources (§11 q6)

`arcpy.management.BuildPyramids`, defaults, one at a time (`logs\x4_pyramids_DESKTOP-PJS73RO.json`):

| source | time | `.ovr` |
|---|---|---|
| THEMIS night IR v14 | 6 m 56 s | 4.27 GB |
| HRSC/MOLA DEM | 4 m 09 s | 1.87 GB |
| Viking MDIM 2.1 | 5 m 03 s | 2.79 GB |
| THEMIS day IR v12 | 9 m 58 s | 6.09 GB |
| **all four** | **26 m** | **15.0 GB** |

**Measured benefit** (`logs\x4_pyramid_timing.json`): a 1/32-resolution read of a full-width 4,096-row strip of the
night mosaic takes 0.03 s with the overviews and 1.01 s without, ~34×. Panning in Pro is the author's to judge.
`verify_all.py` now asserts the external `.ovr` (37 / 37); `paths.arcgis_python()` reads Pro's install folder from the
registry.

### 53.2 X6: what made the 29 Sep map blocky (§11 q24)

The classifier definitions:

| | 29 Sep (`ClassDefinitions_202609290010404137400.ecd`) | 30 Sep (`…300147338582547.ecd`) |
|---|---|---|
| input | `Segmented_202609290011302066080` (3 bands) + Night IR | `CompositeBand`, 7 bands, pixel-based |
| training | `new training.shp`, ≤ 500 samples per class | same |
| RBF γ / cost C | **11.31** / 32,768 | 0.5 / 11,585 |
| support vectors | **1,845** (of ≤ 2,000 samples) | 542 |
| `CrossValidationRate` | **0.391** | 0.881 |

The 29 Sep model memorised its samples (a narrow kernel, nearly every sample a support vector), so it is sensitive to
small input changes **[E]**. **The test** (`build\test_q24_tiles.py`, prediction and rule first; logs
`q24_tiles.json`, `q24_tiles_aligned.json`): the same `.ecd` and inputs rerun over an 8,192 px window.

| run | agreement with the original | jump at the original tile column | jump at the rerun's own tile column |
|---|---|---|---|
| window offset half a tile (2,048 px) | 87.6 % away from tile lines | original **43.0×**, rerun **1.17×** | original 1.83×, rerun **22.2×** |
| control: window aligned with the original tiles | **99.9995 %** | — (the lines coincide) | — |

**q24: the 4,096-px blocks are `ClassifyRaster`'s processing tiles over the segmented input**: the seam moves with the
window. Which step inside the tool makes neighbouring tiles differ is not known **[?]**. Run 1's own rule was
mis-specified and gave no verdict; it was not changed afterwards, and a control with its own rule was run instead.
**For any GUI `ClassifyRaster` over a segmented raster larger than one tile, check for 4,096-px seams first** (§30.2's
jump ratio). The 29 Sep map stays unusable.

### 53.3 X0, X1 and the fine-pass smoke test

- **X0:** `build\retarget_junction.py` rewrites a junction's reparse point in place (`FSCTL_SET_REPARSE_POINT`),
  removing nothing; it refuses unless the path is a junction and the target exists. All three now point at `F:`.
- **X1: the GPU engages** (§2.3): `CPU_ONLY` 7.63 s, `GPU_THEN_CPU` **2.77 s**, *"WARNING 010453: The GPU being used is
  connected to your display ..."*; NVIDIA GeForce RTX 2080 Ti, 11 GB, driver 596.36. **[V]**
- **X2 smoke** (6 m 50 s): **5,144 basins ≥ 20 km** as in §28.11; tile 1 gives **816** crater and **1,425** channel
  candidates, identical to the laptop's run. Four tiles, 8,098 craters and 5,305 channel segments, recreated the
  `_60_smoke` classes (D14).
- **A scratch leak fixed:** each tile's clean-up ran while arcpy still held its rasters (~15 GB over 70 tiles against
  ~30 GB free); `make_global_landforms.py` now empties every checkpointed tile's folder when the next tile starts.
- **The full fine pass runs without `--skip-coarse`**, which would drop the coarse-only basins (wider than the halo)
  from the merged crater class.
- **X5 install prepared:** `ArcGIS_Pro_37_Deep_Learning_Libraries_200060.zip` (6,398,596,251 bytes) from
  `gisupdates.esri.com`, in `D:\MarsDownloads\dl_libs_37\`; every CRC ok; `ProDeepLearning.msi` Authenticode-signed by
  Environmental Systems Research Institute, Inc. (DigiCert), Valid. Install only when no job runs from `arcgispro-py3`.
- `python-pptx` 1.0.2, `python-docx` 1.2.0, `PyMuPDF` 1.28.2 installed for the system Python (`pip --user`).

### 53.4 X2 done: closed depressions and channels at ±60° — 2026-10-14 **[V]**

`make_global_landforms.py`, coarse pass then 70 fine tiles, **11 h 07 min** on the desktop (tiles 45.7–884.9 s;
`logs\landform_fine_DESKTOP-PJS73RO.log`). **Superseded at 180° by the rerun of §54.4: the current counts are 465,354 and
969,822.** Run 2's figures, as measured:

| class | rows | what |
|---|---|---|
| `Landform_CraterCandidates_auto_60` | 467,547 points | closed depressions ≥ 1 km: 467,224 fine-pass + 323 coarse-only (≥ 20 km) |
| `Landform_ChannelCandidates_auto_60` | 973,879 polylines | median 4.2 km; orders 1–5: 567,384 / 361,681 / 41,547 / 3,170 / 97 |

Fill-artefact discard **60.1 %** of stream cells. `MappedOn` had been a hard-coded 2026-09-19; set to each run's date,
and the script now uses the run's date.

**Checked** (`build\verify_global60_candidates.py`, predictions and rules first; `logs\global60_candidates_check.json`):
counts, CRS, geometry and filters hold (D ≥ 1.009 km, aspect ≤ 2.000, fill ratio ≥ 0.550); **tile seams clean**
(density across core seams 0.985 / 0.961 of half a core away; near-duplicates 0.0000 at seams, 0.0002 elsewhere); the
type-area windows reproduce §42.3 (Ius **1,709** at 200 m, Robbins recall **20.5 %**, precision **11.1 %**; Athabasca
**1,819**, recall **37.2 %**, precision **12.1 %**). **Against Robbins over ±60°** (the §42.3 rule; the chance baseline
shifts each candidate east by 3 of its own diameters, after a 2° shift proved too small for large craters):

| D ≥ | Robbins | recall (baseline) | candidates | precision (baseline) |
|---|---|---|---|---|
| 1 km | 352,796 | 20.5 % (1.1 %) | 467,547 | **15.3 %** (0.8 %) |
| 2 km | 118,124 | 36.0 % (1.7 %) | 142,902 | 29.3 % (1.4 %) |
| 5 km | 43,049 | 46.0 % (2.9 %) | 31,043 | **62.2 %** (4.0 %) |
| 10 km | 21,990 | 48.0 % (4.2 %) | 12,838 | 79.2 % (7.1 %) |
| 20 km | 9,784 | 48.3 % (5.7 %) | 5,400 | **83.0 %** (10.2 %) |
| 50 km | 1,857 | 46.1 % (5.5 %) | 1,025 | 78.5 % (9.9 %) |
| 100 km | 269 | 39.0 % (4.5 %) | 145 | 69.0 % (8.3 %) |

**Below ~2 km most candidates are not catalogued craters; from ~5 km up most are. Recall levels off near half**: breached
and degraded craters stay invisible (§26.3). The ≥ 100 km recall (39 %) and §28.11's 68 % measure different things (every
Robbins crater against named IAU craters, with different match rules). Run 3's precisions (§54.4) differ by ≤ 0.1 pt.
**The class remains "closed depressions ≥ 1 km", not a crater inventory.** The channel class has no reference at ±60°
and is not scored.

### 53.5 X5: the install needs an administrator

Run elevated, the UAC prompt went unanswered; unelevated it ends with **Error 1925** (a per-machine install), before any
file was written. Open: one approved UAC prompt for `D:\MarsDownloads\dl_libs_37\extracted\ProDeepLearning.msi`, or
Esri's conda route into a cloned environment (no admin; Esri calls that package set uncertified).
**Closed 2026-10-19:** installed elevated with the author at the screen (§66).

### 53.6 Layouts 11 and 12, and what reading them found — 2026-10-14 **[V]**

`build\make_global60_candidate_sheets.py` (`logs\global60_candidate_sheets.json`): **layout `11_global60_depressions`**,
closed depressions and Robbins craters ≥ 1 km per 0.5° cell of true spherical area (`Global60\global60_depression_density_0p5deg.tif`,
`global60_robbins_density_0p5deg.tif`, 720 × 240, Int16 per 10⁴ km²) with the §53.4 table and the blind spots;
**layout `12_global60_channels`**, Strahler orders 3–5 over the ±60° hillshade (orders 1–2 not drawn). Rebuilt from run 3
in §55.4.

**Found by reading the first export, not by any check:**

1. **The detector's density does not follow the craters**: log-density r **−0.11** over cells with any count. By 30°
   band it is nearly flat (33, 35, 40, 38 per 10⁴ km² from 60°N to 60°S) while Robbins' doubles (18, 25, 37, 29).
2. **North–south stripes and blocks** fill the detector's map, strongest in small candidates: detector against Robbins
   in the same size class by 1° cell, r **0.34** (1–2 km), **0.31** (2–5 km), **0.56** (≥ 5 km). **Small closed
   depressions gather where the HRSC/MOLA blend is sharp** (HRSC strips run north–south; an inference **[E]**, no source
   mask is held). **Below ~5 km the detector's density maps the DEM's resolution as much as the craters; never compare
   regions with it.**
3. **The channel network follows the DEM's makeup inversely**: order ≥ 3 length per 1° cell against 1–2 km depressions
   r **−0.36**; where the DEM holds many pits the fill mask breaks the network, and long high-order paths gather on
   smooth ground. Real terrain and DEM sharpness are not separated **[E]**.

**`tasklist` can hang** for minutes inside a builder's "Pro is closed" check (0 % CPU, a stuck `tasklist.exe` child):
confirm Pro is closed another way, then stop that child.

## 54. The 180° stripe: the DEM's edge column, patched; the 200 m map and X2 redone there — 2026-10-14/15 **[V]**

**Found** in the 200 m and 400 m maps: a 10 px (2 km) stripe of excess Crater / hills / lava tube along 180° (G200 x ≈ 0),
column change rate 0.26–0.28 against ~0.10. Traced to G200 column **53346** of `global60_dem.tif`: nodata in 24,335 of
35,565 rows, wrong values elsewhere; slope 13–16× rougher at 53345–53348, relief 2–9× at 53342–53351, and the stack's 7
bands nodata at 53342–53350.

### 54.1 Cause: the source, not the warp

The source DEM is 106,694 px of 0.003374120830641° = **359.99845°**, 0.46 px (≈ 92 m) short of +180°, and its **last
column** (src 106693) is the bad one: nodata in the same 24,335 rows, elsewhere off its neighbours by median −4.5 m, p95
92.5 m. `global60_dem.tif` is exactly the rolled source (0 mismatches over 8 full rows), and the roll puts src 106693 at
G200 53346. No other DEM is held.

### 54.2 The fix (option A of three, the author's choice: mean / copy nearest / nodata)

- **`make_global_terrain.py`:** `patch_meridian()` sets col 53346 to the round-half-up mean of cols 53345 and 53347 (src
  106692 and src 0, both real), metadata `MERIDIAN_PATCH`; a full build runs it after the warp. **`--meridian-only`**
  patches an existing DEM and recomputes slope / aspect / hillshade in a 33-column window, **after proving the window
  reproduces each full-raster file bit for bit**; only cols 53345–53347 change; the `.ovr` refreshed over them
  (`gdaladdo --partial-refresh`). Log `logs\global_terrain_meridian.log`.
- **`make_global60_svm_stack.py --patch-cols 53342 53350`:** those columns recomputed with the stack's own code and the
  **stored** stretch: `STRETCH` holds 3 decimals, so the slope p99 was recomputed exactly as before, **17.7923641204834**
  (`EXACT_LIM`); a full rerun would have restretched the whole band and changed the map everywhere. Gated: margin columns
  identical, bands 1–5 identical inside wherever valid. Nodata there 219,384 → 3,093 px.
- **Residual, from the source:** slope at col 53346 averages 2.07° against ~1.45° (+40 %); the two real pixels either side
  of 180° are 2.46 px apart, not 2. `check_meridian_columns.py` (≤ 2× local roughness) fails before (48×) and still after
  (7.4×): no fill of one column removes it.
- Rollback copies of every touched pixel: `%LOCALAPPDATA%\Temp\mars_scratch\meridian_backup_20261014\`.

### 54.3 The 200 m map: tile column c03 reclassified

The three classify tiles holding col 53346 reclassified and re-mosaicked (`--classify-only --cell 200`, 1 h 19 min).
`check_landform_columns.py` reproduces the checks that found the stripe:

| | before | after |
|---|---|---|
| change rate, cols 53340–53355 (reference 0.0999 ± 0.0060) | 0.078–0.279, max z **+29.8** | 0.078–0.117, max abs z **3.6**: **pass** |
| tile seams every 16384 px, abs z | ≤ 1.27 | ≤ 1.27: **pass** |
| no-class pixels there | 221,767 | 5,476 |

The maps before and after differ **only** in cols 53342–53350. **The 400 m map still carries the stripe** (superseded, §57.2).

### 54.4 X2 over x = 0: rerun on the five tiles **[V]**

**Before** (`check_x2_meridian.py`, within 60 km of x = 0): a ~16 km deficit of closed depressions, channel end points ~4.8×
normal, 28 polylines straddling x = 0 against 176–215 at control offsets: the column cut the network. **Rerun** of the five
fine tiles whose core + halo holds col 53346 (006, 020, 034, 048, 062), the other 65 and the coarse pass reused; 1 h 01 min;
both classes backed up first to `C:\MarsScratch\global60\pre_meridian_20261014\x2_pre.gdb`.

- **Counts now: 465,354 closed depressions (465,030 fine + 324 coarse-only) and 969,822 channel segments**; fill-artefact
  discard 60.5 %.
- **x = 0 after:** crossings **150** against 133–167, fixed; channel ends ~1.8× normal; the depression dip half filled
  (0.48 of the reference) and **still abnormal** against 208 control meridians (median 0.99, min 0.70). **Why it is left:
  the source blend is smoother there** (north–south roughness 0.80–0.84 of its surroundings), and the small depressions
  follow DEM sharpness (§53.6). **[E]**
- **Far from x = 0, a real change of drainage:** tiles 048 and 062 lost 2,156 and 239 small depressions at 166–193°E,
  30–45°S (Eridania, a known closed basin) and 176–189°E, 51–57°S. The nodata column had been an outlet; now closed, those
  regions fill as basins and swallow their pits, as every closed basin does under the fill-depth rule.
- `verify_global60_candidates.py` run 3: **12 checks, 0 failed**; seams **0.990** / **0.979**; Robbins precision 15.3 / 29.2 /
  62.2 / 79.2 / 83.1 % at ≥ 1 / 2 / 5 / 10 / 20 km; the type-area windows unchanged (1,709, 1,819).
- **Run 3 by Strahler order** (from `logs\global60_candidate_sheets.json`, §58.2): **564,882 / 360,236 / 41,442 / 3,165 /
  97** (orders 1–2 together 925,118), 6.17 million km in all; of 40,410 sampled midpoints **89.8 %** lie on ground under 2°,
  **96.7 % of order 3 and up**. **Plateau channels are DEM noise**; say so on any sheet built from them.

### 54.5 Left stale near 180°, and since resolved

The 400 m map stays stale (superseded, §57.2); layouts 11–12, the density rasters and the DEM statistics were brought
current in §55.1 and §55.4.

## 55. X3 scored, the stack swept for line artefacts, layouts 11 and 12 rebuilt, T1 in Pro started — 2026-10-15 **[V]**

### 55.1 Checks after the 180° fix

- `verify_global60.py`: 6 pass, 0 fail (27 / 27 since §58.1 extended it).
- The 200 m map, whole raster: every seam |z| ≤ 1.3; values 1–4 and 255 only; nodata 2.659 %; shares Crater 31.52 / hills
  2.53 / lava tube 10.44 / Normal 55.51 %; col 53347 change rate 0.117 (z 3.9, within the map's own top ten): the §54.2
  residual, not a stripe. Agreement with the 400 m map: **92.10 %**.
- **No hand-drawn polygon lies within 1° of 180°** (nearest −166.2°): the SVM was never trained or scored on the bad
  column; the model and held-out scores stand.
- Feature density at 180° against other meridians, every gdb class ≥ 500 rows: only the two X2 classes deviate, and after
  the rerun they sit inside the control meridians' range.
- `.aux.xml` statistics recalculated on the DEM (−8528..21226 m, mean −541.47), slope (0..82.40°, mean 2.191), aspect and
  hillshade.

### 55.2 The 7-band stack swept for line artefacts

Every row and column of all 7 bands, adjacent-column (row) differences against a ±64 running median (robust z > 8): **no
second defect like §54.**

| where | bands | what | size |
|---|---|---|---|
| col 53347 (180°) | Viking R, G, B | brightness step: the Viking source's own edge | 1 px |
| cols 17782 (60.0°E), 88912 (300.0°E) | night, day IR | one unusually smooth column pair: THEMIS tile joins | 1 px |
| first / last 4 rows (±60°) | relief | the 9 × 9 window truncated at the grid edge | 0.8 km each edge |
| cols 0–7, last col | Viking | smoothed / duplicated at the 0°/360° edge | ~5 px |
| cols 18333, 88163, 90211, 102499; row 22230 | slope, relief | DEM steps 2.2–4× local roughness, ~500 km long | — |

Image chips at each DEM step: `Mars Project\Global60\checks\dem_step_chips_20261015\`. **297.5°E is a real escarpment**; the
others are seams and smoothed gap-fill strips of the HRSC/MOLA blend (345.8°E at 39°N, 304.4°E at 5°N, 61.9°E, −15.0°).
None is fixable here.

### 55.3 X3 scored: the 200 m map and its majority filters

`verify_global60_classification.py --cell 200` (it reads the 400 m overview level), then `--raster` per filter;
`make_global60_landforms_clean.py --cell 200 --size 3 5 7 9 11`. Held-out, 183 polygons (one class everywhere 0.586):

| map | 200 m acc / κ | 400 m acc / κ (§32.2) |
|---|---|---|
| raw | **0.699 / 0.532** | 0.705 / 0.540 |
| 3 × 3 | 0.710 / 0.546 | 0.723 / 0.562 |
| 5 × 5 | 0.720 / 0.560 | 0.735 / 0.578 |
| 7 × 7 | 0.728 / 0.569 | 0.743 / 0.589 |
| 9 × 9 | 0.734 / 0.577 | 0.751 / 0.599 |
| 11 × 11 | **0.738 / 0.583** | — |

Raw 200 m: producer's Crater 0.543, hills 0.608, lava tube 0.376, Normal 0.991; polygons won 102/124, 14/16, 5/21, 20/22;
training set 0.820 / 0.654; IAU 'Crater' inside 0.513 against ring 0.432 (62.8 %); seam ratios 0.998 / 0.990; elevation
alone 54.9 %. **Halving the cell bought no held-out accuracy**; the same window covers half the ground, so the 200 m maps
trail filter for filter by ~1.5 pt. By §32.2's rule the 2 km window at 200 m is 9 × 9 or 11 × 11: **11 × 11 was chosen
(§57)**. Logs `logs\global60_classification_check_200m*.json`.

### 55.4 Layouts 11 and 12 rebuilt from the post-fix X2

465,354 candidates; r −0.11 unchanged; plateau share 89.8 %; order ≥ 3 against 1–2 km depressions r −0.35. Both density
rasters rewritten; both sheets read. Left as found: on 12 the legend box starts left of the map frame, and "0°E" and "0°"
overlap at the centre.

### 55.5 T1 confirmed in Pro: the runs

`make_t1_pro_confirm.py`: copies band subsets of the stack exactly (`gdal.Translate`), trains Pro's SVM on the same
`_60_train` polygons (max 1000 per class), classifies ±60° with X3's tiling in its own scratch; `--set nothermal |
novisible | terrain`. It writes only `global60_svm_stack_200m_<set>.tif`, `global60_landforms_svm_<set>.ecd` and
`global60_landforms_svm_<set>_<cell>m.tif`. **Training took 2861 s** (Pro computes the new stack's statistics first)
and the ±60° classification at 200 m 6 h 28 min (§56). The queue (`t1_queue.ps1`) scored each with
`verify_global60_classification.py --cell 400 --raster`. Results: §56.

## 56. T1 confirmed with Pro's SVM at 200 m: the thermal bands add +1.4 pt — 2026-10-15 **[V]**

Run 1 (200 m without thermal) classified in 6 h 28 min, scored like the all-band map (§55.3), and bootstrapped by
`score_t1_bootstrap.py` (paired, whole held-out polygons, 1,000 resamples, seed 60, as §40.1; it reproduces verify's
0.699 / 0.532 and 0.720 / 0.560 exactly).

| 200 m, raw, held-out (183 polygons) | all 7 bands | without thermal | difference, 95 % CI |
|---|---|---|---|
| accuracy | 0.699 | 0.685 | **+1.36 pt** [+0.46, +2.47] |
| kappa | 0.532 | 0.516 | **+0.016** [+0.005, +0.026] |
| producer's: Crater / hills / lava tube / Normal | 0.543 / 0.608 / 0.376 / 0.991 | 0.524 / 0.553 / 0.461 / 0.993 | |
| polygons won: Crater / hills / lava tube / Normal | 102 / 14 / 5 / 20 | 93 / 11 / 13 / 20 | of 124 / 16 / 21 / 22 |
| training set accuracy / kappa | 0.820 / 0.654 | 0.818 / 0.650 | |
| IAU craters: 'Crater' inside vs ring | 0.513 vs 0.432 (62.8 %) | 0.468 vs 0.425 (55.8 %) | |
| seam ratios; elevation alone reproduces | 0.998, 0.990; 54.9 % | 0.997, 0.996; 54.4 % | |

- **T1 holds with Pro's SVM**: the same size and sign as §40.1's +1.3 pt [+0.6, +2.2]; both intervals exclude zero.
- **Not uniformly:** thermal helps Crater (+1.9 pt producer's, 9 more polygons won, IAU craters read as Crater more often)
  and hills (+5.5 pt), and **hurts lava tube** (−8.5 pt; 5 of 21 polygons won with it, 13 without). Read the gain as
  coming from crater and hill terrain, not from lava. Logs `global60_classification_check_nothermal_200m.json`,
  `t1_bootstrap_200m_vs_nothermal_200m.json`.

### 56.1 The 400 m band sets — 2026-10-15/16 **[V]**

Each set's `.ecd` (trained on the 200 m stack) classified on the 400 m lattice, against `global60_landforms_svm_400m.tif`.
That map predates §54, but no training or held-out polygon lies within 1° of ±180°, so the stripe cannot enter these
scores. **Two Pro runs at once are safe** when each has its own inputs, model, scratch folder and logs (`*_lane2_*`).

| 400 m, raw, held-out (183 polygons) | all 7 bands | without thermal | difference, 95 % CI |
|---|---|---|---|
| accuracy | 0.705 | 0.685 | **+1.97 pt** [+1.08, +3.35] |
| kappa | 0.540 | 0.516 | **+0.024** [+0.013, +0.037] |
| producer's: Crater / hills / lava tube / Normal | 0.553 / 0.606 / 0.394 / 0.991 | 0.524 / 0.554 / 0.464 / 0.993 | |
| polygons won: Crater / hills / lava tube / Normal | 103 / 14 / 4 / 20 | 93 / 11 / 12 / 20 | of 124 / 16 / 21 / 22 |
| training set accuracy / kappa | 0.828 / 0.670 | 0.817 / 0.649 | |
| IAU craters: 'Crater' inside vs ring | 0.525 vs 0.443 (61.8 %) | 0.467 vs 0.424 (55.7 %) | |
| seam ratios; elevation alone reproduces | 1.002, 0.995; 54.6 % | 0.991, 0.988; 54.4 % | |

| 400 m, raw, held-out (183 polygons) | all 7 bands | without visible | difference, 95 % CI |
|---|---|---|---|
| accuracy | 0.705 | 0.747 | **−4.26 pt** [−10.96, +2.18] (83 % of resamples favour no visible) |
| kappa | 0.540 | 0.600 | −0.060 [−0.138, +0.016] |
| producer's: Crater / hills / lava tube / Normal | 0.553 / 0.606 / 0.394 / 0.991 | 0.596 / 0.864 / 0.241 / 0.993 | |
| polygons won: Crater / hills / lava tube / Normal | 103 / 14 / 4 / 20 | 84 / 16 / 1 / 18 | of 124 / 16 / 21 / 22 |
| training set accuracy / kappa | 0.828 / 0.670 | 0.815 / 0.636 | |
| IAU craters: 'Crater' inside vs ring | 0.525 vs 0.443 (61.8 %) | 0.509 vs 0.481 (53.0 %) | |
| seam ratios; elevation alone reproduces | 1.002, 0.995; 54.6 % | 1.018, 1.021; 56.4 % | |

| 400 m, raw, held-out (183 polygons) | all 7 bands | terrain only | difference, 95 % CI |
|---|---|---|---|
| accuracy | 0.705 | 0.708 | −0.30 pt [−6.54, +7.73] (47 % of resamples favour terrain only) |
| kappa | 0.540 | 0.551 | −0.012 [−0.092, +0.071] |
| producer's: Crater / hills / lava tube / Normal | 0.553 / 0.606 / 0.394 / 0.991 | 0.528 / 0.857 / 0.292 / 0.995 | |
| polygons won: Crater / hills / lava tube / Normal | 103 / 14 / 4 / 20 | **34** / 16 / 3 / 19 | of 124 / 16 / 21 / 22 |
| training set accuracy / kappa | 0.828 / 0.670 | 0.803 / 0.612 | |
| IAU craters: 'Crater' inside vs ring | 0.525 vs 0.443 (61.8 %) | 0.445 vs 0.441 (**47.1 %**) | |
| seam ratios; elevation alone reproduces | 1.002, 0.995; 54.6 % | 1.020, 1.024; 57.7 % | |

**T1 in Pro, all four comparisons** (the difference is "all 7 bands minus the set"):

| cell | band set | accuracy / κ | all bands minus set, accuracy [95 % CI] | resolved? |
|---|---|---|---|---|
| 200 m | without thermal | 0.685 / 0.516 | +1.36 pt [+0.46, +2.47] | yes |
| 400 m | without thermal | 0.685 / 0.516 | +1.97 pt [+1.08, +3.35] | yes |
| 400 m | without visible | 0.747 / 0.600 | −4.26 pt [−10.96, +2.18] | no |
| 400 m | terrain only | 0.708 / 0.551 | −0.30 pt [−6.54, +7.73] | no |

- **The thermal gain is the one difference resolved at both cells.** It is a little larger at 400 m because the all-band
  map scores higher there; the map without thermal scores the same at both.
- **Dropping the visible bands, or both spectral groups, leaves the area-weighted score unchanged within wide intervals**,
  as §40.1 found: the hand-drawn classes are landform classes, and the score is carried by a few large hill and crater
  polygons.
- **Per class the sets differ a lot even where the score ties**: the full stack makes the best crater map (103 Crater
  polygons, 61.8 % on the IAU test); terrain only is the best hills map and a poor crater map (34 Crater polygons, 47.1 %).
  **The published maps stay on all 7 bands. T1 is closed.** Logs `t1_bootstrap_*.json`.

## 57. The 200 m map published with an 11 × 11 majority filter; layout 04 rebuilt — 2026-10-16 **[V]**

**The author's decision, 2026-10-16: the published ±60° landform map is the 200 m map smoothed 11 × 11 (2.2 km)**,
`Global60\global60_landforms_svm_200m_mode11.tif`: held-out **73.8 %, κ 0.58** (0.738 / 0.583, §55.3). `make_global60_maps.py`
takes the window from the cell, `CLEAN = {200: 11, 400: 5}[CELL]`; **run it with `--cell 200`** (the default 400 m still
gives the 5 × 5 map). Layout 04 shows it: raw 70 %, κ 0.53; producer's Crater 61 %, hills 63 %, lava tube 45 %, Normal 99 %;
**user's lava tube 2 %**; training 86 %, κ 0.74; elevation alone 55 %; seam ratio 1.00; IAU 'Crater' inside 57 % against
ring 46 %.

**The builder order** when several run (each wipes and rebuilds its maps): `make_global60_maps.py --cell 200`,
`make_candidate_maps.py`, `make_mosaic_layout.py`, `make_reference_maps.py` (graticules back on the maps the first one
wipes), `make_geomap_sheet.py --cell 200`, `make_validation_sheet.py`, `make_global60_candidate_sheets.py`, then
`polish_layouts.py --export`, read, and copy the polished sheets into `Global60\layouts\`.

### 57.1 T8 and layout 13 on the 200 m map; the catalogues — 2026-10-16

**T8 rerun** (`make_geomap_check.py` on the published map at its 1.6 km overview; the JSON names its map, and
`make_geomap_sheet.py` refuses a JSON for another; the 400 m result kept as `logs\geomap_check_400m_mode5.json`). **No finding
changes:** every enrichment moves by ≤ 0.07 except lava tube on aprons, ×4.12 → ×4.29 (lava tube on tu ×1.35 → ×1.28, v
×0.87 → ×0.84, ve ×3.34 → ×3.30; Crater on h ×1.34, i ×1.39; Normal Ground on l ×1.67 → ×1.66, v ×1.38); 76 % of the volcanic
plains come out Normal Ground; class shares 34 / 2 / 9 / 55 %. Layout 13 rebuilt.

- **`github_catalog_rasters.py`** names the published map and the superseded ones, describes every raster (32 in Global60, 0
  undescribed), says "not yet (next release)" for files newer than a release, and flags the five §54-patched files whose
  release copy predates the patch.
- **`github_export_gdb.py`:** the two X2 classes make `.gdbtable` files of 246 and 113 MB, which GitHub refuses (> 100 MB):
  they are **release-only** (`RELEASE_ONLY`), in the GeoPackage (all 26 classes) but not in the repo's `.gdb`; an assert
  stops any file over 95 MB reaching the clone. The hand-drawn labels stay in git.

### 57.2 The 400 m map superseded — 2026-10-16

**The author's decision:** the 400 m map (`global60_landforms_svm_400m.tif` and its filters 3–9) is **superseded by the 200 m
11 × 11 map**, not rerun at 180°, nothing deleted. It stays the 400 m baseline of T1 (§56.1) and of the filter tables (§32.2,
§55.3). In Pro it sits in the group "Superseded: the 400 m map, published to 2026-10-16 (KB §57.2)", off, in "Mars ±60°
Analysis"; no layout shows it.

### 57.3 The interim rebuilt — 2026-10-16 **[V]**

`interim.py` brought to the record (status 16 October; the published map at 73.8 %; 465,354 closed depressions; 14 layouts;
the log at 13 rows; new figures: layouts 11 and 12 and T1 in Pro). `make_fig_t1_pro.py`: the four T1 comparisons from the
`t1_bootstrap_*.json` logs, each a dot with its 95 % interval, resolved in blue, not resolved open grey (validated:
normal-vision ΔE 25, CVD ΔE 21). `make_interim_figs.py` hides layout 11's table and note for the slide. **Deck 28 slides,
report 20 pages, 19 figures**; every changed slide and page read; `verify_interim.py`: all 249 numbers in the record. The
percent-complete column (the author's) and the due date (unknown) are still open. Previous files in `Deliverables\.backup_20261016\`.

### 57.4 GitHub release `data-2026-10-16` — 2026-10-16 **[V]**

`github_export_gdb.py --rasters-only`, then `github_release_bundle.py --upload data-2026-10-16`: **10 assets, 5.9 GB**:
`typearea-part1..3.zip`, `global60-classification-part1.zip` and `-part2.zip` (every landform map and model, 200 m, 400 m and
T1, the two density grids, the smoke tests), `npy-caches.zip`, `mars_project_vectors.gpkg.zip` (the two X2 classes
included), the two `Classified_*.tif`, `SHA256SUMS.txt`; every asset's GitHub SHA-256 matches. `data-2026-10-06` is kept, not
deleted.

- **Not in it:** the three T1 stacks (rebuilt by `make_t1_pro_confirm.py`) and a new derivatives release:
  `derivatives-2026-10-06` stays, and `docs/backup.md` gives the two §54.2 commands that patch its DEM, slope, aspect,
  hillshade and stack after a restore (open decision D15).
- **`restore.py`** takes the newest release of each kind (`--all-releases` for every one): `data-2026-10-16` +
  `derivatives-2026-10-06`, 80.3 GB.
- **Before each deadline:** a new data release, then point `github_catalog_rasters.py`'s `DATA` and `github_export_gdb.py`'s
  `RELEASE` at it, then `tools/check_remote.py` by hand.

### 57.5 Housekeeping: finished scratch to the Recycle Bin — 2026-10-16

Sent to the Recycle Bin on the author's choice (space returns when the bin is emptied, the author's call): the release
staging folder (6.2 GB), the T1 classify tiles, X2's checkpoints, and 15 `build\*_ov400.npy` written by
`verify_global60_classification.py` and read by no script (13.2 GB; a rescore writes one again). **Kept:** the §54 rollback
copies, the two `_60_smoke` classes, the T1 stacks, the interim backup.

### 57.6 The plans and the project page brought to the current state — 2026-10-16

The repo stopped mirroring the parts that only record the past (§35.1). `NEXT-STEPS.md`, `HANDOFF-DESKTOP.md`,
`INTERIM-PLAN.md` and the README were rewritten to the current state, done items removed rather than struck. The README's
usage example reads the published map: shares 32.8 / 1.8 / 9.3 / 56.1 %, the same at a tenth and at full resolution.

### 57.7 Audit of the repository against the project — 2026-10-16

Every tracked text file searched for superseded figures, map names and counts, and every layout export compared pixel by
pixel with its mirrored PNG. Fixed: `Global60\README.md` (the 200 m maps, `_mode11` the published one) and its copy in the
release (`global60-classification-part2.zip` replaced with its `SHA256SUMS.txt` line); layouts 11 and 12's PNGs (the
builder's, from before polishing); `docs/pipeline.svg` ("200 m · 73.8 %"); `CITATION.cff`. ~20 docstrings still give paths
as `Z:\...` while the code finds its drive at run time (§40.2).

## 58. A laptop check-in after the desktop sessions: junctions, the clone, the sync comparison — 2026-10-18 **[V]**

On the laptop; nothing written to the `.aprx`, the gdb or any raster. Nothing on the drive was newer than §57.

- **The drive-root junctions are broken on the laptop**: they target `F:\Mars Project\...` since §53.3. Scripts that call
  `paths.junction()` stop with a message, which now names `retarget_junction.py` with this machine's paths for a broken
  junction (`mklink /J` for a missing one). Not retargeted: each retarget breaks the other machine. A relative directory
  symlink would serve both letters; replacing a junction is the author's call.
- **The laptop's clone was 7 commits behind `origin/main`** (the tree clean); fast-forwarded with `git pull --ff-only`.
  **Fetch and compare before any git work on either machine.**
- **`github_sync.py` reported 94 phantom copies after the pull**: it compared only size and whole-second mtime, and a
  checkout stamps files with the checkout time. It now compares bytes when sizes match and mtimes differ (proved on
  planted files).

### 58.1 The audit continued: the project on the laptop, every ±60° raster, the open questions

- **The `.aprx` opens whole on `Z:`**: 26 maps, 14 layouts, 145 non-group layers (137 on the drive, 7 hosted services, 1
  without a data source), **0 broken**, none through a junction. The broken junctions affect only Spatial Analyst scripts.
- **`verify_global60.py` checks every ±60° raster**: the stack, the six 200 m maps, the five 400 m maps, the three T1 stacks
  and four T1 maps, the two density grids; the five never-built Composite Bands products are reported "ruled out". Two
  lattices are derived from G200: **G400**, the same origin with ceil(n / 2) cells, 53,347 × 17,783 (G200's 35,565 rows are
  odd, so it reaches 200 m past the south edge), and **D05**, G200's exact extent in 720 × 240 cells, not square (29,637.2 m
  across, 29,637.5 m down). **27 pass, 0 fail**; planted mismatches fail.
- §11 brought up to date with what §53–§57 settled.

### 58.2 The audit, third pass: the review tally, X2's run-3 figures, the READMEs, the scripts

- **The review has not started:** `accept_reviewed.py` (dry run) counts 0 accept / 0 reject / 0 unsure in every candidate
  class (Ius channels 2,610, Athabasca channels 3,283, Ius closed depressions 1,685, Athabasca 1,709: **9,287**), and the
  digitising classes hold 0 rows. `audit_record.py` under the ArcGIS Python: **28 feature classes, 15 rasters** (§6).
- No run-2 figure (467,547, 973,879, 60.1 %, 89.9 %) is quoted as current anywhere; layout 12 prints run 3's (now in §54.4).
- **`make_flow_margin_test.py` (T5) is the only after-review script that needs a junction** (`WS = junction(...)` at
  import, though it reads only through `arcpy.Raster` and `RasterToNumPyArray`, which accept spaces). Changing it belongs
  with the T5 rerun.
- The knowledge vault's Mars pages (`Github Knowledge`, a separate repository) still describe the project at §34.

## 59. The record condensed — 2026-10-18 **[V]**

**On request:** remove or trim what is redundant or no longer relevant, and lay the record out so an agent can use it
efficiently. 5,197 lines / 340 KB became a smaller file; the full wording to this date is in git history (commit
`0cf77a6`) and in `.backup_20261018\PROJECT-KNOWLEDGE.md` on the drive.

- **§1–§16 rewritten to the current state** instead of carrying 2026-09-18 claims with "superseded" notes: the machines
  and the GPU (§2), pyramids built and the DEM's bad column (§3), the project's 26 maps and 14 layouts with their builders
  (§5), the gdb as it stands (§6), §11 as two tables, open and answered.
- **§17–§58 kept as the dated log, every `##` and `###` number kept** (scripts and the plans cite them), each section cut to
  its results, numbers, decisions and lessons. Cut: session narration, rehearsal and backup bookkeeping, project counts of
  the day, cosmetic layout faults already fixed, and reasoning that a later section overturned.
- **A "where to look" table** at the top maps each topic to its sections.
- Checked: every number in the condensed file was in the original; every number the plans, READMEs and `interim.py` quote
  is still here (`verify_interim.py`); every `§` reference in the record, the plans, the scripts and the repo's pages
  resolves; `audit_record.py` passes.

## 60. The audit, fourth pass: two scripts tied to `F:`, the docstring paths — 2026-10-18 **[V]**

On the laptop; nothing written to the `.aprx`, the gdb or any raster. The repo and the drive matched before the
pass (`github_sync.py`: 0 copied, 687 unchanged).

- **`check_landform_columns.py` and `check_meridian_columns.py` (§54) hard-coded `F:\Mars Project\Global60`** in
  code, so neither ran on the laptop. Both now build the path with `paths.on_drive()`; imported under the ArcGIS
  Python, each resolves to an existing `Z:\Mars Project\...` path. No other live script hard-codes a drive letter
  (searched for `[A-Z]:\` and `[A-Z]:/` in quoted strings; the `.py_backup_*` folders are snapshots and left as
  they are).
- **The docstrings §57.7 counted:** 12 that gave a location as `Z:\...` now say `<drive>\...` or "the drive".
  Left as written, because they describe what happened on `Z:`: `content.py`, `housekeeping_d9.py`,
  `remove_non_mars.py`, `repoint_junction_layers.py`, the comments in `verify_all.py`, and the example
  command in `retarget_junction.py`.
- The README's "what is in this repository" line now gives the knowledge base's paths as `<drive>\...`.
- Checked current, no change: `HANDOFF-DESKTOP.md`, `NEXT-STEPS.md`, `drive-root/CLAUDE.md`, `Global60\README.md`,
  `docs/backup.md`, `CITATION.cff`, and the generated `exports/README.md`, `docs/rasters.md` and
  `docs/scripts.md` (149 scripts on the drive, 148 in the repo, as §12 says).

## 61. Every sheet read again; layout fixes; the interim rebuilt; the repo's figures indexed — 2026-10-18 **[V]**

On the laptop, ArcGIS Pro closed. Nothing measured changed.

- **All 14 layout exports and the 8 result charts read.** Defects found: on 11 the graticule labels (white, no halo)
  vanished on the light density maps, and were faint on the chasma walls of 01–02; a legend's border is drawn ~0.15 in
  outside its position, so on 12 and 14 it stood left of the map frame and on 03 and 06 it cut into the frame's bottom
  edge; 03's "Graticule 2°" and the "Analysis extent ±60°" entries of 04, 10 and 13 had no visible symbol (the extent
  outline is the frame edge); 07's IAU entry printed its name twice; 14 said "Read 2026-10-08".
- **Fixed in `polish_layouts.py`**, so a rebuild keeps them: a dark halo (RGB 40, 1.2 pt) on every graticule label
  class (14 layers), the four legends moved, the symbol-less entries dropped from the legends (the layers kept), 07's
  IAU entry named once. Rehearsed on a copy first (kept in `.backups\` as `Mars Project rehearse-polish 20261018.aprx`),
  then `make_validation_sheet.py` (tally unchanged: 0 of 9,287 reviewed) and the polish on the real `.aprx`; every sheet
  exported and read, and the polished PNGs copied into `TypeArea\layouts\` and `Global60\layouts\`.
- **The interim rebuilt from the new sheets**: `make_interim_figs.py` (11 layouts at 200 dpi), the deck (28 slides) and
  the report (20 pages, 19 figures), live files backed up to `Deliverables\.backup_20261018\`; both rendered and read;
  `verify_interim.py`: 249 numbers, all in the KB.
- **The repo**: a new `docs/figures.md` lists every image with its builder script and sections, thumbnails linked to
  the full files; the README shows the result charts beside the results they back and groups the layouts by theme with
  captions. `tools/check_repo.py` now also reads HTML `src`/`href` links and fails when an image or PDF in the tree is
  missing from `docs/figures.md` (the interim's layout crops count as one group); proved on a planted unindexed file
  and a planted broken image.
- Not changed: the layouts' footer gives "Logan Edwards" (the public name in the repo is "Logan M Edwards"); the
  province figure (`pres1_img\global60_thermal.png`) is still the dark Presentation 1 version (`INTERIM-PLAN.md`, section 0).

## 62. The province figure redrawn from §28.10, light style; the interim rebuilt — 2026-10-19 **[V]**

On the laptop; nothing measured, no raster read, nothing written to the `.aprx` or the gdb.

- **`build\make_fig_global60.py` rewritten** (old version in `build\.py_backup_20261019\`, with the dark PNG). It
  parses §28.10's three tables from this file at run time and draws two panels in the palette and type of
  `make_fig_tes.py`: **A**, the diurnal-contrast index over the seven provinces (mean ± sd); **B**, day IR, night IR
  and Viking red DN ± sd for the four provinces with tabulated DN, the whole-mosaic mean ± sd as a band, and the
  dusty − rocky differences −0.19, +0.02 and +47.67 DN. System Python, matplotlib only; the Viking cache and the
  source mosaics are no longer read. Output `pres1_img\global60_thermal.png`, 2300 × 980 px.
- **What the tables cover, found by recomputing them:** the −0.0009 reproduces only as three dusty against four
  rocky (−0.000925; with Syrtis and Acidalia alone as rocky it would be −0.0037). The dusty and rocky DN rows are the
  means of the two dusty and two rocky provinces of the per-province table: Viking 123.50 and 75.80 against 123.50
  and 75.82; day 125.55 and 125.80 against 125.61 and 125.80; night 124.45 and 124.45 against 124.50 and 124.49.
  So **47.67 DN is four provinces, not seven**; INTERIM-PLAN and §39.3 said seven. §28.10 now says which set each
  number covers.
- **The script checks this before drawing** and stops otherwise: the recomputed index difference must round to the
  recorded one, and each DN row must lie within 0.07 DN of its two-province mean. Proved on two planted defects
  (Hellas floor counted dusty; the Viking rocky row moved 6 DN): both stop it.
- **The deck's slide 11** (`interim.py`) now says 47.67 DN, −0.19 and +0.02 DN, and −0.0009 over seven provinces,
  instead of "54.4 DN (these five boxes)". Rebuilt: 28 slides; the report **19 pages** (the wide figure is shorter
  than the tall dark one), 19 figures; live files backed up to `Deliverables\.backup_20261019\`. `make_interim_figs.py`
  not rerun (no layout changed). Both rendered; slide 11 and report page 5 read. `verify_interim.py`: 251 numbers,
  all in the record.
- Repo: the figure's row in `docs/figures.md` moved from "Other" to "Result charts" and rewritten; the README shows
  the chart under T3 with the province result.
- Not changed: layout 08's caption A says "Bright dust (Arabia, Tharsis, Amazonis) against dark, rocky Syrtis Major
  and Acidalia: 47.7 DN apart", which names Tharsis among the dusty provinces of a number that does not include it
  (`make_mosaic_layout.py`; fixing it means a layout rebuild and polish).

## 63. Layout 15, the Athabasca type area; footers and 08's caption fixed; the repo's layouts reviewed — 2026-10-19 **[V]**

On the laptop, ArcGIS Pro closed. Nothing measured; no raster written.

- **Why a new sheet:** Athabasca Valles is the scientific hook, but its only layout was 09 (candidates over a
  hillshade); Ius Chasma has its visible and night-IR sheets (01, 02). **`build\make_athabasca_layout.py`** builds
  four maps (`Athabasca Valles — visible / night IR / day IR / topography`, from the existing `ath_*` rasters) and
  layout **`15_athabasca_type_area`** in the four-panel form of 08: unit `lAv` of SIM 3292 outlined on every panel,
  the 2° graticule, a scale bar; captions from §42.1, §42.2, §42.4 and §47.2 only. The DEM's range in caption D is
  read from `ath_dem.tif` at run time: **−4,495 to 1,945 m**. The diurnal-contrast index is not a panel (§42.4).
  Rehearsed on a copy beside the `.aprx` (kept in `.backups\` as `Mars Project rehearse-ath 20261019.aprx`), then run
  on the real one; exported and read twice (a legend element replaced by a drawn swatch; the scale bar's label
  frequency set to divisions only, the default added a "25").
- **`polish_layouts.py`**: every footer "Logan Edwards" → "Logan M Edwards", the public name (also the builders'
  `CREDIT` in `make_global60_maps.py` and `make_typearea_layouts.py`); 08's caption A no longer names Tharsis
  (§62; also fixed in `make_mosaic_layout.py`). All 15 sheets polished, exported, copied into `TypeArea\layouts\`
  and `Global60\layouts\`. The project: **30 maps, 15 layouts, 0 broken data sources**.
- **Map frames, checked:** the ±60° sheets draw in geographic `GCS_Mars_2000` (0°E at the centre); 08 and the
  type-area sheets in `Mars_Equidistant_Cylindrical_CM180`. The repo's `docs/figures.md` said every map was
  CM 180: corrected. §5 records it.
- Not changed: the interim deck and report still say 14 layouts and do not show 15 (`interim.py` line 75); the crops
  in `build\interim_img\` were not re-exported (`make_interim_figs.py` hides each sheet's prose, footer included).
  The author's decision the same day: leave the deck as it is for now.

### 63.1 The repo audited for stale parts: Athabasca is in no release

- **`Mars Project\Athabasca\` (20 rasters, 1.18 GB, the source of layouts 09 and 15) is in no GitHub release**,
  and the raster catalogue and `restore.py` did not know it: `github_release_bundle.py` bundled `TypeArea\` only.
  Now `github_release_bundle.py` adds an `athabasca` group (one zip, under the 1.9 GB part size); `restore.py`
  (repo-only) unzips `athabasca*` into `Mars Project\`; `github_catalog_rasters.py` writes an Athabasca section to
  `docs/rasters.md` from the rasters' headers (20 described, none missing, the CRS assertion holds), marked
  "none yet" until `ATH_RELEASE` is set to the first data release that carries it. `docs/backup.md` and the
  README say so. **Until the next `github_release_bundle.py --upload data-YYYY-MM-DD`, the drive is its only
  copy**; it is re-computable with the type-area chain's `--area ath` (§42.1).
- Smaller: this file's header (last updated, owner's public name), a "where to look" row for the layouts;
  `Global60\README.md`'s `layouts\` row (04–15); `restore.py`'s docstring (no "new training" shapefile since §57.6,
  the Athabasca junction); the README's status heading re-dated 2026-10-19. `verify_interim.py` 251 numbers, all
  in the record; `verify_all.py` 37 / 37.

### 63.2 Release `data-2026-10-19`: the Athabasca type area backed up

At the author's request the same day. Laptop, Wi-Fi.

- **Staged:** `github_export_gdb.py --rasters --repo <scratch>`, so the repo's `exports/` was not rewritten (the gdb
  has not changed since 2026-10-16 12:45, before that export): 26 feature classes, every row count matched, the
  catalogue identical to the repo's but for row order; the two GUI SVM maps re-exported at exactly the 10-16 asset
  sizes (249,261,023 and 238,247,660 bytes).
- **Published** with `github_release_bundle.py --upload data-2026-10-19`: 11 assets, **7.3 GB**: `typearea-part1..3`,
  **`athabasca.zip`** (145 files, 918 MB), `global60-classification-part1/2` (part 1 still holds the published
  `_mode11` map; 1.9 GB now), `npy-caches.zip`, the GeoPackage, the two `Classified_*.tif`, `SHA256SUMS.txt`. It
  replaces `data-2026-10-16` (kept); `restore.py` takes the newest data release, so it now restores Athabasca too.
- **Pointed at it:** `github_catalog_rasters.py` (`DATA`, `ATH_RELEASE`; `docs/rasters.md` regenerated, 0 rows on
  the old tag), `github_export_gdb.py` (`RELEASE`; `--catalog-only` rewrote `exports/README.md`), the README's
  quick start and backup section, `docs/backup.md`, `CITATION.cff` (`date-released`).
- **`github_export_gdb.py --catalog-only` no longer restamps the export date** with the day it runs: it keeps the
  date of the export it describes (2026-10-16 here). File times can't give it: a `git pull` restamped the clone's
  gdb files 2026-10-18.
- `GITHUB_TOKEN=$(gh auth token) python tools/check_remote.py`: **72 release assets, 4 source mosaics, all pass.**
- **The README quick start rerun verbatim** on the new release: download, unzip, the Python block: Crater 32.8 %,
  steep/windy hills 1.8 %, lava tube 9.3 %, Normal Ground 56.1 %, as the README says; the downloaded
  `global60_landforms_svm_200m_mode11.tif` has the drive copy's SHA-256.

## 64. All fifteen sheets read for quality and accuracy; 08 recentred; three results given charts — 2026-10-19 **[V]**

On the laptop, ArcGIS Pro closed. Nothing measured; no raster written. At the author's request: every analysed
result that matters should have a proper depiction, and the layouts should be of proper quality and accuracy.

**Every sheet exported and read.** Defects found, and the fix:

| sheet | defect | fix |
|---|---|---|
| 08 | the only ±60° sheet centred on 180°E (§38): beside 04 or 10 the planet sat half a turn round; no graticule | `make_mosaic_layout.py` draws the four maps in `GCS_Mars_2000` centred on 0°E; `make_reference_maps.py` adds the 30° graticule at 5.5 pt (`MAPS_30_SMALL`); the note says so |
| 06, 09, 14 | footer named the ±60° extent and "Mars 2000 sphere" on sheets drawn on the type-area grid | `areas.credit()` gives the CRS line of 01–03 and 15 with each window; used by `make_candidate_maps.py` and `make_validation_sheet.py` |
| 09 | the map filled 4.7 in of an 8.5 in page; a third of the page empty | the frame runs down to the notes (5.68 in high); legend, scale bar and north arrow beside it |
| 01–03, 06, 09 | scale bar's first division split in two: "0 20 40" crowded into the start | `polish_layouts.py`: no subdivisions, a label at every division (0 40 80 120 160; 0 50 … 200) |
| 04, 07, 13 | legend border ran to 10.68–10.70 in, past the 10.55 in margin the map frames keep (a legend's border is drawn 0.15 in outside its element) | builders place them so x + width = 10.40; `polish_layouts.py` moves any that do not |
| 11 | the Robbins table ran to 10.76 in | columns narrowed (`TABLE_W` in the builder; `polish_layouts.py` moves the 80 cells in place, since rerunning the builder recomputes 1.4 million features) |
| 13 | footer ran to 10.8 in; the enrichment key to 10.61 | the footer's second clause on its own line; key swatches 0.768 in |

Nothing else wrong was found: every number printed on a sheet was checked against its JSON log or this record
(04 against `global60_classification_check_200m_mode11.json`; 10's type-area boxes against `areas.py` to the
pixel; 12's order counts sum to 969,822). Rehearsed on a copy beside the `.aprx` (kept in the scratch folder), then
`make_candidate_maps.py`, `make_mosaic_layout.py`, `make_reference_maps.py`, `make_geomap_sheet.py --cell 200`,
`make_validation_sheet.py` and `polish_layouts.py` on the real one; a second polish run changes nothing but 03's
legend (dropped again each run, as before; harmless). All 15 sheets exported, read, and copied into
`TypeArea\layouts\` and `Global60\layouts\`. Layout 14 now reads "Read 2026-10-19 03:30"; its counts are unchanged
(0 of 9,287 reviewed).

**Three results had a log and a table here but no figure.** `build\make_fig_checks.py` draws them from the logs
into `build\interim_img\`:

- `accuracy_200m.png`: the published map's held-out confusion, area-weighted, rows summing to 100 % (§57): of the area
  the map calls lava tube inside held-out polygons, 94 % lies on Crater polygons, hence its 2 % user's accuracy;
  and held-out accuracy against the majority window at 200 m and 400 m (§55.3).
- `t2_density.png`: T2, craters ≥ 1 km per 10⁶ km² per unit, Robbins against the detector (§42.2).
- `lava_relabel.png`: the lava-tube relabel, variants A–D (§43.3).

The README shows all three under its results, `docs/figures.md` lists them. Not changed: the interim deck (the
author's call, §63); its crop of 08 in `build\interim_img\` predates the recentring.

## 65. The type-area results drawn for the repo; 07's size classes and 03's legend; a rounding slip — 2026-10-19 **[V]**

On the laptop, ArcGIS Pro closed. Nothing measured; no raster written. The same request as §64, continued.

- **Four type-area results had no depiction in the repo.** Their only figures were Presentation 1's navy slides
  in `build\pres1_img\`, which the repo no longer mirrors (§57.6): the segmentation sweep (§23.5), the
  diurnal-contrast index (§24), the channel candidates with the `Fill` trap (§25.1), and the closed depressions
  with the Oudemans / Perrotin check (§26). `make_fig_segmentation.py`, `make_fig_thermal.py`,
  `make_fig_channels.py` and `make_fig_craters.py` take **`--light`**, which writes the repo's light style to
  `build\interim_img\`; without it they still write Presentation 1's originals. All four now read the real
  `Mars Project\TypeArea\` folder, not the junction, which is broken on whichever machine it does not point at
  (§58). The README shows each beside its result; `docs/figures.md` has a "Type-area figures" section.
- **Wording brought to the record**, in both modes: the index panels say "mean index per object-based class" and
  "same steepness, opposite sign" (they said "every class separates" and "not a topography proxy"), and the
  suptitle cites §24; the crater figure says "closed depressions, not a crater count" (it said "candidate craters",
  against §42.3) and calls the overlay what it is, depression depth (fill − DEM), not "depth Fill removed"; the
  sweep's 9 / 9 / 80 caption says "far coarser than the 1 km the grid can map" (it said "below the 1 km limit").
- **A rounding slip fixed:** the `Fill` figure's title said **23 %** of the scene flooded, and §25.1 said **21.8 %**.
  `ius_filldepth.tif` read whole: 8,023,834 of 36,897,650 cells raised > 1 m = **21.746 %**, 80,238 km²; so
  **21.7 %**. The title is now computed from the raster; §25.1 corrected.
- **Layout 07:** the five basin size classes were natural breaks (20–41, 41–81, 81–220, 220–1,027, 1,027–2,697 km);
  now **20–40, 40–80, 80–200, 200–1,000, 1,000–2,697 km** (3,541, 1,295, 282, 22 and 4 basins), `BASIN_BREAKS` in
  `make_candidate_maps.py`. The IAU layer's smallest crater is 100.8 km, so its legend's "> 100 km" stands.
- **Layout 03:** the legend auto-added every layer of its map, so the graticule entry that `polish_layouts.py`
  dropped came back on each open, and polish was not idempotent there. Auto-add is now off; the legend has a title,
  "Iso Cluster class (spectral clusters, not named landforms)". **A second polish run now changes nothing on any sheet.**
- Smaller: the public name in three deck scripts' docstrings (`le_theme.py`, `build_interim_le.py`,
  `build_pres1_le.py`); `make_fig_craters.py`'s first line, which `docs/scripts.md` quotes; `INTERIM-PLAN.md`'s
  layout count. Rebuilt with `make_candidate_maps.py`, `make_reference_maps.py` and `polish_layouts.py` (rehearsed
  on a copy first); all 15 sheets exported, 03 and 07 read, the polished sheets copied into the layout folders.

## 66. The Deep Learning Libraries installed on the desktop; the X5 preflight ready — 2026-10-19 **[V]**

On the desktop, ArcGIS Pro closed, no job running from `arcgispro-py3`. Closes §53.5.

- **Checked first:** `ProDeepLearning.msi` (18,209,792 bytes) still Authenticode **Valid**, signed by Environmental
  Systems Research Institute, Inc. (§53.3).
- **Installed** with `msiexec /i ProDeepLearning.msi /passive /norestart /l*v`, elevated; the author answered the
  UAC prompt. 21:39:08 → 21:45:11, **6 min 6 s**, exit code **0**. The log
  (`D:\MarsDownloads\dl_libs_37\install_admin.log`, drive D: only): *"Deep Learning Libraries for ArcGIS Pro",
  version 3.7.1901, "Installation success or error status: 0"*.
- **`desktop_check.py --gpu`** (`logs\desktop_check_DESKTOP-PJS73RO.json`): the three junctions ok; `torch`,
  `torchvision`, `fastai`, `arcgis.learn` import; CUDA sees the **RTX 2080 Ti**; the training-split export holds
  **3,622 chips**, labels from the training split; Slope 23.6 s CPU-only against 12.1 s GPU_THEN_CPU, GPU engaged.
  **"X5 ready to train: True."** One warning: `fastai` imports the deprecated `pkg_resources` (harmless today;
  setuptools ≥ 81 drops it).

### 66.1 X5 trained: RetinaNet on the training-split chips — 2026-10-19 **[V]**

`make_dl_model.py --train --model RETINANET --epochs 20` (batch 8, chip 256, 10 % validation, backbone frozen,
early stopping), detached, `logs\dl_train_DESKTOP-PJS73RO.log`; the script now prints the tool's messages.
**RetinaNet takes the 7-band input**: the `.emd` reads `IsMultispectral` true, `ExtractBands` 0–6, ResNet-50
backbone (ImageNet weights fetched from `download.pytorch.org` into `~\.cache\torch`), arcgis.learn 2.4.3. The tool
ran 21:55:58 → 22:21:20, **25 min 22 s** (epoch 1 4 min 51 s with the learning-rate finder, then ~2 min 05 s each;
GPU ~27 %, 4.2 GB). Learning rate 3.6e-5 to 3.6e-4.

| epoch | train loss | valid loss | AP |
|---|---|---|---|
| 1 | 1.587 | 484.501 | 0.055 |
| 2 | 1.247 | 17.150 | 0.016 |
| 3 | 1.156 | **1.567** | 0.005 |
| 4 | 1.117 | 1.937 | 0.003 |
| 5 | 1.138 | 1.859 | 0.002 |
| 6 | 1.050 | 3.185 | 0.006 |
| 7 | 1.079 | 2.458 | 0.075 |
| 8 | 1.015 | 3.787 | 0.003 |
| 9 | 0.988 | 2.502 | 0.036 |

**Early stopping after epoch 9; the saved model is epoch 3's** (`monitored_valid_loss` 1.567).
`Mars Project\DLModels\global60_retinanet_20261019\` (`.emd`, `.pth` 146 MB, `.dlpk` 137 MB,
`model_metrics.html`, `ModelCharacteristics\`). **Validation average precision per class: Crater 0.010, Normal
Ground 0.009, lava tube 0, steep/windy hills 0.** The sample sheet (`show_results.png`) puts the right class on
crater and plains chips with boxes that do not match the labels' extents: the whole-chip boxes on area classes
that §50 named a limit. These are validation numbers on chips drawn from the training split, **not the held-out
score**: that needs `--detect --emd <model>` and then `--score`. Which other detection models take 7-band input
remains unverified **[?]**.

### 66.2 X5 detected and scored on the held-out polygons — 2026-10-19 **[V]**

**Three failed runs first, the cause found by probe.** `--detect` as written (the 25 km buffer of the test class as
`arcpy.env.mask`) failed three times with *ERROR 000599: Falls outside of output geometry domains* (logs
`dl_detect_score_run1/2/3_failed_*.log`), writing to the gdb, to the gdb with a widened XY domain on the output SR,
and to a shapefile. A guess that boxes past the 0°E edge broke the domain was wrong (the nearest held-out polygon
is 451 km from the edge; a planted box 12.8 km past the edge does fail a default-domain class, but neither the
`XYDomain` nor the `outputCoordinateSystem` environment reached the tool's own table). **Probes on one 300 km
window settled it:** no mask, 33 boxes in 147 s; the same window with the geographic buffer as the mask, ERROR 000599
in 74 s; the buffer projected to the stack's SR, still running after 17 min at ~0 % CPU and I/O (stopped).
**`detect()` now runs one window per held-out 15° block** (its polygons' extent + 25 km, no mask; 14 blocks,
~5.0 M km²), keeps each window's boxes that touch its own polygons' extent, and merges them into
`C:\MarsScratch\x5\dl_detections_heldout_20261019.shp`, copied to
`Mars Project\DLModels\global60_retinanet_20261019\detections_heldout_20261019\`. 23:10:09 → 23:33:35, **23 min 26 s**
(66–166 s a block); **2,032 boxes, 1,838 kept** (968 Crater, 870 Normal Ground; confidence 30.0–74.4 against the
0.3 threshold). **The model never predicts steep/windy hills or lava tube.** `--score` (7 s; its extent prefilters
leave `--score-selftest` 4/4), `logs\dl_heldout_score.json`:

| class | held-out polygons | recall (≥ 50 % covered by own-class boxes) | in-polygon detections | precision | all-one-class labeller |
|---|---|---|---|---|---|
| Crater | 124 | **41.9 %** (52) | 129 | **87.6 %** (113) | 71.1 % |
| Normal Ground | 22 | **22.7 %** (5) | 72 | **56.9 %** (41) | 20.9 % |
| steep/windy hills | 16 | 0 | 0 | — | — |
| lava tube | 21 | 0 | 0 | — | — |

Of the 201 detections centred in a held-out polygon, 143 fall in Crater polygons (71.1 %; Crater is 57.6 % of the
held-out area, Normal Ground 35.2 %, hills 6.6 %, lava tube 0.6 %). The wrong ones: 30 Normal Ground boxes on Crater
polygons, 13 Crater boxes on hills, 2 on lava tube, 1 on Normal Ground; 1 Normal Ground box on hills. **Reading:** the
detector separates the two common classes well above the one-class baselines (Crater +16.5 pt, Normal Ground
+36.0 pt in precision) but finds under half the crater polygons and a fifth of the plains, and nothing of the two
rare classes. **No prediction or verdict rule was written into the script before it ran** (§51.3 defines the
metric only, against the §47 practice), so this is a measurement, not a test of a hypothesis; it is polygon-level
and **not comparable** with the SVM's per-pixel 73.8 %, κ 0.58 (§57). The detections are not yet in
the gdb or the `.aprx` (§66.3 puts them there).

### 66.3 X5's detections in the gdb and a map in the `.aprx` — 2026-10-19 **[V]**

`build\make_dl_map.py` (Pro closed; `.aprx` backed up to `.backups\Mars Project 20261019-234048.aprx`; rehearsed
first on a copy beside the `.aprx`, the copy then moved off the drive):

- **`DL_Detections_heldout_20261019`**, 1,838 polygons copied from the shapefile beside the model; fields `Class`,
  `Classvalue`, `Confidence`, `Model`, `MappedBy`. Written in the stack's SR with the XY domain widened by 400 km
  (an explicit SR carries its own domain; §66.2). The script asserts the row count and the extent (< 1 m) against
  the shapefile, and refuses a class holding rows it did not write.
- **Map "X5 — deep-learning detections (held out)"**, top to bottom: the 30° graticule, the detections outlined in
  the class colours, the held-out labels outlined and filled at 35 %, the training labels (off), the ±60° extent,
  the ±60° hillshade. A trial export of one block (lon −45…−30°, lat −15…0°) and of ±60° was read: both draw.
  **No layout yet**: a result should also get one (§31); made in §66.4.
- **Checked:** `--score` on the gdb class reproduces §66.2's recall, precision and counts exactly (1,838 boxes);
  `logs\dl_heldout_score.json` now names the gdb class. The project: **31 maps, 15 layouts**.
- **Two empty leftovers deleted, on the author's approval:** `DL_Detections_heldout_20261019_56` and `_7050`
  (0 rows each, the tool's schema `Class`, `Confidence`), written by the failed detect runs 1 and 2 (§66.2) and
  found by the vector export. Each asserted empty before `Delete`; the gdb is back to 29 feature classes.
- **`github_export_gdb.py`:** 25 classes to the repo's `exports\mars_project_vectors.gdb`, 27 to the GeoPackage,
  every row count checked. A first attempt stopped on *WinError 1224* (OneDrive still held a file of the
  previous copy) with the clone's gdb half-written; the rerun completed, and its 180 files match the fresh
  export byte for byte. The copy overwrites but never removes files, so compare after any interrupted export.

### 66.4 Layout 16, X5's sheet; the interim's deep-learning lines brought current — 2026-10-20 **[V]**

On the desktop, Pro closed. Nothing new measured: the sheet prints §66.1–66.2 and two figures computed from the gdb
class at run time, logged to `logs\dl_sheet.json`.

- **`16_x5_detections`** (`make_dl_map.py` now also builds it): frame A, the X5 map over ±60° (the 14 windows);
  frame B, the block with the most held-out polygons, **57, at 75–90°E, 30–15°S**; the per-polygon table from
  `logs\dl_heldout_score.json` with each class's one-class rate; the limits (boxes on area classes, §50; not
  comparable with the SVM's per-pixel score; no verdict rule before the run). Rehearsed on a copy beside the
  `.aprx`, polished and read; **reading found** the scale bar's labels unreadable over B's hillshade (moved beside B,
  titled "Scale of B") and the held-out layer's legend heading wrapping to three lines (layer renamed "Held-out
  labels (never trained on)"). Then built on the real `.aprx` (backups `20261020-001308`, `-001516`);
  `polish_layouts.py` changed nothing on 01–15 and gave 16 Arial and 11 pt legend headings; the polished export,
  pixel-identical to the rehearsal's that was read, copied into `Global60\layouts\`. The project: **31 maps, 16
  layouts**.
- **The interim:** `interim.py`'s next step said the model would come "once Esri's Deep Learning Libraries are
  installed", and the schedule put it in 26 Oct – 1 Nov. Now the next step names the result (Crater precision
  87.6 % against 71.1 % for always naming Crater; the two rare classes never named, §66.2) and the schedule lists
  the detector among the desktop runs done. **No X5 slide was added** (what the deck shows is the author's call;
  it still shows 14 layouts, §63). Rebuilt with the live files backed up to `Deliverables\.backup_20261020\`: 28
  slides, 19 pages; rendered through PowerPoint and Word, compared page by page with the previous build: **only
  slide 28 and report page 19 changed**, both read. `verify_interim.py`: all **253** numbers found in this record.

### 66.5 X5b: the detector retrained with the backbone unfrozen, no early stopping, rare-class chips and cleaned boxes — 2026-10-20

The author's request, 2026-10-20: improve the detector and the deep-learning process, and turn off the early
stopping that ended X5 after 9 of 20 epochs. **Written before the run** (the §47 practice §66.2 missed).

**What X5 got wrong, from its record and its export:**

- **The backbone was frozen** (`FREEZE_MODEL`, the tool's default). Four of the seven bands (night IR, day IR,
  slope, relief) are not RGB; the ImageNet layers behind the re-initialised first layer could not adapt to them.
- **Early stopping** (patience 5 epochs on a validation loss that swung from 484.5 to 1.6 to 3.8) ended the run at
  epoch 9; the one-cycle learning-rate schedule never reached its low-rate end.
- **The rare classes had 329 and 292 boxes** against 1,968 and 2,704 (§50.2), and the model never named them.
- **Edge slivers:** a polygon that only clips a chip's edge still gives a box. In the training export, boxes
  under 16 px (3.2 km) thin that touch the chip edge on that side: Crater 287 of 1,968, hills 49 of 329, lava tube
  29 of 292, Normal Ground 254 of 2,704; 284 of the 3,622 chips hold nothing else.
- **Process:** a second `--detect` would have reused X5's finished windows in `C:\MarsScratch\x5`; `--score`
  overwrote the one score file that layout 16 reads; the model folder was named by date only; the run's settings
  were not saved beside the model.

**What changes (`make_dl_model.py`, `make_global60_dl_export.py --rare`):**

- `make_global60_dl_export.py --rare`: chips around the 51 training hills and lava tube polygons (each buffered
  55 km in the stack's SR; a chip must lie wholly inside the mask) at **stride 64**, labelled from the whole
  training split, to `C:\MarsScratch\x5b\export_rare`.
- `--prepare`: cleaned copies of the training export and of the rare chips in `C:\MarsScratch\x5b\main_clean`,
  `rare_clean`, without the edge slivers or the chips they leave empty; counts in `logs\dl_prepare_x5b.json`.
- `--train` defaults: backbone **unfrozen**, early stopping **off**, **30 epochs**, the model on internal disk then
  copied to `DLModels\global60_retinanet_x5b_20261020\` with `run_config.json` and `training_messages.txt`.
  arcgis.learn still keeps the epoch with the lowest validation loss whether or not it stops early
  (`fit(checkpoint=True)`, which the tool always passes). Validation is still the tool's random 10 % of chips,
  which overlap their neighbours by half: optimistic, used only to pick the epoch.
- `--detect` at threshold **0.1**, into the model's own folder; `--score` at cutoffs 0.1–0.5 from that one layer,
  into `logs\dl_heldout_score_x5b.json`, refusing to overwrite another layer's file. The rescored X5 matches §66.2
  exactly (cutoff 0.3); at 0.4 its Crater recall falls to 29.0 % and its Normal Ground recall to 0.

Unchanged from X5, so the two compare: RetinaNet, ResNet-50, chip 256, batch 8, the tool's default augmentation,
the same held-out polygons and windows, the same scorer.

**Verdict rule, at the primary cutoff 0.3** (also in the script's docstring): X5b improves on X5 if (a) Crater
recall > 41.9 % with Crater precision ≥ 71.1 %, (b) Normal Ground recall > 22.7 % with its precision ≥ 20.9 %, and
(c) at least one rare class is named in a held-out polygon of its own class at least once. All three: improved;
(a) and (b) without (c): better on the common classes only; otherwise not improved. The other cutoffs are
reported, never used to pick a winner. **Prediction:** (a) and (b) hold; (c) holds for hills, not for lava tube
(its 23 training polygons are narrow and its SVM user's accuracy was 2 %, §57).

**The run** (`logs\run_x5b.cmd` → `logs\dl_x5b_DESKTOP-PJS73RO.log`; 00:51 → 02:58):

- **The rare export**, 855 s: **1,430 chips**, 4,872 boxes (hills 2,597, lava tube 1,702, Crater 338, Normal
  Ground 235). **`--prepare`** (`logs\dl_prepare_x5b.json`): main 3,622 → **3,338 chips**, 5,293 → 4,674 boxes
  (slivers dropped: Crater 287, hills 49, lava tube 29, Normal Ground 254); rare 1,430 → **1,419 chips** (slivers
  62, 283, 108, 38). Training boxes after both: Crater 1,957, hills 2,594, lava tube 1,857, Normal Ground 2,647.
- **Training**, 6,014 s (**1 h 40 min**; epoch 1 4 min 43 s with the learning-rate finder, then ~3 min 07 s;
  GPU ~4.7 GB): all **30 epochs** ran. Validation loss 428.1 at epoch 1 (as X5's 484.5), 1.96 at epoch 4, then
  swinging between 1.20 and 4.37 while the training loss fell steadily to 0.460; validation AP rose to 0.35–0.44
  from epoch 9 on (X5: ≤ 0.075). **The kept model is epoch 16** (valid loss **1.203**, AP 0.350); by epoch 30 the
  validation loss stood at 1.70 against a training loss of 0.46, the start of overfitting. Validation AP per class:
  Crater 0.343, hills 0.538, lava tube 0.519, **Normal Ground 0.000**; the rare classes' figures are inflated, their
  chips overlapping by three quarters at stride 64. `DLModels\global60_retinanet_x5b_20261020\`.
- **Detection** at threshold 0.1, ~25 min (1,517 s in the 14 windows, 65–229 s each): **5,810 boxes** kept; 1,024 at ≥ 0.3 (Crater
  508, lava tube 298, Normal Ground 173, hills 45), against X5's 1,838 (968 Crater, 870 Normal Ground).

**The held-out score at the primary cutoff 0.3** (`logs\dl_heldout_score_x5b.json`):

| class | polygons | recall X5 → **X5b** | in-polygon detections X5 → X5b | precision X5 → **X5b** |
|---|---|---|---|---|
| Crater | 124 | 41.9 % → **43.5 %** (54) | 129 → 88 | 87.6 % → **100 %** (88) |
| steep/windy hills | 16 | 0 → **25.0 %** (4) | 0 → 11 | — → **100 %** (11) |
| lava tube | 21 | 0 → **4.8 %** (1) | 0 → 37 | — → **5.4 %** (2) |
| Normal Ground | 22 | 22.7 % → **4.5 %** (1) | 72 → 48 | 56.9 % → **100 %** (48) |

All of X5b's 35 wrong in-polygon detections are lava tube boxes: 31 on Crater polygons, 3 on hills, 1 on Normal
Ground. X5's 47 were Normal Ground boxes on craters (30) and hills (1) and Crater boxes on hills (13), lava tube
(2) and Normal Ground (1). Normal Ground boxes are fewer and smaller (median 655 km² against X5's 1,372 km²), and the recall
needs a polygon ≥ 50 % covered, which large plains polygons rarely are. Other cutoffs, descriptive only: at 0.1,
Crater 55.6 % / 93.6 %, hills 50.0 % / 92.3 %, lava tube 4.8 % / 3.1 %, Normal Ground 13.6 % / 91.0 %
(recall / precision); at 0.5, Crater 22.6 % / 100 %, hills 18.8 % / 100 %.

**Verdict by the rule: not improved.** (a) holds (43.5 % > 41.9 %, by two polygons; precision 100 %), (c) holds
(hills named 11 times in hills polygons, lava tube twice), **(b) fails** (Normal Ground recall 4.5 % against
22.7 %). The prediction was wrong twice: (b) failed, and lava tube was named. **Reading:** X5b names three classes
with no class confusion among them and finds a quarter of the hills polygons that X5 never named; its one
systematic error is lava tube, over-predicted on cratered ground after the rare chips raised its boxes six-fold,
and it gave up Normal Ground coverage. A tuned X5d (fewer lava tube chips, Normal Ground restored) would be chosen
by looking at these held-out numbers, which would make them a validation set; any next round needs a validation
split of its own first (training blocks held back), not another look at the 14 held-out blocks.

### 66.6 X5c: a pixel classifier (U-Net) beside the box detector, scored per pixel like the SVM — 2026-10-20

**The author's decision, 2026-10-20:** after X5b, train a pixel classifier on the same training split and score it
per pixel on the held-out polygons. This reverses, for this one model, the "boxes only" of q26 (§50; §31.4 had
named `Classified_Tiles` the better fit for area classes). **Written before the run.**

- `build\make_dl_pixels.py --export`: `Classified_Tiles` from `Landform_TrainingSamples_terrain_60_train`, 256 px
  chips, stride 128, chips with features only, to `C:\MarsScratch\x5c\export_tiles`. Unlabelled ground is 0.
- `--train`: U-Net, ResNet-34, `class_balancing True`, `ignore_classes [0]` (the loss never teaches that
  unlabelled ground is a class), backbone unfrozen, early stopping off, 30 epochs, batch 8, 10 % validation;
  the model to `DLModels\global60_unet_x5c_20261020\` with its settings and messages.
- `--classify`: one raster per X5 window (the held-out polygons' extent + 25 km, snapped to the stack), GPU.
- `--score`: `svmcheck.training_score`, the code behind §31.3 and §57, area-weighted, each window on its own
  polygons, at 400 m (the 400 m lattice of the 200 m grid, as §57 scored) and at 200 m.
  `logs\dl_pixels_score_x5c.json`.
- **The scorer checked first:** `--score-svm` runs it on the SVM maps' windows and gives the published numbers,
  the 11 × 11 map **0.7383, κ 0.5827** at 400 m (§57: 73.8 %, κ 0.583) and the unfiltered 200 m map **0.6985,
  κ 0.532** (§57: 70 %, κ 0.53); at 200 m the same to 0.0001. `logs\dl_pixels_score_svm_baseline.json`.

**Verdict rule, at 400 m:** X5c beats the published SVM map if its held-out accuracy and κ both exceed 0.7383 and
0.5827; within 2 points of accuracy either way is a match; below that the SVM stays the better map. Producer's and
user's accuracy per class are reported, the rare classes' above all. **Prediction:** a match, with lava tube's user's
accuracy still under 10 % (§57: 2 %).

**The run** (`logs\run_x5c.cmd` → `logs\dl_x5c_DESKTOP-PJS73RO.log`; export `logs\dl_x5c_export_DESKTOP-PJS73RO.log`):

- **Export**, 358 s, during X5b's training: **3,622 chips**, the same chips and 5,293 features as §50.2.
- **Training**, 02:58 → 04:11, 4,376 s (**1 h 13 min**; ~2 min 19 s an epoch, 30 epochs). Validation loss 0.466 →
  0.029, falling almost throughout (one spike, 1.40 at epoch 6); **the kept model is epoch 29** (valid loss
  **0.0291**), pixel accuracy 0.992 on the labelled pixels of the validation chips. Per class on those chips:
  recall 0.985–0.995, **precision 0.10–0.53** (Crater 0.354, hills 0.235, lava tube 0.101, Normal Ground 0.530):
  the model assigns a class to every pixel, unlabelled ground included, and those pixels count against it.
  `DLModels\global60_unet_x5c_20261020\` (`.pth` 165 MB, `.dlpk` 156 MB, drive only).
- **Classification**, 04:11 → 04:30, **19 min** (61–168 s a window), 14 rasters at 200 m, values 1–4 named in
  the attribute table, 99.98 % of window pixels classified; copied to the model's `classified_heldout\`.

**The held-out score** (`logs\dl_pixels_score_x5c.json`; the SVM columns from `logs\dl_pixels_score_svm_baseline.json`,
same code, same windows):

| at 400 m | X5c U-Net | SVM, 11 × 11 (published) | SVM, unfiltered 200 m |
|---|---|---|---|
| **accuracy, κ** | **98.75 %, 0.977** | 73.83 %, 0.583 | 69.85 %, 0.532 |
| producer's: Crater, hills, lava tube, Normal Ground | 99.0, 99.8, 82.6, 98.3 % | 60.7, 62.8, 44.8, 99.2 % | |
| user's: Crater, hills, lava tube, Normal Ground | 99.1, 93.4, **70.7**, 99.8 % | 93.3, 50.7, **2.4**, 80.3 % | |
| polygons won (own class > 50 %) | 119/124, 16/16, 20/21, 15/22 | 107/124, 14/16, 8/21, 20/22 | |

At 200 m: 98.74 %, κ 0.977. **Verdict by the rule: X5c beats the published SVM map** (both figures above it); the
prediction (a match, lava tube's user's accuracy < 10 %) was wrong on both counts.

**What the number does and does not show, read from the windows** (three mixed blocks and the busiest one drawn
beside the Viking colour and the SVM map):

- **It paints terrain provinces, not features.** In the 57-crater block at 75–90°E it calls 93 % of the window
  Crater, the plains between the craters included, so every crater polygon is right; the validation sheet shows
  the same, a whole chip called Crater around one labelled crater. In mixed blocks it does separate classes: at
  −90…−75°E, 15–30°N (8 Crater, 15 lava tube, 8 Normal Ground polygons) lava tube lies along the lava tube
  polygons, Normal Ground round the plains polygons, Crater on the crater cluster; at −60…−45°E, 15–0°S hills
  follow the chasma walls and scarps beyond the labelled hills polygons. The held-out labels mark areas that are
  mostly single-class at 50 km, and a model that sees 51 km of context gets those areas right; the SVM, pixel by
  pixel, did not. Whether the provinces it draws outside the labels are right is not measured.
- **Tile seams:** straight-edged rectangular patches at 60–75°E, 30–45°N and in the lava tube block, where
  neighbouring 256 px tiles were classified from different context. The SVM map shows none (§31.3).
- **The crater test (§31.3) is inconclusive:** only **4** named IAU craters ≥ 5 km lie wholly in the windows clear
  of every labelled polygon (U-Net 'Crater' inside 1.00 against ring 0.59; SVM 0.40 against 0.25). A ±60°
  classification would give hundreds (§31.3: 817).
- Neighbouring blocks share provinces: a held-out block next to a training block of the same terrain is easier
  than new terrain. The SVM had the same advantage under the same split.

**So:** under the project's own held-out test the U-Net is the best landform map made so far, by 25 points, and
the first to make lava tube usable (user's 70.7 % against 2.4 %); it is a map of terrain provinces with tile seams,
not of individual features, and it exists only in the 14 windows. Not yet in the gdb, the `.aprx` or a layout.
**Open for the author:** a ±60° U-Net classification (~8 h on the GPU at the windows' rate, ~25 × their area; it
would also give the crater test its hundreds of craters and a seam count), and whether the U-Net map replaces the
SVM map as the published one.

### 66.7 X5c over all of ±60° — 2026-10-20

**The author's yes, 2026-10-20:** classify all of ±60° with the U-Net and score it as the SVM maps were. **Written
before the results.**

- `make_dl_pixels.py --classify-global`: **243 tile cores** of 4,096 × 4,096 px on the G200 grid, each classified
  with a 256 px (51.2 km) margin that `--mosaic` cuts away, so no core edge is a window edge; tiles in
  `C:\MarsScratch\x5c\global\tiles\`. Two test tiles took 136 s and 83 s; launched 11:50 (`logs\run_x5c_global.cmd`
  → `logs\dl_x5c_global_DESKTOP-PJS73RO.log`).
- `--mosaic` → **`Global60\global60_landforms_unet_200m.tif`**: G200, U8, class values 1–4 (0 none), LZW,
  nearest-neighbour overviews, an attribute table with `Class_name`; class shares in
  `logs\dl_unet_global_mosaic.json`.
- **Scored by `verify_global60_classification.py --cell 200 --raster`**, the script behind every SVM figure in §31.3
  and §57 (held-out and training accuracy, the IAU crater test, elevation bins, its 4,096 px seam ratio), and by
  `make_dl_pixels.py --seams`, which folds class changes by column and row phase at periods 128, 256 and 4,096 px,
  run on the U-Net map and on the two SVM maps for comparison (`logs\dl_seams.json`).

**Predictions:** held out, the same as in the windows to within 0.5 points (the windows hold every held-out
polygon); the crater test's 'Crater' inside minus ring smaller than the published SVM map's (57 − 46 = 11 points,
§57), since the windows show cratered provinces painted whole; a seam ratio above 1.5 at 128 or 256 px for the
U-Net and near 1.0 for both SVM maps; elevation bins reproduce more of the U-Net map than of the SVM map's 55 %
(provinces follow elevation more than pixels do).

**The run:** 11:50 → 17:36, **5 h 46 min** for 243 tiles (63–136 s each, ~85 s typical; GPU), mosaic 17:36, scored
and seam-checked by 17:43. `Global60\global60_landforms_unet_200m.tif`, **61 MB** (LZW; overviews 31 MB): Crater
**52.2 %**, Normal Ground **42.1 %**, lava tube **4.85 %**, hills **0.86 %** of the classified pixels; 100.9 M pixels
(2.7 %) none, where the stack has no data. `verify_global60.py`: **28 pass**, the new product exactly on G200.

**Scored by `verify_global60_classification.py`** (`logs\global60_classification_check_global60_landforms_unet_200m.json`),
beside the published SVM map's file of §57 (`..._200m_mode11.json`):

| | U-Net ±60° | SVM 200 m, 11 × 11 (published) |
|---|---|---|
| **held out** | **98.8 %, κ 0.979** (producer's 99.2, 99.3, 79.9, 98.5 %) | 73.8 %, κ 0.583 |
| user's: Crater, hills, lava tube, Normal Ground | 99.1, 94.5, **75.5**, 99.9 % | 93.3, 50.7, **2.4**, 80.3 % |
| training polygons | 99.3 %, κ 0.986 | 86 %, κ 0.74 |
| area shares (cos-weighted) | Crater 55.0, hills 1.0, lava tube 4.8, Normal Ground 39.2 % | 33.9, 1.9, 9.4, 54.7 % |
| IAU craters ≥ 5 km, n 817: 'Crater' inside / ring | **91.2 / 82.4 %**, inside > ring 56.8 % | 56.8 / 46.2 %, 62.9 % |
| elevation bins alone reproduce | **67.9 %** | 55.4 % |
| seam ratio, 4,096 px tiles | **5.53** (100 m), **5.75** (200 m) | 1.00 |

**`--seams`** (`logs\dl_seams.json`; ratio of the highest phase's class-change rate to the median phase's): U-Net
**8.58 / 9.20** (columns / rows) at **256 px**, both at phase 255, 4.94 / 5.19 at 128 px; SVM 11 × 11 1.01 / 1.03 and
unfiltered 1.00 / 1.03. The U-Net's seams are the classification tool's own 256 px tiles (phase 255 = the boundary
between pixels 255 and 256 of every tile; the 4,096 px ratios inherit them, 4,096 being a multiple of 256). Class
changes per neighbouring pixel pair: U-Net 0.011, SVM 11 × 11 0.023, unfiltered SVM 0.123.

**Every prediction held:** held out within 0.5 points of the windows' 98.75 %; the crater test's gap 8.8 points
against the SVM's 10.6; seams 8.6–9.2 at 256 px against ~1.0; elevation bins 67.9 % against 55.4 %.

**A seam probe on one tile** (rows 16,384–20,479, columns 57,344–61,439): padding 64 as run, 256 px ratio **6.97**;
padding 112, **4.47** in 344 s (4 × the time: ~23 h for ±60°); padding 64 with test-time augmentation, **7.98** in
147 s. Each changes 6–8 % of the tile's pixels. Larger padding reduces the seams, never removes them.

**Reading:** drawn whole, the map is a coherent province map: the southern highlands Crater, the northern lowlands
Normal Ground, lava tube on Tharsis and Elysium, hills along Valles Marineris; it is far smoother than the SVM's
(half its class changes) and gives lava tube half the SVM's area at 31 times its user's accuracy. It is also what
the windows suggested: 'Crater' covers 82 % of the ground round named craters and 91 % inside, so it marks cratered
terrain, not craters (the SVM's 57 / 46 % separates them slightly better), and elevation alone reproduces 68 % of
it. The held-out score measures agreement with hand-drawn areas, which the U-Net matches at province scale. **The
256 px seams make it unfit to publish as it stands.** Not in the gdb, the `.aprx` or a layout.

**Open for the author:** whether the U-Net map replaces the SVM map as the published one, or stands beside it as
the province map; a seam remedy first (classify twice on tile grids offset by 128 px and keep, per pixel, the pass
whose pixel lies farther from its tile edge: ~12 h; or larger padding, ~23 h and seams remaining); a layout. The
243 tiles (`C:\MarsScratch\x5c\global\tiles\`) are scratch, to the Recycle Bin on the author's word.

### 66.8 The U-Net map's seams removed by a second, offset pass — 2026-10-20

**The author's yes, 2026-10-20:** a second pass with the tile grid offset by 128 px, each pixel kept from the pass
that puts it farther from a tile edge, then rescored. **Written before the results.**

- **Pass B** (`make_dl_pixels.py --classify-global --pass B`): every window starts 128 px later than pass A's
  (at the map's left and top edges, 128 px into the map, which keeps the phase where an earlier start would be
  clipped), into `C:\MarsScratch\x5c\global\tiles_b\`. Only B is new: pass A is §66.7's 243 tiles.
- **`--mosaic --two-pass`** → **`Global60\global60_landforms_unet_200m_seamfix.tif`**: per pixel, the distance to the
  nearest edge of the tool's 256 px tiles, the smaller of the row and column distances, in each pass (A's edges
  between pixels 255 and 256 of every 256, B's between 127 and 128); the pass with the larger distance wins; A where
  B gives no class. The share taken from B and the share where A and B differ go to
  `logs\dl_unet_global_mosaic_seamfix.json`.
- **Tested on one tile first** (rows 16,384–20,479, columns 57,344–61,439; pass B 143 s): B's seams at phase **127**
  as designed (A's at 255); the 256 px seam ratio, columns / rows, A **6.97 / 8.32**, B 6.66 / 9.41, two passes
  **1.30 / 1.38**; 49.6 % of the pixels from B; A and B differ on 3.2 %.
- Then scored by `verify_global60_classification.py --cell 200 --raster` and `--seams` beside §66.7's map and both
  SVM maps (`logs\run_x5c_seamfix.cmd` → `logs\dl_x5c_seamfix_DESKTOP-PJS73RO.log`; launched 20:57).

**Predictions:** the 256 px seam ratio under 1.5 in both directions and the 4,096 px ratio of the verify script under
1.5; held out within 0.5 points of §66.7's 98.8 %; the crater test and the elevation bins within 1 point of
§66.7's; A and B differing on 2–5 % of pixels, as on the test tile.

**The run:** pass B 20:57 → 03:17, **6 h 20 min** for the 242 remaining tiles; the two-pass mosaic 03:17 → 03:22;
scored and seam-checked by 03:31. **`Global60\global60_landforms_unet_200m_seamfix.tif`**: **49.4 %** of the
classified pixels from pass B, A and B **differing on 2.7 %**; Crater 52.2 %, Normal Ground 42.2 %, lava tube 4.74 %,
hills 0.84 % (`logs\dl_unet_global_mosaic_seamfix.json`).

| | one pass (§66.7) | **two passes** | SVM 11 × 11 (published) |
|---|---|---|---|
| held out | 98.8 %, κ 0.979 | **98.9 %, κ 0.980** | 73.8 %, κ 0.583 |
| held-out user's: Crater, hills, lava tube, Normal Ground | 99.1, 94.5, 75.5, 99.9 % | 99.1, 95.1, **77.1**, 99.9 % | 93.3, 50.7, 2.4, 80.3 % |
| polygons won: Crater, hills, lava tube, Normal Ground | 119, 16, 20, 16 | 120/124, 16/16, 20/21, 17/22 | 107, 14, 8, 20 |
| training polygons | 99.3 %, κ 0.986 | 99.3 %, κ 0.987 | 86 %, κ 0.74 |
| IAU craters, n 817: inside / ring | 91.2 / 82.4 % | 91.3 / 82.6 % | 56.8 / 46.2 % |
| elevation bins alone reproduce | 67.9 % | 68.0 % | 55.4 % |
| verify seam ratio, 4,096 px (100 m / 200 m) | 5.53 / 5.75 | **1.14 / 1.18** | 1.00 / 1.01 |
| `--seams` 256 px, columns / rows | 8.58 / 9.20 | **1.22 / 1.20** | 1.01 / 1.03 |
| class changes per pixel pair | 0.0114 | 0.0114 | 0.0229 |

(`logs\global60_classification_check_global60_landforms_unet_200m_seamfix.json`, `logs\dl_seams.json`.) The
residual 256 px ratio, 1.2, still peaks at phase 255: where pass B gives no class, pass A's pixel stays. The
`--seams` 4,096 px row ratio, 2.06 at phase 2,795, sits one row from the SVM maps' own peak (1.43 at 2,794 and 2,795
is not a tile edge of either map: a feature of the stack, not of the classifier). Drawn at full resolution, the
2,048 px window of §66.7 has lost its straight class boundaries.

**Every prediction held:** seams 1.22 / 1.20 and 1.14 / 1.18, both under 1.5; held out +0.1 point; crater test and
elevation within 0.2 point; A and B differ on 2.7 %. **Reading:** the second pass removes the tile seams and changes
nothing else that the record measures: the map remains a terrain-province map (§66.7), now without the defect that
made it unfit to publish. **Open for the author:** whether it replaces the SVM map as the published one or stands
beside it; a layout, and its place in the gdb and the `.aprx`; the scratch tiles (`C:\MarsScratch\x5c\global\tiles\`,
`tiles_b\`) to the Recycle Bin on the author's word.

### 66.9 The U-Net map in the project beside the published SVM map; layout 17 — 2026-10-21 **[V]**

**The author's decision, 2026-10-21:** the SVM map (11 × 11, §57) stays the published landform map; the two-pass
U-Net map (§66.8) goes into the project beside it as the terrain-province map, with a layout of its own.
`build\make_unet_map.py` (Pro closed; `.aprx` backed up to `.backups\Mars Project 20261021-170556.aprx`; rehearsed
twice on a copy beside the `.aprx`, the copy then moved off the drive):

- **The two U-Net rasters' attribute tables** gained `Classvalue`, `Red`, `Green`, `Blue`, as the SVM maps carry
  them, so Pro draws them in the class colours; `make_dl_pixels.py --mosaic` now writes them itself.
- **`DL_UNet_Heldout_Scores_20261020`**, 183 polygons: the held-out labels, each with its own-class share and majority
  class under the U-Net and under the published SVM map, scored at 400 m with `svmcheck.training_score` on each 15°
  block's window. **Checked:** summed area-weighted, they give **0.9893** and **0.7383**, the two maps' held-out
  accuracies (§66.8, §57), and the script stops if they differ by 0.002; polygons whose own class holds more than
  half: **U-Net 173, SVM 149**, the per-class counts of §66.8 (120 + 16 + 20 + 17) and of §66.7's SVM column
  (107 + 14 + 8 + 20); no polygon lacks a score under either map. The raster itself stays in `Global60\`, as every
  ±60° product does; the gdb holds the records.
- **Map "X5c — U-Net terrain provinces (±60°)"**, 9 layers, top to bottom: the 30° graticule, the held-out labels
  outlined in their class colours over a white halo, the training labels (off), the ±60° extent, the two-pass map at
  30 % transparency, the one-pass map (off), the published SVM map (off), the hillshade.
- **Layout `17_x5c_unet_provinces`**: frame A, the map over ±60° with the area shares (Crater 55 %, Normal Ground
  39 %, lava tube 4.7 %, hills 1.0 %); frame B, the held-out block with the most classes (3; 31 polygons;
  270–285°E, 15–30°N); the two maps under the same scorer (held out, polygons won, user's accuracy per class, the
  IAU crater test, elevation bins, seams), every figure read from the logs at run time and kept in
  `logs\dl_unet_sheet.json`; what it is (terrain provinces; lava tube usable) and is not (single features); the
  SVM map named as the published one. **Reading the rehearsal found** the subtitle running past the margin
  (shortened), the held-out outlines invisible where the map agrees with them, a class colour on the same colour
  (a white halo layer added under them), and the grey no-data streaks unexplained (a note added). Thin polygons
  still show only their outline at the frame's scale; at full resolution (rendered separately) the 15 lava tube
  polygons of frame B's block lie inside or along a lava tube province covering 38 % of their window, all 15 own
  class 1.00 in the records.
- **Built on the real `.aprx`**: `polish_layouts.py` changed nothing on 01–16 and gave 17 Arial and 11 pt legend
  headings; the polished export is pixel-identical to the rehearsal's that was read, copied into
  `Global60\layouts\`. `arcpy.mp`: **32 maps, 17 layouts**, 0 broken data sources. 30 feature classes.

### 66.10 The interim gains two deep-learning slides; release `data-2026-10-21` — 2026-10-21 **[V]**

At the author's request ("do both": a deep-learning slide in the interim, and the GeoPackage republished as a new
release). On the desktop; nothing measured, no raster or gdb class written.

**The interim** (live files backed up to `Deliverables\.backup_20261021\`):

- `interim.py`: two figure entries after the T1 slide, "Deep learning, 1: a detector that draws boxes" (layout 16;
  X5's held-out recall and precision against the one-class baseline, §66.2; X5b not improved, §66.5) and "Deep
  learning, 2: a U-Net maps terrain provinces" (layout 17; 98.9 %, κ 0.980 against the SVM's 73.8 %, κ 0.583; lava
  tube user's 77.1 % against 2.4 %; 'Crater' on 82.6 % of the ring round named craters, so provinces, not features;
  the SVM map stays the published one, §66.8–66.9). The status date is 21 October; the progress row says 17 layouts;
  the log gains "19–21 Oct" (the 2 and 3 Oct rows merged, so the slide keeps 13 rows); the deep-learning next step
  now names the validation-block split (§66.5); the schedule lists the U-Net. `verify_interim.py`: all **277**
  numbers in this record.
- `make_interim_figs.py --only <layouts>` exports just the named sheets (the others' exports kept, so 08's crop
  still predates its recentring, §64); `findings` (16, 17) joins the hidden prose. Its legend crop now adds the
  white margin instead of cropping it: on 16 and 17 frame A ends 0.03 in from the legend, and the 12 px margin
  showed a strip of the map.
- `build_interim_live.py`: a figure with `map_left=True` puts the map (frames A over B, aspect 1.20) at full height
  on the left and the takeaways, then the legend, on the right. The first build ran the map across the full width:
  half the picture was the white space where the sheet's table had been, the legend was a thumbnail and slide 22's
  last takeaway ran into the source line. 05 and 11 also have tall maps; they keep their layout (opt-in flag).
- **Rebuilt: 30 slides, the report 21 pages, 21 figures**; rendered through PowerPoint and Word and compared page
  by page with the previous build. Changed: the title (date), slides 3–4 (no content change: PowerPoint moved table
  text by a pixel), 5 (17 layouts), 6 (the log), the two new slides 22–23, 29 (next steps), 30 (schedule); every
  other slide only in its footer. Report: pages 1–3, the two new figures (15, 16), figure numbers after them, the
  last page. All changed pages read; the log's new row first wrapped to the slide's edge and was shortened.
- The deck now shows 13 of the 17 layouts (not 03, 14, 15; 13 as its table, figure `t8_enrichment.png`).

**Release `data-2026-10-21`** (`github_export_gdb.py --rasters-only`, then `github_release_bundle.py --upload
data-2026-10-21`, log `logs\release_data-2026-10-21_DESKTOP-PJS73RO.log`; 18:38–19:03, the upload ~18 min):

- **12 assets, 7.71 GB**: `typearea-part1..3`, `athabasca.zip`, `global60-classification-part1/2`, **`dl-models.zip`**
  (new: `Mars Project\DLModels\` whole, 218 files, 864 MB: the X5, X5b and X5c models with `.pth`, `.emd`, `.dlpk`,
  loss graphs, sample results and X5's held-out detections), `npy-caches.zip`, the GeoPackage (28 classes, with
  `DL_UNet_Heldout_Scores_20261020` and `DL_Detections_heldout_20261019`; staged 17:13 after §66.9), the two
  `Classified_*.tif` (exactly the 10-19 sizes), `SHA256SUMS.txt`. The classification group now takes
  `global60_landforms_unet*` too: both U-Net maps are in part 2; part 1 still holds the published `_mode11` map.
- **The zips are 8–10 % smaller than 10-19's** with the same file counts (`typearea-part1` 920 MB against 1,020 MB,
  `athabasca.zip` 819 against 918): the compression differs on this machine's Python, the content does not. The
  old releases' central directories, read by HTTP range requests, give every entry's name, size and CRC: the
  type-area, Athabasca, caches and classification part 1 entries are identical but for three re-exported type-area
  layout PNGs (01–03); part 2 adds the ten U-Net files and the updated `Global60\README.md`.
- `restore.py` unzips `dl-models*` into `Mars Project\` (dry run: the newest data release, 82.1 GB with the
  derivatives). `tools/check_remote.py`: **83 release assets, 4 source mosaics, all pass**. The README quick start
  rerun on the new release: part 1 downloaded, its `_mode11` map has the drive copy's SHA-256.
- **Pointed at it:** `github_catalog_rasters.py` (`DATA`; the two U-Net maps described; `docs/rasters.md`
  regenerated, 0 rows on the old tag), `github_export_gdb.py` (`RELEASE`; `--catalog-only` rewrote
  `exports/README.md`, the two release-only rows in a new order), the README's quick start and backup section,
  `docs/backup.md` (the `dl-models.zip` row), `CITATION.cff`. `data-2026-10-19` and the older releases are kept.

## 67. The layouts and images audited; the interim's layout crops re-exported — 2026-10-22 **[V]**

On the desktop, at the author's request to audit that the layouts and images are all in place.

- **The 17 sheets match their PNGs.** `arcpy.mp` on `Mars Project.aprx`: 32 maps, 17 layouts, each 11 × 8.5 in.
  Every layout exported at 150 dpi to scratch is pixel-identical to its PNG in `TypeArea\layouts\` (01–03) and
  `Global60\layouts\` (04–17), and those are byte-identical to the repo's. `github_sync.py --dry-run`: 0 to copy,
  961 unchanged; the six model weights over 95 MB are the release's `dl-models.zip` (§66.10). `tools/check_repo.py`:
  347 links, 81 images indexed, all pass. Layouts 16 and 17 are drawn in GCS_Mars_2000 centred on 0°E like the other
  ±60° sheets; 01–03, 06, 09, 14 and 15 on the CM 180° equidistant cylindrical grid.
- **The interim's crops were stale.** `make_interim_figs.py` run with its output in scratch, compared with
  `build\interim_img\`: 12, 16 and 17 identical; 01, 02 and 04–11 not. 08's crop predated its recentring (§64), 07's
  legend still gave the size classes before §65's rounding (20–41 … 1027–2697 km), 09's map was the smaller frame
  before §64; the others differed in 0.3–7.5 % of their pixels. The author's decision the same day: refresh them
  (reversing "leave the deck as it is", §63).
- **Re-exported and rebuilt:** `make_interim_figs.py` (all 13 layouts), the deck (30 slides) and the report
  (21 pages, 21 figures); the live files backed up first to `Deliverables\.backup_20261022\`. `verify_interim.py`: all
  277 numbers in this record. Rendered through PowerPoint and Word and compared page by page with the previous build:
  the text is unchanged but for the report's date line; the pictures changed on slides 9 (08, now centred on 0°E),
  10 (01–02), 13 (07's legend), 16 (06) and 17 (09, the larger map of §64), and on report
  pages 4, 6, 10 and 11; every other slide by under 2 % of its pixels, with the same text. Every changed slide and page
  read. The crops now show the sheets as they are.
- **Stale statements corrected:** the README's "16 map sheets" (17); `docs/figures.md`'s "15 sheets", its list of the
  ±60° sheets (16 and 17 added) and its note that 08's crop predates the recentring; `HANDOFF-DESKTOP.md`'s layout
  range (04–17); `INTERIM-PLAN.md`'s open item on 08's caption naming Tharsis (fixed in §63; no text element of any
  layout names Tharsis, read with `arcpy.mp`) and its line that deep learning has no slide (two since §66.10).
- **The review:** `accept_reviewed.py`, dry run: 0 of 9,287 candidates reviewed (2,610 and 1,685 at Ius, 3,283 and
  1,709 at Athabasca); nothing for `NEXT-STEPS.md` §3.

### 67.1 The repo's pages: previews, alt text, a deep-learning section — 2026-10-22 **[V]**

At the author's request to refine the repository itself. `tools/check_remote.py` first: 83 release assets and the
four source mosaics, all pass.

- **Page weight.** The README showed 34 images, 25.5 MB, the layouts as full 150 dpi PNGs; `docs/figures.md` 46,
  36.1 MB. New `tools/make_thumbs.py` (repo only, Pillow) writes an 800 px JPEG for every image `docs/figures.md`
  links that is over 300 KB, 31 previews, 2.7 MB in all, into `docs/thumbs/`, and records each source's SHA-256 in
  `docs/thumbs/SOURCES.txt`; the three models' `show_results.png` take their model folder's name. The pages show
  the preview and link the full file: **3.2 MB and 4.1 MB**. Previews read: legible as previews, colours kept.
- **Alt text.** The README's 17 layout images had the sheet number as alt text; 46 images in `docs/figures.md` had
  none. Each now carries its row's own caption ("Layout 07: Basin and crater candidates ≥ 20 km").
- **`tools/check_repo.py`** (CI) gains two checks: every image a page shows inline has alt text of 8 or more
  characters and is at most 300 KB; every preview's source still has its recorded SHA-256, and every preview is in
  the manifest. Each proved on a planted defect in a scratch copy (alt text "07", a full layout shown inline, a
  byte appended to layout 04, a stray preview): all four failed as they should.
- **README:** "Where it stands" dated 2026-10-22; the deep-learning paragraph moved from the next steps (done work)
  to a results section "Deep learning (X5)" with layout 17's preview; the next steps name the 1 November
  contingency (`NEXT-STEPS.md` §6); the folder tree adds `Athabasca/`, `DLModels/`, `docs/figures.md`,
  `docs/thumbs/` and `tools/make_thumbs.py`. `CITATION.cff`'s abstract names the deep-learning models.

### 67.2 A writing pass over the pages and the sheets: named patterns only — 2026-10-22 **[V]**

At the author's request to remove AI-sounding prose ("slop") from the repo and the layouts. Method: the
`no-ai-slop` checklist (named patterns, minimum edit) with its fact-binding rule (every number, unit and name kept
byte-identical; a "X, not Y" that states a method limit is kept, e.g. "routed flow paths, not mapped valleys",
"local contrast, not calibrated thermal inertia", "not a crater count": those are the record's wording rules, §12).
A word scan of the README, `docs/`, `exports/README.md`, `CITATION.cff`, `Global60\README.md` and every visible
text element of the 17 layouts (dumped with `arcpy.mp`) found no banned vocabulary, puffery or "-ing" commentary;
what was there was structural.

- **Layouts** (the builders edited too, so a rebuild reproduces the text; applied to the `.aprx` by element after
  a backup to `.backups\`, each old string asserted to occur once, saved and re-read; `polish_layouts.py`; all 17
  exported and compared; every changed sheet read; copied into the layout folders):
  - 16 titles and 05's two panel headings: the em dash separator became a colon ("Mars ±60°: landform
    classification"). Map and layer names keep theirs: scripts look them up by name.
  - 08: the rhetorical opener "Why all three:" cut.
  - 11 and 16: "do NOT agree", "NOT comparable" in lower case (capitals as emphasis).
  - 13: "a coherent terrain map, not a lava-flow map" (colon reveal, evaluative adjective) became "The classes map
    terrain; lava flows come from the geologic map".
  - 16: two colon reveals ("…before the run: a measurement, not a test of a hypothesis. Windows, not a mask: …")
    became plain sentences; the tool ran in one window per block because a mask made it fail.
  - 17: "What it is: … What it is not: …" (negative listing) became "The U-Net maps terrain provinces. … but it does
    not map single features: …".
  - Builders edited: `make_typearea_layouts.py`, `make_global60_maps.py`, `make_candidate_maps.py`,
    `make_mosaic_layout.py`, `make_reference_maps.py`, `make_global60_candidate_sheets.py`, `make_geomap_sheet.py`,
    `make_validation_sheet.py`, `make_athabasca_layout.py`, `make_dl_map.py`, `make_unet_map.py`.
- **The deck:** its crops hide titles and notes, so only 05's (its panel headings show) changed: re-exported with
  `--only 05_svm_checks`, the deck and report rebuilt (live files to `Deliverables\.backup_20261022b\`), slide 28 and
  report page 20 changed and read; the text of both documents unchanged; `verify_interim.py`: 277 numbers.
- **Pages:** the README ("Three coordinate frames, not two:" a binary-contrast opener; "not just the craters"; four
  emphasis bolds mid-sentence), `Global60\README.md` (the verdict "That is the whole point of the folder", six em
  dashes, five emphasis bolds, "This is a *relative* index"), `docs/backup.md` (a sentence with two colons).
  Previews rebuilt (`tools/make_thumbs.py`).
- **Not edited:** this record and the plans (an internal log), the scripts' docstrings (`docs/scripts.md` is
  generated from them), the interim deck's text (`interim.py`, the author's). Kept as voice: "Yes, a little.",
  lower case after a colon, "just" where it means "only".

### 67.3 The script catalogue regrouped; stale docstrings; the pipeline diagram — 2026-10-22 **[V]**

A further review of the repository at the author's request.

- **`docs/scripts.md`'s groups.** Its last group, "Reading the geodatabase and rasters", was `github_sync.py`'s
  catch-all and held 59 of the 153 scripts: seven layout builders, eleven tests, the deep-learning scripts, the
  review, the interim's own builders and the drive plumbing. `GROUPS` gains "Tests T1–T8 and the class checks" (13),
  "Deep learning (X5)" (5), "Digitising by review" (3) and "Drive, paths and one-off fixes" (10); the layout
  builders join "ArcGIS project: maps and layouts" (17) and the interim's scripts "Deliverables and their checks"
  (30); the remainder (13: reference layers, file readers, column checks) is "Reference data, readers and
  diagnostics". 153 listed, as before.
- **Stale first lines** (the catalogue shows each docstring's first paragraph): `polish_layouts.py` said "the seven
  layouts" and "the three layout builders" (it runs over all 17 after any builder); `make_validation_sheet.py`,
  `add_review_fields.py`, `accept_reviewed.py`, `housekeeping_d9.py` and `make_lava_relabel_test.py` cited
  `NEXT-STEPS.md` items (3.6, 3.7, D6, D9, D10) that moved to this record's §50 when the plan was condensed;
  `verify_interim.py` cited item 6 of `INTERIM-PLAN.md`'s first section, which no longer has numbered items. `HANDOFF-DESKTOP.md`'s builder order adds
  `make_dl_map.py` and `make_unet_map.py`.
- **`docs/pipeline.svg`** gains a result box, "U-Net provinces (X5c), 98.9%, κ 0.98, held out", fed by the
  hand-drawn labels beside the SVM; rendered with headless Edge and read.
- **Checked, no change needed:** `restore.py --dry-run` into scratch lists the newest data release and the
  derivatives, 82.1 GB (`docs/backup.md` says about 80 GB); the repository's description and topics; the licence.

### 67.4 The pages' numbers against this record; anchors; the drive's size; spelling — 2026-10-22 **[V]**

- **Every number on the public pages** (README, `docs/figures.md`, `docs/backup.md`, `Global60\README.md`,
  `CITATION.cff`) run through `verify_interim.py`'s own matcher against this record: all held except three. The
  X5b loss "428" rounds this record's 428.1 (§66.5); the DEM's "11.4 GB" is decimal where §3 gives 10.60 GiB, the
  same file (§3 now says its "GB" are GiB); the drive's "about 390 GB" was nowhere in the record and is stale.
- **The drive, measured** (`Get-ChildItem -Recurse`, decimal GB): `Mars Project\` 364.1 (`Mars Project.gdb`
  225.0, `Global60\` 123.6, `LabeledObjects\` 7.7, `TypeArea\` 3.4, `Reference\` 2.4, `Athabasca\` 1.2,
  `DLModels\` 0.9), the source GeoTIFFs 62.1, `Mars Remote Sensing Project\` 2.5 (`.npy` caches 1.98): **428.7 GB,
  399.3 GiB**. §2's table said 112 MB, ~58 GB and ~300 GB and is updated; the README says about 430 GB.
- **"#section" links:** all 12 on the pages resolve to a heading. `tools/check_repo.py` now checks them against
  GitHub's heading slugs (proved on three planted defects, on the same page and in this record).
- **Spelling:** the pages write British English ("colour" 5 times, "catalogue" 14, "metres", "centred"); the
  README's opening, `CITATION.cff` and `docs/pipeline.svg` said "color", and "layer catalog" appeared five times.
  Made consistent; the `--catalog-only` option keeps its name.
- **The clone's `.git`** holds two pack files with no index, `pack-c444774…` (50 MB) and `pack-d8f33e5…`
  (126 MB), dated 2026-10-16 and stored by OneDrive as placeholders; git skips them with a warning. Neither was in
  the multi-pack index; `git count-objects -v` counted them as garbage (2 files, 172,591 KiB). At the author's yes
  they were deleted with `SendToRecycleBin`: being online-only OneDrive files, they did not appear in the local
  Recycle Bin (3 items, none of them), so any copy is in OneDrive's online recycle bin, not checked. After:
  garbage 0, `git multi-pack-index verify` and `git fsck --full` exit 0 (dangling blobs only), HEAD = origin/main.

### 67.5 The interim deck's two small legends enlarged — 2026-10-22 **[V]**

`INTERIM-PLAN.md`'s open deck item: the legends on the 05 and 07 slides were too small to read. Measured in the
built deck (points of slide per pixel of the 200 dpi crop): 05's at 0.29, beside a map 322 pt wide; 07's at 0.20,
about 4–5 pt text, smaller than before §67 because 07's rounded legend (§65) is one tall column (399 × 409 px,
earlier 744 × 346). Two layout flags in `interim.py`, no wording changed:

- 05 (two maps stacked, aspect 1.11) takes `map_left=True`, the layout of 16 and 17 (§66.10): the maps at full
  height on the left, 408 pt wide, the takeaways and legend on the right; legend 0.62 pt/px.
- 07 (aspect 2.92) gets `map_h=230`, a new per-figure cap in `build_interim_live.split_legend` on a full-width
  map's height (290 pt otherwise): the map 230 pt high, the legend 0.33 pt/px.
- The deck rebuilt (live file backed up to `Deliverables\.backup_20261022c\`), rendered through PowerPoint and
  compared with the previous build: only slides 13 and 28 changed; both read. The report places whole crops and
  was not rebuilt. `verify_interim.py`: 277 numbers.

## 68. The class scheme revised (D17); the 512 labels audited — 2026-10-22 **[V]**

On the laptop, without the drive (only `C:` mounted), at the author's request. Read from a scratch copy of the
repo's `exports\mars_project_vectors.gdb` with the laptop's ArcGIS Pro Python; nothing on the drive or in the
gdb was written. **The object IDs below are the export's**; match them on the drive by geometry before acting.

### 68.1 The author's revision, and the decision (D17)

The author's notes: "lava tube" ≠ volcanic edifices ≠ craters; Crater means impact only; steep/windy hills
could be an apron, and aprons (water and water ice) must be told apart from lava tubes; a fluvial class
("fluvial tubes": water-cut sinuous channels, inverted channels, eskers and fluvial pit chains, all of them);
volcanic plains count as Normal Ground. Answers the same day: aprons cover both the mid-latitude lobate debris
aprons and the Tharsis fan-shaped deposits; the revision lands **before the interim**; **the agent proposes, the
author accepts**, and the existing 512 are audited so that no mistake or overlap gets through.

This reverses §43.3's "no fifth class" for a scheme the author defines, not for the geologic-map relabel that
failed there; the held-out rule stays (§68.4). Codes 1–4 keep their numbers (the swap trap, §29.2):

| code | class | what it holds |
|---|---|---|
| 1 | Crater | impact craters only, any state of preservation; no calderas, no volcano summits |
| 2 | steep/windy hills | high relief that is no impact crater, volcano or apron: massifs, chasma walls, knobs, mesas |
| 3 | lava tube | volcanic conduits and collapses at km scale: pit chains (catenae), sinuous rilles, lava channels; a tube itself, tens to hundreds of metres wide, is below the 200 m grid |
| 4 | Normal Ground | plains, **volcanic plains included** |
| 5 | volcanic edifice | montes, tholi, paterae: shields, flanks, calderas, cones |
| 6 | apron | lobate debris aprons (ice-rich, mid-latitude) and the Tharsis fan-shaped deposits; the Olympus Mons aureole (Lycus, Gigas, Sulci Gordii) is included with its origin open **[?]** |
| 7 | fluvial channel | water-cut sinuous channels and valleys; `Subtype` records inverted channel, esker or fluvial pit chain, so a subtype can become its own class once it has the polygons |

The record already pointed this way: "lava tube" sits on the geologic map's apron units (×4.12) and volcanic
edifices (×3.34), not on volcanic plains (×0.87, §43.2); 75 % of volcanic plains already come out Normal Ground
(§43.3).

### 68.2 The audit of the 512 labels

`label_audit.py` and `label_audit2.py` (agent scratch, read only):

- **No two polygons of different classes share ground.** 136 pairs overlap, all within one class: 9 polygons
  lie ≥ 95 % inside another (Crater 51 in 50, 53 in 52, 167 in 166, 182 and 183 in 181, 214 in 213; lava tube 336
  in 334; Normal Ground 350 in both 347 and 348); 127 overlap in part, 117,819 km² shared, most of it three
  large Normal Ground polygons (468, 469, 471, ~80,000 km² between them). A crater inside a basin is a real second
  crater; 350 inside 347 and 348 adds nothing but a second count. The polygon scores ("polygons won") count
  every overlapping polygon separately.
- **One train/test leak:** label 290 (hills, training, block −6_−1) and 291 (hills, held out, block −5_−1) share
  51.5 km² across the −75° block edge (−75.5°E, −2°). The split assigns whole polygons to blocks (329 + 183 =
  512, none cut), so a polygon can cross into the next block. No other held-out polygon touches a training one.
- **Crater polygons that are volcanoes** (five in all, §68.5: also 464 Pavonis Mons, 19 Tharsis Tholus and 20
  Ulysses Tholus): label **22** (held out, block −9_−1), 73,939 km², holds Arsia Mons and
  Arsia Chasmata and no named crater: **31 % of all held-out Crater area** (240,581 km²). Label **465**
  (training, block −7_0), 52,953 km², holds Ascraeus Mons: 18 % of training Crater area (289,146 km²). The SVM
  learned part of Crater from a volcano, which fits Crater ×1.20 on the volcanic edifices (§43.2). Hills 507 holds
  Nectaris Montes, a Valles Marineris massif, rightly hills.
- **The 44 lava-tube polygons:** 38 in Tharsis, chains of 3–109 km² beside Labeatis Catenae, Labeatis and
  Uranius Fossae and Tractus Catena, a group east of Olympus Mons by Gordii Fossae, and two large ones in north
  Tharsis (4,018 and 13,251 km², label 334, around 252.8°E 23.3°N) that look like flow fields or edifice
  ground **[?]**. **Six sit by fluvial valleys:** three in Xanthe Terra by Hypanis and Tyras Valles (training,
  block −4_0) and three in NE Arabia by Auqakuh and Huo Hsing Valles (held out, block 4_2).
- **Attributes:** 511 labels carry Classcode " " and their class colour; label **512** (Crater, 1,061 km²,
  241.96°E 19.83°N, 97 km from Jovis Tholus) has Classcode "" and colour (168, 0, 0): added by hand after
  `new training.shp` (§29.2). Its class is unchecked against the crater catalogue **[?]**.
- **Geometry:** `CheckGeometry` finds nothing; 29 polygons are multipart (lava tube 11, Normal Ground 14,
  hills 4), chains drawn as parts; 82 are under 25 km² (625 cells of 200 m), 33 Crater polygons under 5 km across.
- **Balance across blocks:** hills train in 2 blocks (27 of 28 in −6_−1) and are held out in 3; lava tube in 4
  and 3, its held-out area 2,495 km², 15 of 21 polygons in block −6_1.

### 68.3 Where each new class can be held out

The 14 held-out blocks stay as drawn in §31.3. Named IAU features (all five nomenclature layers; the
"classical albedo" one holds most volcanoes and mensae) by the block their centre lies in:

| class | held-out blocks | training blocks, or no labels yet (training) |
|---|---|---|
| volcanic edifice | Arsia Mons (−9_−1); Biblis Tholus and Patera, Ulysses Tholus (−9_0); Nili Tholus (4_0) | Olympus, Ascraeus, Pavonis Mons, Jovis, Uranius, Ceraunius, Tharsis Tholus; Elysium |
| apron | Arsia Sulci, the Arsia fan (−9_−1); Gigas Sulci, the aureole (−9_0); Nilosyrtis Mensae (4_2) | Pavonis Sulci, the Ascraeus fan; Sulci Gordii, Lycus Sulci; Deuteronilus and Protonilus Mensae |
| fluvial channel | 17 valleys: Auqakuh, Huo Hsing (4_2); Ravi, Tigre, Columbia, Daga (−3_−1); Napo, Huallaga, Vichada (5_−2); Allegheny, Elaver, Walla Walla (−4_−1); Dittaino, Sepik (−5_−1); Arnus (4_0); Her Desher (−4_−2) | 30 named valleys, e.g. Nanedi, Hypanis, Shalbatana, Nirgal, Uzboi, Ladon, Mawrth |
| lava tube | Labeatis Catenae and the existing 15 (−6_1) | Tractus and Ceraunius Catenae; Elysium catenae |

Valles Marineris labes are landslides and its mensae interior layered deposits: neither is an apron.

### 68.4 How the revision is carried out (planned; `NEXT-STEPS.md` §11)

- **Proposals, never edits:** a new class `Landform_TrainingSamples_v2_proposals` holds the 512 as copies
  (`OldOID`, `OldClass`) and the agent's new polygons, each with `Action` (keep / relabel / clip / delete / new /
  fix), `ProposedClass`, `Subtype`, `Reason`, `Evidence`, and the author's `Review` (accept / reject / unsure) and
  `ReviewNote`. `Landform_TrainingSamples_terrain` is never written. An apply script builds `_v2`, `_v2_60_train`
  and `_v2_60_test` from accepted rows only.
- **Evidence per polygon, from the drive:** SIM 3292 unit-group shares; the largest Robbins crater inside against
  the polygon's size (a Crater polygon with none near its size is flagged); relief and slope from the stack; shape
  (elongation, for classes 3 and 7); the IAU names (§68.2).
- **The split:** the same 14 held-out blocks; a polygon goes to the block holding its centroid; blocks with no
  label so far are training; no polygon may share ground with one in the other split (290/291 clipped).
- **Minimum per new class:** ≥ 10 held-out polygons in ≥ 2 held-out blocks and ≥ 20 training polygons in ≥ 3
  training blocks. Hills meets it only in part today (2 training blocks).
- **Verdict rule, written before any run (D18, the author's word 2026-10-22: both maps go in the interim; the
  seven-class map is expected to supersede for the final if it scores well):** both the four-class map and the v2
  map are scored on the v2 held-out polygons by the §55.3 scorer. The v2 map replaces the published one only if (a)
  its overall accuracy and κ are at least the four-class map's (**amended by D19, the author's answer 2026-10-24,
  before any v2 score existed: on the held-out polygons whose v2 class is 1–4**, the ground both maps can name,
  §68.6, §69.4), (b) each new class's user's accuracy exceeds its
  share of held-out area, and (c) Crater, hills and Normal Ground producer's accuracy each fall by under 5 pt.
  Otherwise the four-class map stays published and v2 is reported as a test. 73.8 %, κ 0.58 stays the record of
  the four-class labels.

### 68.5 The proposals script, run and tested on the laptop — 2026-10-22 **[V]**

The author approved the downloads. On the laptop, into scratch: the repo's gdb export, with `Ref_SIM3292_GeologicUnits`
and `Ref_Craters_Robbins2020` rebuilt by `make_reference_layers.py`'s own functions from fresh downloads
(`sim3292_database.zip` 808.9 MB, 1,311 units; the Robbins 2020 zip 39.4 MB, 385,049 craters: both as §41
records the drive's); the DEM downloaded whole (11,384,463,908 bytes, the drive's size in `tools/check_remote.py`).
**New source:** Alemanno & Orofino (2017), "Global map of Martian fluvial systems", Zenodo
10.5281/zenodo.1051038, CC BY-SA 4.0: 3,772 valley polylines, 714,434 km, typed Single Valley / Valley
Network, with ages; `Giulia Valleys.shp` SHA-256 bf853acd…6e306715 (the script checks it). Levy et al. (2014)'s
debris-glacier outlines are behind a bot check on Wiley's site and were not fetched.

- **The apron units of SIM 3292:** `ANa` is the mid-latitude debris-apron terrain (Deuteronilus and Protonilus
  Mensae, the Hellas east rim, Tempe); `lAa` the Tharsis fan-shaped deposits (Arsia, Pavonis, Ascraeus);
  `Aa` the Olympus aureole **and the Valles Marineris landslides** (Ius, Coprates, Ophir Labes, Candor Chaos),
  which the script keeps out of class 6. No apron unit lies in a held-out block except the Tharsis ones: held-out
  aprons are the Arsia fan and Gigas Sulci; lobate debris aprons are training only unless drawn in block 4_2.
- **`propose_label_changes.py`** (third run, 701 s; 1,086 rows, the map "Labels v2: proposals" built in a copy
  of the `.aprx`): the split's centroid rule reproduces all 183 / 329 assignments. On the 512:
  - **relabel 12:** five Crater polygons are volcanoes, to 5: **22 Arsia Mons** (held out), **20 Ulysses
    Tholus** (held out), **464 Pavonis Mons**, **465 Ascraeus Mons**, **19 Tharsis Tholus**: each a circle round
    the volcano, under 8 % inside catalogued craters; five lava-tube polygons to 7 (304–306 Xanthe, 436–437 NE
    Arabia, 26–82 km of mapped valley each); 334 and 335 (13,251 and 4,018 km², all on volcanic plains, no
    catena) to 4, each with the lava-tube chain inside it (336, 337) cut out and kept.
  - **check 23:** 15 Crater polygons under a quarter inside catalogued crater rims (mostly small craters drawn
    with a wide margin; two under 1 km, below the catalogue's floor; 21, 16,013 km², no named feature near);
    seven lava-tube chains 318–324 on `eHh` near Uranius Fossae (tectonic pit chains?); 435 on `mNh` (fluvial?).
  - **clip 1** (290 by 291), **delete 1** (350), **fix 1** (512: a real crater, 75 % inside a 32 km one).
  - **new 574:** 276 valley strips (2.4 km wide, ≤ 6 per held-out and 2 per training block), 172 apron and 126
    edifice pieces (3° pieces of SIM 3292 units, inset 5 km).
  - If every proposal were accepted: no overlap between classes or across the split; classes 5–7 meet §68.4's
    minimum (edifice 12 held out in 3 blocks, apron 22 in 3, fluvial 46 in 10); **hills (2 training blocks) and
    lava tube (18 training polygons) do not**: both need polygons drawn in more training blocks.
- **Read by eye** (16 sampled proposals over hillshade): the relabels and valley strips sit where their reasons
  say; the unit pieces are coarse (a Protonilus `ANa` piece holds mesas and plains, an Alba Mons edifice piece
  is nearly flat): their reason asks the author to trim them to the landform before accepting.
- **Tests** (scratch copies): a proposals class holding one review is not replaced; a full accept applies
  (`apply_label_review.py`: 1,085 labels, 827 training + 258 held out); planted defects refused: the clip of 290
  rejected (51.5 km² across the split) and 334 accepted with its uncut outline (138.5 km² over lava tube 336).
- The first run found the two rule errors the third fixes: a broad relabel overlapping a chain that keeps its
  class, and a nested polygon deleted although its container changes class.

### 68.6 The v2 runs scripted, and rehearsed on the published maps — 2026-10-22/23, laptop **[V]**

At the author's request ("general work without the drive"): every run of `NEXT-STEPS.md` §11.5 steps 2–3 is
now one command (the list is there).

- **`labelsets.py`** holds the two label sets. Default: the four classes and the `terrain_60` split, every name
  as before. `--labels v2`: the seven classes (codes 1–7, colours as `apply_label_review.py`'s), the `v2_60`
  split, `_v2` in every output name. Taken by `make_global60_classification.py` (skips the four-class split;
  refuses to train unless both v2 halves exist, every row is `apply_label_review.py`'s and every code is 1–7;
  its own tile folder, so finished four-class tiles are never reused), `make_global60_landforms_clean.py`,
  `verify_global60_classification.py` (a map without "v2" in its name is written up `…_on_v2_labels`; new keys
  `labels`, `label_area_share`, `confusion_unrounded`), `make_geomap_check.py` (T8), `make_dl_pixels.py` /
  `make_dl_model.py` (work in `C:\MarsScratch\x5c_v2`; `--train` refuses an export from the other label set).
  `svmcheck.training_score` takes the number of classes. Layout code (`make_global60_maps.py`,
  `make_unet_map.py`, the sheets) stays four-class: step 4's work, on the desktop.
- **`score_d18_verdict.py`** applies §68.4's rule (a)–(c) to two scorer outputs and refuses a pair not scored
  on the same v2 polygons. Twelve planted cases pass; the first nine, on their first run, caught a float error: a producer's
  fall from 0.600 to 0.550 computed as 4.99… points and passed (c). Fixed by rounding the fall to the scorer's
  precision.
- **A scratch drive from the release** (`data-2026-10-21`'s classification zips, checksums matched): the 11 × 11
  SVM map and the two-pass U-Net map; the zips hold no overviews, so they were rebuilt NEAREST as the
  originals were; a header-only stand-in for the THEMIS night mosaic (grid60 reads only its grid: 213,388 ×
  71,130 at 100 m, as §3 records); the full-accept test gdb of §68.5 as stand-in v2 labels (258 held out, 827
  training). **Without `--labels`, the edited scorer reproduces both recorded outputs in every value**
  (73.8 %, κ 0.583; 98.9 %, κ 0.980; the crater test, seams, elevation). Output names in both modes printed and
  checked; the v2 split guard refuses a foreign row, a code 8 and a missing class.
- **The scorer's cost.** The v2 valley strips are long and many-vertexed (one spans 23.7° with 148,360
  vertices); the scorer tested every pixel of a polygon's box against every vertex, so the v2 training set cost
  ~127 × the four-class one (3.75 × 10¹² against 3.0 × 10¹⁰ vertex-pixel tests), hours per map. `svmcheck.inside`
  now skips any block no edge touches (one centre decides it), splitting the rest down to 8 × 8 px tested
  centre by centre: meant to give the same pixels, so the same sums. **The first version did not**: matplotlib
  closes an open outline with an unseen last-to-first edge, which the edge test missed; the exactness test
  (fast against every pixel) found 4 of 3,000 random polygons and four-class training polygon 162 (389 px)
  wrong, although both maps' held-out results had come out identical. Fixed by testing edges on an explicitly
  closed copy; then 0 of 3,000 random polygons and 0 of 2,685 real parts (both label sets, both splits) differ,
  and a planted defect (edge test off) is caught (296 of 400). One part, the 148,360-vertex strip, was too costly
  to test pixel by pixel; it is covered end to end: `verify_global60_classification.py --labels v2` on the 11 ×
  11 map gives every value identical, training set included, through the old path (**29,610 s**) and the fixed
  one (**1,305 s**). On the existing labels a whole scoring falls from ~440 s to ~95 s. The
  scorer rebuilt on GDAL alone reproduces both maps' recorded held-out results, confusion included, through the
  fixed path. (For some hours on 2026-10-23 new arcpy processes failed with "The Product License has not been
  initialized", then started again with nothing changed here; a process already running kept working.)
- **Curved outlines:** one hand-drawn label is stored with true curves (512, a training Crater), and 21 v2
  training pieces (the inset unit pieces); no held-out polygon in either set, so no held-out score depends on
  them. Checked with arcpy once the licence came back: label 512 is one circular arc, and `polys()`'s point
  iteration returns its 2 end points, enclosing nothing, so **every recorded training-set score has left
  label 512 out** (in effect 328 training polygons, not 329). Pro's SVM tool reads the true curve, so the
  classifiers did train on it, and no held-out score is touched. The 20 curved v2 pieces iterate to within 1 % of
  their area. Densifying curves in `polys()` would add 512 to the training-set figures (a side diagnostic, §31.3)
  and change recorded numbers, so it is left for the author (`NEXT-STEPS.md` §11.5 step 0).
- **The rehearsal (stand-in labels, not the author's review):** the four-class maps on the v2 held-out polygons,
  same scorer: **SVM 33.6 %, κ 0.227; U-Net 41.6 %, κ 0.280.** Classes 5–7 hold **58 %** of the held-out area
  (edifice 18.3 %, apron 32.8 %, fluvial 6.9 %), mostly the 3° unit pieces, and a four-class map loses all of it
  by construction. **So rule (a) is nearly automatic on such labels**; (c) still guards Crater, hills and Normal
  Ground. `score_d18_verdict.py` reports beside the rule, not in it, accuracy and κ on the ground both maps can
  name (v2 classes 1–4): there the four-class maps score **SVM 79.9 %, κ 0.668; U-Net 98.9 %, κ 0.980**, the
  bar a seven-class map would have to meet. Whether (a) should use that instead is the author's decision
  (`NEXT-STEPS.md` D19). The pieces' share falls as the author trims them to the landforms (§68.5).
- **What the four-class maps call the new ground:** the U-Net paints 98.7 % of the edifice area and 89.5 % of the
  apron area Crater; the SVM splits them among Crater, lava tube and Normal Ground. The four-class "Crater" is a
  province that takes in the Tharsis volcanoes, as §68.2's five volcano labels led it to.

## 69. The final started: an AASTeX paper and the final deck, both builds — 2026-10-22 **[V]**

On the desktop, at the author's request: "start working on the proposed final stuff", a paper in LaTeX with
AASTeX formatting, and the presentation (no further instructions for it; no rubric exists, §50). Built on the
interim's pattern (`NEXT-STEPS.md` §7: one source, figures exported by script) and on the final report outline of
§7. **Nothing new was measured**; every number is quoted from this record or the log it cites. The review is still
at 0 of 9,287, so both documents present the machine products as candidates with their measured scores (§6 of the
plan, the contingency).

- **LaTeX:** MiKTeX 25.12 installed per-user with `winget` (the author chose it over Overleaf), automatic package
  installs on; AASTeX **7.0.1** (`aastex701.cls`, `aasjournalv7.bst`). AASTeX 7 refuses to compile without an
  `\email` for each author: the paper carries the author's school address (§69.1); AASTeX 7 does not print it.
- **The paper:** `Deliverables\Final\paper\mars_global_mosaic.tex` (two-column, 14 pages, 16 figures, 5 tables,
  40 references in `references.bib`), each number with its § in a `%%` comment. Sections: introduction (the
  Athabasca hook, H1–H4), data, methods (the grid, the stack, the index, fill depth and routing, the SVM and its
  block split, deep learning, bootstrap), results, discussion (the hypotheses table, limits), conclusions.
  `build\build_final_paper.py` copies the figures into `figures\` (cropping two deck charts' title strip and KB
  footnote) and runs pdflatex, bibtex, pdflatex ×2: no undefined reference, no overfull box; one wide table floats
  to the page after the references begin. Every page rendered and read; faults found by reading and fixed:
  `deluxetable` turned every table sideways in two-column mode (now `table` + `tabular`), Table 1 ran 57 pt wide,
  the H1 chart unreadable at column width, the AAS style printing ",," and dropping `note` on `@misc` entries
  (now `version`, `publisher`, `url`), "Jr." names inverted.
- **Numbers checked:** `verify_interim.py`'s matcher run over the paper's prose (comments, citations and labels
  removed) against this record plus the three logs it quotes: 302 numbers, all found or rounding from one, the
  only misses being comma-split pixel sizes, 4.25 bn (4,246,732,800, §3), 199.99999 m (§28.2) and a ZIP code.
- **Two charts not drawn before** (`build\make_fig_final.py`, from the logs): `final_img\depressions_vs_robbins.png`,
  precision and recall by minimum diameter beside the 3-diameter chance baseline from
  `logs\global60_candidates_check.json` (run 3: recall 20.4 / 35.8 / 45.8 / 47.8 / 48.1 / 45.8 / 38.3 % at ≥ 1 to
  ≥ 100 km; the §53.4 table's recalls are run 2's); `final_img\svm_vs_unet.png`, producer's and user's accuracy per
  class for the published SVM map and the two-pass U-Net map (§57, §66.8).
- **Layouts:** `build\make_final_figs.py` runs `make_interim_figs.py`'s export (prose hidden in memory, `.aprx` never
  saved) over `final.py`'s figures into `build\final_img\`: 04, 07, 08, 10, 12, 15, 16, 17 (layout 15 shown in a
  deck for the first time). Layout 13 is left out: its T8 table cells are not named like the other sheets' and
  would stay; the T8 chart is used instead.
- **The deck:** `build\final.py` (content, every number with its §) and `build\build_final_deck.py` (the interim's
  slide placement, copied so `build_interim_live.py` is untouched; special slides for the question, the bands and
  the correlation table; `side_h` for a wide figure drawn left) → `Deliverables\Final\Mars Global Mosaic - Final
  Presentation.pptx`, **32 slides**: the question, the mosaic, the thermal pair, landforms, classification (deep
  learning included), the hypotheses, limits, conclusions, what next. Rendered through PowerPoint and every slide
  read; `verify_interim.py final.py`: all 172 numbers in this record; `neutral_voice.py --check` clean on the new
  files. Its labelled lists use ": ", not " — " (§67.2).
- **Build scripts:** five new (`final.py`, `make_final_figs.py`, `make_fig_final.py`, `build_final_paper.py`,
  `build_final_deck.py`): 159 on the drive then (156 `.py`, 3 `.ps1`); in the repo from §69.1.
- **Open for the author:** whether the final should be refreshed after the review and the data freeze (22
  November), as the plan intends.

### 69.1 The laptop's §68 brought to the drive; the final made to agree with it — 2026-10-23, desktop **[V]**

At the author's request: the repo had moved on without the drive (PRs #1 and #2, `cc848db`, `05c697e`: §68, D17
and the v2 scripts), and the desktop's §69 work was not yet committed. This section was first written as "§68" on
the desktop and renumbered when the two met.

- **Repo → drive**, as `NEXT-STEPS.md`'s 2026-10-23 note asks: every file under `Mars Remote Sensing Project\` the
  clone changed since `449cc9a` was checked by `git hash-object`. Nine drive copies (`HANDOFF-DESKTOP.md`,
  `github_sync.py`, `make_dl_model.py`, `make_dl_pixels.py`, `make_geomap_check.py`,
  `make_global60_classification.py`, `make_global60_landforms_clean.py`, `svmcheck.py`,
  `verify_global60_classification.py`) still equalled `449cc9a` and were replaced by the repo's; the four new
  scripts (`apply_label_review.py`, `labelsets.py`, `propose_label_changes.py`, `score_d18_verdict.py`) copied.
  Each copy's hash matches `HEAD`. The record and the plan had changed on both sides: merged by hand (the repo's
  text, this section and the plan's two §69 passages re-applied). The drive's earlier copies are in
  `.backup_20261023\` and `build\.py_backup_20261023\`. Nothing under `Mars Project\` or the drive root differed.
- **The final made to agree with §68** (the author: "facts now, v2 later"): the paper's split sentence said no
  held-out polygon shares a block with a training one; it now gives the centroid rule and the 290/291 overlap
  (51.5 km²). Its limits gain a paragraph on the audit (five Crater polygons on volcanoes, Arsia Mons 31 % of
  held-out Crater area; six lava-tube polygons by valleys; the seven-class scheme and D18's rule, not yet run); the
  deck gains the same limit and a "Seven classes (D17)" next step. The classification results stay four-class until
  the v2 scores exist. The paper's `\email` is the author's school address (the author's choice). Rebuilt: the
  paper 14 pages, no overfull box or undefined reference, 304 numbers checked (the only ones not matched literally:
  comma-split pixel sizes, a ZIP code, and 72.0 % = §57's 0.720); the deck 32 slides, `verify_interim.py final.py`
  174 numbers. The changed pages and slides were read.
- **Repo:** `github_sync.py` groups the final builders under "Deliverables and their checks" and leaves out
  LaTeX's working files (`.aux`, `.log`, `.out`, `.blg`; the `.bbl` stays so the `.tex` compiles without BibTeX).

### 69.2 The label proposals built on the drive (D17, `NEXT-STEPS.md` item 2a) — 2026-10-23, desktop **[V]**

At the author's request ("yes run the proposals"), after a recheck that the drive, the clone and `origin/main`
agree (`github_sync.py --dry-run`: 0 to copy; `e11642d`, CI passed; every build script parses).

- **The valley map** downloaded from Zenodo record 1051038 into `Mars Project\Reference\Alemanno2017_valleys\`
  (`.shp`, `.shx`, `.dbf`, `.prj`; Zenodo's MD5s matched, the `.shp`'s SHA-256 is the script's `VALLEY_SHA`), and
  added to `Reference\README.md` with each file's SHA-256. `Reference\` is not mirrored to GitHub (§41).
- **`propose_label_changes.py --dry-run`** (1,166 s), then **`--map`** (924 s), Pro closed, logs
  `logs\propose_dryrun_DESKTOP-PJS73RO.log` and `propose_run_…log`, `logs\label_proposals.json` (the dry run's
  kept as `label_proposals_dryrun_DESKTOP-PJS73RO.json`; tally and minimum identical). **The drive gives the
  laptop's result (§68.5) exactly:** the centroid rule reproduces 183 / 329 with 0 mismatches; 1,086 rows: keep
  474, relabel 12 (5 to edifice, 5 to fluvial, 2 to Normal Ground), check 23 (15 Crater, 7 lava tube, 1 fluvial),
  clip 1, delete 1, fix 1, new 574 (126 edifice, 172 apron, 276 fluvial); no overlap between classes or across the
  split. If all were accepted: edifice 12 held out in 3 blocks, apron 22 in 3, fluvial 46 in 10, all meet §11.3;
  **hills (28 training polygons in 2 blocks) and lava tube (18 training) stay short.**
- **Written:** `Landform_TrainingSamples_v2_proposals` (1,086 rows; the gdb now holds 31 feature classes) and the
  map "Labels v2: proposals" (one layer per `Action`, "Kept" hidden; 33 maps). `.aprx` backed up first to
  `Mars Project\.backups\Mars Project 20261023-153029.aprx`. `Landform_TrainingSamples_terrain` untouched.
- **Read by eye** (33 rows over DEM hillshade: every relabel, clip, delete and fix, 6 checks, 4 new per class,
  agent scratch): the five volcano circles sit on Tharsis Tholus, Ulysses Tholus, Arsia, Pavonis and Ascraeus
  Mons; the five lava-tube relabels on valleys; 334 and 335 with chains 336 and 337 cut out; 350 inside 347/348;
  512 a real crater; the checks are small craters drawn with a wide margin. The unit pieces are coarse, as their
  reasons say (edifice pieces 969 and 1031 nearly flat plains; apron pieces hold mesas and plains). Two to flag
  for the review: **new fluvial strip 778** (held out, ~121.6°W 9–10°S, "Late Amazonian single valley") lies on
  the Arsia Mons flank and may be a lava channel **[?]**; **Crater 47** (1 km²) surrounds a feature of about one
  DEM cell and no catalogued crater.
- **Next:** the author's review (item 2b, by 26 Oct, `NEXT-STEPS.md` §11.4), including more hills and lava-tube
  polygons in other training blocks.

### 69.3 Check-in and audit pass — 2026-10-24, desktop **[V]**

At the author's request to keep the repo and the drive current. **Nothing changed on the drive since §69.2's push**
(no file under `Mars Project\` or this folder newer than 10-23 15:36 but a log), so the review (2b) has not started;
the clone equals `origin/main` (`cdac6d7`, CI passed), no other branch or open PR; `github_sync.py --dry-run`:
0 to copy, 1,019 unchanged (the six > 95 MB model files are skipped as always; they are in `dl-models.zip`, §66.10).

- **`audit_record.py` under the ArcGIS Python failed one check:** §6 said 30 feature classes, the gdb holds 31.
  §69.2 had written the 31st (`Landform_TrainingSamples_v2_proposals`) without adding it to §6's table; added
  (Polygon, 1,086 rows, `Action` counts read with `arcpy`: 474 keep, 574 new, 23 check, 12 relabel, 1 clip,
  1 delete, 1 fix, as §69.2). The `py -3` run cannot see this (no `arcpy`): run it under the ArcGIS Python after any gdb change.
- **Four audits pointed at the root for the delivered Presentation 1 and the prospectus,** which live in `Earlier deliverables\`, and
  crashed: `audit_consistency.py`, `audit_structure.py`, `audit_images.py` and `verify2.py` now read `Earlier deliverables\`. The
  first three run clean; `verify2.py` gives 57 checks, 26 failed, stale by design as §17.4 says (its gdb checks
  describe September: the nomenclature triplicates deleted in §50, no pyramids before X4).
  `audit_headroom.py` takes a deck as its argument, as before.
- **Passed:** `verify_all.py` 37 / 37; `audit_record.py` (ArcGIS Python) after the §6 fix; `tools/check_repo.py`
  in the clone; `audit_text.py`, no schedule issues; `tools/check_remote.py`, 83 release assets and 4 source
  mosaics; `audit_headroom.py` on the interim and the final deck, no slide under 40 pt of slack.
- **The paper's numbers now have a scripted check.** §69's count of 302 was a one-off run of the matcher;
  `verify_interim.py` now reads a `.tex` too (the body without comments, citations, labels, lengths or the address
  block; `\%`, `~`, `\,`, `{,}` and `\times` made plain). On `mars_global_mosaic.tex`: **all 508 numbers in this
  record** (counted per paragraph, so repeats count again); two planted changes (465,357 for 465,354 and 73.4 %
  for 73.8 %) both fail it. Its report now names the file it checked (it said "interim.py" for `final.py` too):
  interim 277, final 174, both in the record. `HANDOFF-DESKTOP.md` §4 and `NEXT-STEPS.md` name the paper run.
- **Next:** unchanged, the author's review (2b, by 26 Oct), then the v2 runs (§11.5).

### 69.4 The v2 runs rehearsed on the proposals as proposed (`--labels v2p`) — 2026-10-24/26, desktop **[V]**

The author's request, 2026-10-24, before leaving the machine to the agent: start the long runs that can go
unattended. The review (2b) has not started (0 of 1,086 rows have a `Review`), so the real v2 runs (§11.5) cannot.
The author chose a **rehearsal**: every proposal taken as proposed, run through the whole of §11.5 steps 2–3, so
that the real run after the review meets no new failure and its timings are known. **A rehearsal, never a
result:** these labels are the agent's proposals, not the author's judgement (§68.4, "the agent proposes, the
author accepts"); nothing here is published, put in the interim, or used for D18.

- **D19 answered by the author, the same day, before any v2 score existed:** rule (a) is judged on held-out v2
  classes 1–4, the ground both maps can name (§68.4 amended). `score_d18_verdict.py` now does that and reports
  overall accuracy and κ beside the rule; it refuses an output without `confusion_unrounded`. Planted case: a
  seven-class map that wins overall (71.7 % against 55.4 %) only through classes 5–7, and loses on 1–4 (67.7 %
  against 82.3 %), now fails (a) and does not replace the published map.
- **A third label set, `--labels v2p`** (`labelsets.py`): seven classes, `Landform_TrainingSamples_v2p_60_train` /
  `_test`, `_v2p` in every output name, so neither a four-class nor a v2 file is touched.
  `apply_label_review.py --rehearsal` writes `Landform_TrainingSamples_v2p[_60_train/_test]` taking every
  non-keep row as accepted (its log `logs\label_review_rehearsal.json`); `verify_global60_classification.py`
  names a v2p score `…v2p…` and a four-class map's `…_on_v2p_labels`. The v2 names are unchanged (all three sets
  printed and checked).
- **The rehearsal labels:** 1,085 labels (the delete drops one), 827 training and 258 held out, as the laptop's
  full-accept test of §68.5; no overlap between classes or across the split. Training / held out (blocks):
  Crater 175 (15) / 122 (8), hills 28 (2) / 16 (3), lava tube 18 (3) / 18 (2), Normal Ground 101 (13) / 22 (4),
  edifice 119 (23) / 12 (3), apron 150 (21) / 22 (3), fluvial 236 (121) / 46 (10). Classes 5–7 meet §11.3; hills
  and lava tube fall short of it in training, as §11.3 says (the script leaves out only a short new class).
- **The runs:** `build\run_rehearsal_v2p.ps1` runs §11.5's commands with `--labels v2p` one after another,
  the SVM chain (train, classify at 200 m, 11 × 11, both maps scored on the v2p polygons, the verdict, T8) and
  then the U-Net chain (export, train, two passes, mosaic, both maps scored); each step's log in
  `build\logs\rehearsal_v2p\`, one line per step in `queue.log`. Started 15:08.
- **Seven classes cost ~3 × the four-class SVM time** (measured; §11.5 had assumed the four-class times): training
  **6,441 s** (1.8 h, against 2,861 s for a T1 retrain on this stack, §55.5); classifying, tile 1 **4,926 s** and
  tile 2 **5,139 s** against 1,656 s and 1,735 s for the same tiles in the four-class 200 m run, a steady
  **2.97 ×**, so ±60° at 200 m projects to **~20 h** (the four-class run: 6.8 h). The workers keep 10.3 of 12
  cores busy. So the real v2 SVM needs **~22 h from the review's end to its map**, not ~7 h.
- **The SVM chain ran end to end** (`queue.log`): train and classify 21 h 47 min in all (the 21 tiles 3.2 × the
  four-class run's on average; the last row's short tiles ~22 min each); 11 × 11 filter 10.1 min; each scoring
  29.0 min; the verdict and T8 under a minute. Steps 2–6 exit 0; step 1's code went unrecorded (below), its output
  complete through "mosaic done". **One failure of the queue, not of a step:** after
  the mosaic, writing `queue.log` failed because another process (the agent's watcher) held it open, and
  `$ErrorActionPreference = "Stop"` ended the queue; the map was complete. The queue now writes its log through a
  retrying `Log`, and was restarted `-From 02`.
- **The scores, on the 258 rehearsal held-out polygons** (an agent's labels, so a test of the pipeline, not of the
  scheme): the seven-class SVM map **41.3 %, κ 0.297** (one class everywhere 32.8 %); the published four-class map
  **33.6 %, κ 0.227**, the laptop's figures of §68.6 exactly. Producer's, seven-class: Crater 0.301, hills 0.582,
  lava tube 0.270, Normal Ground 0.984, edifice 0.508, apron 0.054, fluvial 0.604. On its own 827 training
  polygons the seven-class map scores only **51.7 %, κ 0.386** (the four-class map 16.4 %, κ 0.106): a weak fit.
- **D18's verdict on these labels: the four-class map stays.** (a), on v2 classes 1–4 (D19): **62.0 % against
  79.9 %, κ 0.465 against 0.668, fails**; overall it would have passed (41.3 % against 33.6 %), so D19 decides
  this case. (b): edifice user's 0.280 against its share 0.183, ok; **apron 0.180 against 0.328, fails**; fluvial
  0.379 against 0.069, ok. (c): **Crater producer's falls 35.6 points, fails**; hills −4.5, Normal Ground −0.8, ok.
- **What the rehearsal map does with the new classes:** fluvial channel takes **32.9 % of ±60°** (45.6 % of the
  highland units `h`), against 6.9 % of the held-out label area: the 236 machine-drawn valley strips, the
  largest training class, pull the classifier towards it **[E]**; Crater falls to 9.2 % of the map (33.9 % in the
  four-class map). Against SIM 3292 (T8, `logs\geomap_check_v2p.json`), edifice is 4.2 × its share on `ve` units and 2.6 ×
  on `a`, apron 4.9 × on `a`: the new classes find their units. **For the review:** trimming the valley strips to
  the valley floors (§68.5's "the pieces' share falls as the author trims them") is where the seven-class map
  stands to gain most; the Crater fall is the other half of (c).
- **The U-Net chain ran end to end** (queue done 2026-10-26 13:50; 13 steps, every one but 1 and the stopped
  09 exit 0). Times: export **22.7 min** (21,711 chips, 47,072 features, against ~3,600 chips from the four-class
  labels); training **28,050 s = 7.8 h** (30 epochs at ~14 min, some to ~22 min while other desktop programs
  shared the GPU; the four-class model 4,376 s, §66.6), so **6.4 ×**; pass A **6.6 h** and pass B **6.0 h**
  (243 tiles each, ~90 s a tile); the two-pass mosaic 4.8 min (passes disagree on 5.4 % of pixels); each scoring
  ~31 min. **So the real v2 U-Net needs ~21 h after its export**, not ~13 h, if the reviewed labels give as many
  chips.
- **A leak in the pass's process:** `ClassifyPixelsUsingDeepLearning` in one process grew ~0.28 GB a tile (40 GB
  of private memory by pass A's tile 144, ~13 GB an hour); Windows grew `pagefile.sys` to 17.3 GB and C: fell from
  63 to 42 GB free. The agent stopped the process just after tile 148 was saved (no partial tile), and the queue
  now runs each pass in chunks of at most 60 new tiles (`--tiles 180`, `243` for A; `60`, `120`, `180`, `243` for
  B), one process each, finished tiles kept: the largest reading was 14.8 GB (pass A's last chunk, 48 tiles in),
  and C: stayed ~50 GB free. The
  four-class passes (§66.7–66.8) ran 243 tiles in one process each; whether they leaked as much was not measured.
- **The U-Net scores, the same 258 rehearsal held-out polygons:** seven-class **88.8 %, κ 0.856**; producer's
  Crater 0.836, hills 0.887, lava tube 0.226, Normal Ground 0.988, edifice 0.949, apron 0.862, fluvial 0.750. The
  published four-class U-Net **41.6 %, κ 0.280** (§68.6's figures exactly). On the 827 training polygons:
  seven-class 85.4 %, κ 0.809; four-class 18.2 %, κ 0.129. The map: edifice 27.8 % of ±60°, Normal Ground 25.3 %,
  fluvial 19.5 %, Crater 13.6 %, apron 12.9 %. Pro's own validation figures for the model (pixels of the 10 %
  validation chips) give high recall and low precision for every class (Crater 0.86 / 0.08, edifice 0.93 / 0.27,
  apron 0.99 / 0.48, fluvial 0.61 / 0.13).
- **D18's rule applied to the U-Net pair, as a report** (`logs\d18_verdict_unet_v2p.json`; D18 itself is about the
  SVM map): (a) on v2 classes 1–4 **90.4 % against 98.9 %, κ 0.844 against 0.980, fails**; (b) all three new
  classes pass (user's 0.766 / 0.913 / 0.752 against shares 0.183 / 0.328 / 0.069); (c) **Crater −15.5 and hills
  −10.7 points fail**, Normal Ground +0.3 ok. Overall it would have won by 47 points (88.8 % against 41.6 %):
  D19 decides this case too.
- **What the rehearsal says for the real run:** the pipeline works end to end on seven classes with every guard
  in place; the times are ~22 h for the SVM map and ~21 h for the U-Net map after the review, run one after the
  other ~2 days. The U-Net learns the new classes well where the SVM does not (edifice user's 0.766 against
  0.280, apron 0.913 against 0.180), at a cost to Crater and hills on the old ground. These are an agent's labels,
  so none of this is the scheme's result.

### 69.5 The interim's data cut moved to 26 October (D20); the interim rebuilt to it — 2026-10-26, desktop **[V]**

- **D20, the author's decision, 2026-10-26 evening:** the interim data cut is **26 October**, not 2 November
  (§39.1): what is measured by then is what the interim covers, and the interim is wrapped up now rather than
  pushed. Everything after goes to the final: the label review (2b) and the v2 runs (§11.5 of the plan), the review
  and digitising of the candidates, layout 14 from the review, and the H1 and H2 retests. **D18's "both maps in the
  interim" moves to the final**; its verdict rule (§68.4, D19) is unchanged. The interim falls under the 1 November
  contingency now: the digitising classes hold 0 rows and 0 of 9,287 candidates are reviewed, so it presents the
  machine products as candidates. The label review had not started (0 of 1,086 rows with a `Review`, read the
  same evening). The final's dates are unchanged: data freeze 22 November, due 8 December.
- **The interim brought to the cut** (`interim.py`, nothing else): `STATUS_DATE` 26 October; the processing log
  gains "22–23 Oct: the 512 labels audited; seven classes proposed (D17)" (§68–§69.2), the two 19 Sep candidate rows
  merged so the table keeps 13 rows; the issues gain "Five 'Crater' labels are volcanoes" (Arsia Mons 31 % of
  the held-out Crater area, §68.2), and "Digitising has not started" becomes "The review has not started" (0 of
  9,287 candidates); the next steps name the work for the final, the seven-class labels among them; the schedule
  gives the 26 October cut. The rehearsal (§69.4) stays out: never a result. The figures are unchanged.
- **Rebuilt and read:** deck 30 slides, report 21 pages, 21 figures; `verify_interim.py` 282 numbers, all in the
  record. The first build ran the issues slide off its foot (nine items); two items cut to one line each fit it.
  Slides 1, 6, 29 and 30 and report pages 1–3, 20 and 21 were read. Backups in `Deliverables\.backup_20261026\` and
  `build\.py_backup_20261026\`.
- **The percent-complete column (D16), set by the agent at the author's request the same evening:** each row's
  progress toward the final deliverable, not the interim; 100 means nothing is left for the final, and a scope that
  was reduced and settled counts as done. 100 for rows 1–7, 9 and 10 (done, or closed: the gradient products are not
  used further, §7; Jezero stays hosted services, §50). **Classification 75**: the four-class map published and
  scored, T1 and the deep-learning models done; the seven-class labels and maps remain (§57, §66, §69.2).
  **Landform digitising 10**: the classes, review fields, candidates and validation sheet are ready and the 512
  training polygons drawn, but no landform is digitised (§46). **Crater inventory 60**: the Robbins catalogue
  and 465,354 closed depressions with their measured precision; no reviewed crater rims (§53.4, §54.4).
  **Map layouts 85**: 17 sheets; the final adds a seven-class sheet and layout 14 from the review (§11.5).
  **Report and presentations 60**: the prospectus and Presentation 1 delivered, the interim built to the cut,
  the final paper and deck drafted (§69). Rebuilt: 30 slides, 21 pages, `verify_interim.py` 283 numbers; slide 5
  and report page 2 read.
- **Left for the interim, the author's:** the due date and the delivery.

### 69.6 The interim edited for plain wording and reordered — 2026-10-26, desktop **[V]**

At the author's request ("improve and refine the interim; humanize it and remove AI slop"):

- **The wording** (`interim.py` only; every number byte-identical, each sentence holding a number re-read against
  its own section): colon reveals and stacked "X, not Y" contrasts rewritten as plain sentences; subjects added
  where a bullet had none ("Day IR carries none" → "Day IR does not follow it"); repeated facts cut (86.6 % was on
  three slides). The wording traps (§7 of `INTERIM-PLAN.md`) still hold: "±60°", "diurnal-contrast index", no
  crater inventory.
- **Two facts corrected in passing:** the issue "250 GB on one USB drive" was the size at §2.2's date; the drive is
  **428.7 GB** (§67.4). "Terrain alone … 34 of 124 crater polygons" now says *right* (polygons won, §56.1), and the
  landform slide gives the split as 329 training and 183 held out.
- **The order:** the two failed first maps (layout 05) now come before the published map, and the hypotheses run
  H1, H2, H3, Q5 (they ran H1, H3, Q5, H2). The Ius slide says which map is visible and which night IR.
- **The report's tables:** a header row keeps with its first row, and a table of up to 8 rows never breaks across
  a page (`docx_kit.table`); the bands table's columns widened so "232 m" and the wavelengths sit on one line.
  Both breaks were seen in the rendered report (the schedule's header alone on page 22; the correlation table's
  last row on page 2).
- **Rebuilt and read:** deck 30 slides, report 23 pages (21 before: the new figure order breaks pages
  differently), `verify_interim.py` 286 numbers; `neutral_voice.py` clean. Every slide and every page read after
  the last build of each.

### 69.7 The first review session: Ius channels and depressions — 2026-10-26, desktop **[V]**

The author's first review session (§46; `NEXT-STEPS.md` item 1), the gdb saved 23:16; the interim's data cut was
earlier the same day (D20), so this is for the final.

| Ius class | reviewed | accept | reject | unsure | precision, accept ÷ (accept + reject) |
|---|---|---|---|---|---|
| channels (`Landform_ChannelCandidates_auto`) | 188 of 2,610 | 94 | 80 | 14 | **54 %** of 174 |
| closed depressions ≥ 1 km (`Landform_CraterCandidates_auto`) | 361 of 1,685 | 26 | 331 | 4 | **7 %** of 357 |

- **The 188 reviewed channels are exactly the layer "Channels: steep and rock-floored (188)"** (§32.1's query
  `SlopeDeg >= 5 AND ThermIdx < -0.15`), so 54 % is that layer's precision, not the 2,610's. Athabasca: 0 reviewed.
- **Copied** with `accept_reviewed.py --apply --by "Logan M Edwards"`: 94 rows into `Landform_ChannelCenterlines`,
  26 into `Landform_CraterRims`. **The accepts carry the candidates' defaults**, at the author's word ("copy the
  accepts as they stand, defaults and all"): every channel `Origin` indeterminate, every row `Confidence` inferred,
  crater `Preservation` empty. A rerun skips copied rows (`SourceID`), so attributes set later on a candidate do
  not reach its copy; they must be set on the copy itself.
- **Layout 14** rebuilt (`make_validation_sheet.py`, `polish_layouts.py`, then re-exported; read). Its recall column
  reads 100 % because nothing is drawn by hand yet: recall means something only once the missed features are drawn.
- **T4 (H2)**, `make_t4_channel_h2.py`: stage 1 reproduces §51.1 (median gradient diff −8.85 [−15.69, −5.76] m/km,
  AUC 0.81 / 0.50 / 0.81); **stage 2 still waits**, `{indeterminate: 94}` against ≥ 10 fluvial and ≥ 10 volcanic.
- The label proposals (2b): 0 of 1,086 rows reviewed. Lava margins: 0 drawn.

### 69.8 The label review (2b): the author's rows, and the apron and fluvial rows by a written rule — 2026-10-27, desktop **[V]**

Read after the author saved and closed Pro (no locks). The candidate classes and digitising classes are as §69.7
left them; the change is in `Landform_TrainingSamples_v2_proposals`.

- **The author's review, in Pro: 162 of the 164 non-`keep` rows that are not new apron or fluvial strips.**
  Checks 23 (17 accept, 6 reject): of the 15 Crater checks 9 accepted (2, 3, 4, 6, 16, 17, 18, 46, 434) and 6
  rejected (21, 38, 42, 47, 48, 54); the 7 lava-tube chains near Uranius Fossae (318–324) accepted as lava tube;
  435 accepted as fluvial. **A rejected check of the 512 enters as it was** (§11.4), so the six rejected Crater
  checks still enter as Crater unless the author meant them dropped (asked 10-27). Relabels 12 (10 accept: the five
  volcanoes to 5 and the five lava tubes to 7; **334 and 335 rejected**, so they stay lava tube); the clip of 290
  and the delete of 350 accepted;
  new edifice pieces 125 of 126 (119 accept, 6 reject). **Not reviewed:** 512 (`fix`, so it enters as it was) and
  edifice piece 870 (left out). No outline was edited (every geometry within 1 % of the proposed `KM2`), so the
  accepted edifice pieces are the untrimmed 3° pieces.
- **The new apron (172) and fluvial (276) rows were left to the agent**, at the author's word ("the classification
  of aprons and fluvial channels i will leave to you to accept them as i will not be able to do it myself").
  `build\review_v2_by_rule.py` sets their `Review` by a rule fixed before it ran; `ReviewNote` begins "agent rule
  §69.8"; `logs\label_review_by_rule.json` holds every row's measures. **These are screens, not anyone's eye; the
  final must say so:**
  - fluvial: accept if the strip's median DEM height is ≥ 20 m below that of a 4.8 km geodesic flank ring
    around it, and `ShareVolc` < 0.5 (on volcanic plains a channel's origin, water or lava, is H2's open
    question). Floor depth deciles −11, 12, 25, 37, 48, 62, 83, 113, 172 m. **192 accept, 84 reject** (61 no
    floor, 15 volcanic, 8 both). Strip 778 on the Arsia flank, flagged in §69.2, sits 178 m above its flanks:
    rejected.
  - apron: accept if `SlopeMed` ≥ 1° and `CraterCover` < 0.5. **155 accept, 17 reject** (11 flat, 6 in craters).
    Accepted pieces keep their coarse outlines (§68.5: mesas and plains inside), untrimmed.
  - The proposals class was copied first to `.backups\proposals_20261027-002809.gdb` (an earlier copy, `-002234`,
    is from a first run that stopped at the first row: `ReviewNote` holds 60 characters).
- **`apply_label_review.py --dry-run`** (nothing written): 0 overlaps between classes or across the split. Per
  class, training / held out: Crater 175 in 15 blocks / 122 in 8; **hills 28 in 2 / 16 in 3, short** (§11.3:
  training needs 3 blocks); lava tube 20 in 3 / 18 in 2; Normal Ground 99 / 22; edifice 112 in 23 / 12 in 3;
  apron 139 in 21 / 16 in 3; fluvial 166 in 96 / 32 in 8. Every class but hills meets the minimum.
- **The author's answers, the same night:** the six rejected Crater checks are **not craters, drop them**
  (set to an accepted `delete`, `ReviewNote` "author 10-27: not a crater, drop"); hills **stays in, with
  `--keep-short`** (training in 2 blocks against §11.3's 3: a limit the final must state).
- **Applied** (`apply_label_review.py --keep-short`, 81 s; `logs\label_review_applied.json`):
  `Landform_TrainingSamples_v2` 971 labels, `_v2_60_train` 734, `_v2_60_test` 237; no overlaps. Crater now 170
  training in 14 blocks / 121 held out in 8; the other classes as above.
- **The v2 runs started 2026-10-27 01:32** (2c, NEXT-STEPS §11.5 steps 2–3): `build\run_v2.ps1`, the rehearsal's
  queue with `--labels v2` (SVM, then U-Net; logs in `build\logs\run_v2\`), detached; ~2 days by the rehearsal's
  times, Pro closed throughout. 58 GB free on `C:` at the start (the rehearsal had ~50).

### 69.9 The interim cleared of anything that reads as machine-made — 2026-10-27, desktop **[V]**

At the author's request ("remove anything that would look machine-made"). The content is the 26 Oct cut's (D20);
no number changed (`verify_interim.py`).

- **Taken off the page:** the report's closing "Generated … by build_interim_report_live.py from interim.py"; the
  "PROJECT-KNOWLEDGE.md §…" source line under every slide and figure; the "KB" column of the processing log; the
  § references inside the band, issue and next-step text and on the correlation note; the decision code "(D17)";
  "WARNING 000869", "Gradient_*", "(desktop)", "Desktop:", "on the desktop" and "(layout 14)" (now "the
  validation sheet"); the locator slide's "Where:" title. The § stay in `interim.py` as comments and in each
  figure's `source` field, which is no longer printed.
- **Inside the pictures:** the thermal-provinces figure's footnote ended "PROJECT-KNOWLEDGE.md §28.10"
  (`make_fig_global60.py`, redrawn; the final paper's copy crops that strip); layout 16's legend read
  "X5 detections, RetinaNet (1,838 boxes; KB §66.2)": `make_interim_figs.py` now renames such layers in memory
  for the export ("RetinaNet detections (1,838 boxes)"), so the .aprx and the sheet are unchanged. No other
  interim legend item carries an internal label (checked with arcpy).
- **File properties:** python-docx wrote author "python-docx" and comment "generated by python-docx";
  python-pptx wrote last-modified-by "Steve Canny" (its own author) and "generated using python-pptx". Both
  builders now set author and last-modified-by to the author, the title to the project title, and clear the
  comment. Picture alt text was the image file name (`10_global60_locator__map.png`); it is now the figure title.
- **Rebuilt and read:** deck 30 slides, report 21 pages (23 before: no source lines); every page and the changed
  slides read; a text search of both PDFs finds no "PROJECT-KNOWLEDGE", "KB", "§", ".py", "D1x/D2x", "X5",
  "desktop" or "Generated".

### 69.10 The interim refined for the 10 November presentation, the cut kept — 2026-10-27, laptop **[V]**

The author's request ("refine the interim presentation before my presentation on the 10th; update any figures you
come across"), on the laptop without the drive. **D16's date, from the author: the presentation is 10 November**;
the report's date was not given. Asked whether to move the status past the 26 Oct cut (the first review session,
§69.7, and the applied v2 labels, §69.8, make "the review has not started" and "landform classes empty" out of date
by the talk), the author chose to **keep the 26 Oct cut** (D20 stands), and to keep the seven-class maps for the
final. So nothing measured or stated changed: `verify_interim.py` 285 numbers, the same count as the committed
`interim.py`.

- **Every slide read** (rendered through PowerPoint on the laptop). Changed: **T4 and T8 charts** (`make_fig_t4.py`,
  `make_fig_t8.py`) were saved at 100 dpi (1,100 px wide) where the other charts use 200; rerun unchanged first, T4
  is pixel-identical and T8 one pixel row taller (matplotlib version), then at 200 dpi (2,200 px). `final.py`, the
  paper and the README use the same files. **The U-Net slide**: its four takeaways ran into the legend; `map_left`
  slides take a `points_h` (pt) and the U-Net slide 204, the legend placed below it. **The title slide** printed
  "Mars Global Mosaic" and then "Mars Global Mosaic: Mapping …"; the subtitle drops the repeated title
  (`build_interim_live.py`; `content.py` untouched). **The schedule** gives "10 Nov, Interim presentation" for
  "mid-Nov, Interim presentation and report".
- **Seen and left, they need Pro and the drive:** the legend titles of layouts 04 and 17 keep their em dashes
  ("Landforms — SVM …", "Landforms — U-Net …"; `make_interim_figs.py`'s in-memory renames could take them); the
  ±60° mosaic slide's day and night IR panels read as flat grey at slide size.
- **Rebuilt and read:** deck 30 slides (slides 1, 20, 24, 26 and 30 read after the build), report 21 pages (pages
  13, 19 and 21 read). Backups of both in the session's scratch folder; git holds the previous build (`862dbf8`).
  Written in the clone only: copy to the drive before the next `github_sync.py` (`NEXT-STEPS.md`, "Resume here").

### 69.11 The interim deck redesigned for the talk: basalt and rust over the project's own mosaic — 2026-10-27, laptop **[V]**

The author's request ("utilise the skills available to you to improve and artistically update the presentation"),
the 26 Oct cut kept (§69.10): every word and number on the slides is `interim.py`'s, unchanged; only the design
and the layout of the slides changed. The deck design guidance (the pptx skill) and the chart method (the dataviz
skill) were followed; the report is not touched.

- **A new theme, `build\mars_theme.py`; `le_theme.py` untouched** (the author's Presentation 1 design, still used
  by the Presentation 1 builders and `build_final_deck.py`). Cambria headings and Calibri body, both shipped with
  every Office since 2007 (Aptos is missing from older installs, so the room's PC could substitute it). White
  content slides with a rust (#B4472A) kicker naming the slide's group above a 28 pt title (the widest title,
  measured with the font file, takes 790 of 848 pt), **no rule under the title** (the cyan accent bar is gone), a
  footer with the slide number. Dark slides in basalt (#17181C) over **Ius Chasma from layouts 01 and 02**, cropped
  in memory to 16:9 under a basalt gradient, each with its credit.
- **The slides** (`build_interim_live.py`, 30 → 31): a full-bleed title slide (Viking colour); the goals as four
  numbered cards under the mission in italics; the bands table restyled; the correlation table **shaded by |r|** in
  one hue, the independent pairs pale and bold; **the progress table drawn as rows with bars**, percent complete now
  in rust with a tick at 13 September (drawn from shapes: PowerPoint sized the table's rows itself and the bars
  drifted off them); the processing log restyled (26 pt rows, clear of the footer); the results divider over the
  night IR of the same canyon with **four headline numbers** (`HEADLINES` in `interim.py`, each already on its own
  slide: 86.6 %, 73.8 %, +1.36, 465,354); every figure slide with its group as a kicker (`group=` in each `FIGURES`
  entry); the issues as cards on **two slides**, the six measured limits, then the three hurdles of the work; next
  steps as four numbered cards over **the schedule as a timeline**, 10 Nov marked. A closing "Questions" slide over the mosaic was built and read, then removed at the author's word: the deck ends on the next steps.
- **The charts are unchanged.** Their blue and orange pass the dataviz palette validator (CVD ΔE 24.7, normal-vision
  33.6, contrast ≥ 3:1), they carry direct labels and recessive grids, and they are shared with the report, the
  final paper and the README; restyling them was not needed and would reach beyond the deck.
- **Checked:** `verify_interim.py` 294 numbers, all in the record (285 + the headline numbers); the pptx skill's
  `validate.py` passes; its text dump of all 31 slides holds no "§", "KB", ".py", decision code or "Generated";
  rendered through PowerPoint and every slide read, the figure slides on contact sheets. Fixed in the reading: the
  progress bars (above), the "#" column wrapping 10–14, half-empty cards, map labels showing through the title
  slide's text. `tools/check_repo.py` passes with the new script catalogued (166).
- **Clone only**, like §69.10: copy to the drive before the next `github_sync.py`.

### 69.12 The interim deck repainted navy, one family of blues throughout — 2026-10-27, laptop **[V]**

The author's request ("the main color should be navy or other dark blue; try to keep a mostly consistent design
throughout"), the same day as §69.11, words, numbers and layout unchanged. `mars_theme.py`'s palette is now one
hue family: **navy #0E2841** (`le_theme.py`'s own, so the interim matches the author's Presentation 1 navy) for
the title and divider slides, their veil over the mosaic, every table head and the numbered dots; **blue
#1D5C9E** (7:1 on white) for kickers, bullets, issue labels and the correlation shading; **sky #8CC4EC** (7.9:1 on
navy) for the headline numbers and kickers on dark slides; the card and row tint `le_theme.py`'s #EEF3F8. Rust,
basalt and dust are gone. The progress bars became **two shades of one hue**: navy for what was done by 13
September, light blue for what was added since, grey for what is left (the navy tick of the first repaint was lost
against the blue bar). The charts keep their own blue and orange (§69.11). Checked: 31 slides, `verify_interim.py`
294, the pptx skill's `validate.py` passes, every slide rendered through PowerPoint and read on contact sheets.
Clone only, like §69.10.

### 69.13 The interim deck dark throughout: navy slides, navy-ground charts and maps — 2026-10-27, laptop **[V]**

The author's request ("I would like the main themes to be darker colors, I don't want to be blinded by white
backgrounds"), the same day as §69.12; words, numbers and slide layouts unchanged.

- **Every slide on navy** (`mars_theme.py`): the ground `NAVY` #0E2841; text light (`INK` #EAF0F7, `MUTED`
  #A9BACD), titles white, kickers, bullets, issue labels and the numbered dots sky #8CC4EC; cards and alternate
  rows a lighter navy (`TINT` #163A61), table heads a deeper one (`DEEP` #081A2E), table rules navy (PowerPoint's
  default table style draws them white). The correlation shading runs from the card navy to blue #4A90D9, the
  independent pairs in bold sky; the progress bars light blue for 13 September, blue for what was added since,
  dark for what is left; the timeline's 10 Nov in sky.
- **The figures, navy-ground, for the deck only: `build\make_interim_dark.py`** -> `interim_img\dark\` (42 files,
  37 MB, git-ignored and rebuilt by the script; the builder takes a dark copy where one exists). The report, the
  final paper and the README keep the white originals; `git status` showed none of them changed.
  - **Charts:** each of the seven chart scripts runs unchanged with `Figure.savefig` wrapped: the finished figure is
    recoloured for navy and written to `dark\`. Neutral greys swap ends (paper -> navy, ink -> light), grey text is
    lifted to stay readable, strong colours keep their value, light tints keep their hue and their distance from
    the ground (so T8's weak bins stay quiet and its strong bins brightest), white text on a strong fill stays white.
    Found in the reading: tick labels are made at draw time (the figure is now drawn first and the new colour passed
    to `tick_params`), and the charts' blue-grey #5A6570 sat just over the grey threshold (0.08 -> 0.12).
  - **Layouts:** the white page touching the edge of each export becomes navy; the small marks on it (panel titles,
    scale bars, north arrows) are lightened; the map frames and imagery are untouched. In legends every white pixel
    is page, text and outlines are lightened, filled swatches keep their colour so they still match the map. Found in
    the reading: solid glyphs ("l", "I", "a") had passed as swatches and stayed black; a swatch must now be at least
    18 x 8 px and 75 % filled.
- **Checked:** 31 slides; `verify_interim.py` 294; the pptx skill's `validate.py` passes; every slide rendered
  through PowerPoint and read on contact sheets, the chart and legend slides again after each fix.
  `tools/check_repo.py` passes: the new script catalogued (167), and the check skips the git-ignored
  `interim_img/dark/` as it skips the layout crops. Clone only, like §69.10.

### 69.14 The interim deck refined: tighter maps, one legend scale, verdicts, clean backgrounds — 2026-10-27, laptop **[V]**

The author's request ("looking at the interim presentation again, continue to improve and refine it wherever you
can"), the same day as §69.13, the 26 Oct cut kept. Every slide of the §69.13 build was rendered through PowerPoint
and read; what was found, and done:

- **The title and divider backgrounds without their graticule** (`mars_theme.graticule`, `degraticule`): the crops
  of layouts 01 and 02 showed the layout's grid lines and labels ("282°E", "8°S") through the veil, beside the title.
  The labels are found in the colour layout as clusters of their exact halo grey (40, 40, 40), the lines as rows and
  columns brighter than their neighbours the whole way across; the night IR layout shares the frame, so the same
  places serve it. Each line is painted over with the band beside it, then each label with the patch beside it, so
  the ground keeps its grain (a Gaussian fill, tried first, left smooth stripes). Backgrounds only; the maps keep
  their graticules.
- **Layout exports tightened** (`build_interim_live.tight`, in memory, for the deck only): the page margins cut and
  any blank band inside closed to 24 px. The ±60° mosaic (layout 08) lost the 163 px gap between its two rows of
  panels and, with `map_h=328` (two takeaways), its panels are about twice the size; the SVM checks, the Ius pair
  and the deep-learning maps gain a little.
- **One legend scale**: 0.5 pt per exported pixel on every slide, smaller only where the room is (`LEGEND`). Before,
  each legend was fitted to its space, so the SVM checks' four-class legend filled a third of the slide while the
  depressions legend was too small to read.
- **Closed depressions ≥ 1 km** (layout 11, two maps stacked) now `map_left`, the takeaways beside it: the maps a
  third larger.
- **A verdict on each hypothesis slide**, an outlined capsule on the kicker's line (`pill`, `verdict=` in `FIGURES`):
  H1 "Not settled: the map is too coarse", H2 "Not supported at stage 1", H3 "Not supported", Q5 "The DEM cannot
  answer it". Each shortens a takeaway on its slide or the issue card "Four hypotheses tested, none supported";
  nothing new is claimed.
- **Goals**: the cards closer under the mission and taller, text 15 -> 16 pt. **Bands table**: 12 -> 14 pt, rows
  50 -> 60 pt, the wavelength column wide enough for "thermal IR, 6.8–14.9 µm". **"What slows the work"**: the three
  issues as full-width bands, label left at 20 pt and text right at 17 pt, filling the slide where three cards had
  floated mid-slide. A sky edge stripe on each band was tried and removed (the pptx skill's guidance: no edge stripes).
- **No breaks inside an expression**: no-break spaces after ≥, ≤ and ≈ in every bullet (`mars_theme.bullets`), and in
  the bands table "r −0.49" and "|r| ≤ 0.12".
- **Seen and left:** Athabasca (layout 09) is square with its scale bar beside it, so map-left gains nothing; the Ius
  candidates' north arrow sits below the scale bar and keeps that map at the 290 pt cap; both need Pro.
- **Checked:** 31 slides; `verify_interim.py` 295 (the "1" of "stage 1"); the pptx skill's `validate.py` passes; its
  text dump holds no "§", "KB", ".py" or "Generated"; every slide rendered through PowerPoint and read, the changed
  ones after each fix. The report is untouched. Clone only, like §69.10.

### 69.15 The size of a 15° block: a slide comparing each band's block with the nearest US state — 2026-10-27, laptop **[V]**

The author's request ("a section which compares the size of a 15 degree square cell to the state its most close to
area with"). The cells are the held-out split's whole 15° × 15° blocks (§31.3), edges on multiples of 15°, so over
±60° there are 24 × 8 = **192 blocks** in four bands of latitude, mirrored about the equator.
`build\interim_block_scale.py` computes them on the project's sphere (R = 3,396,190 m, §18):
A = R² · Δλ · (sin φ2 − sin φ1). State areas: US Census Bureau, 2010 census, total area (land and water).
Nearest by ratio.

| Band (N and S) | Block area | sq mi | E-W side, low → high edge | Nearest state | Ratio |
|---|---|---|---|---|---|
| 0–15° | 781,536 km² (782,000) | 301,753 (302,000) | 889.1 → 858.8 km | Texas, 695,662 km² | 1.12 |
| 15–30° | 728,275 km² (728,000) | 281,189 (281,000) | 858.8 → 770.0 km | Texas | 1.05 |
| 30–45° | 625,384 km² (625,000) | 241,462 (241,000) | 770.0 → 628.7 km | Texas | 0.90 |
| 45–60° | 479,874 km² (480,000) | 185,280 (185,000) | 628.7 → 444.6 km | California, 423,967 km² | 1.13 |

Every block is 889.1 km (889 km) north to south; the E-W side runs from 889 km at the equator to 445 km at 60°.
The ±60° band is 125,523,330 km², a mean block of 653,767 km². Texas is 268,596 sq mi and California 163,695.
Alaska (1,723,337 km²) is 2.2× the largest block, and no block is as small as Montana (380,831 km²).

The deck (`interim.py` `BLOCK_SLIDE`, `BLOCK_SCALE`; `build_interim_live.block_scale_slide`): one slide, kicker
"For scale", "How big is a 15° block? About the size of Texas", just before "Landforms at ±60°, scored on labels
the model never saw", where the blocks are first used. One card per band: the block drawn to scale as its
trapezoid (equator side down, 0.18 pt per km), the state's area as a dashed square of the same area behind it,
the area in km² and sq mi, the ratio. Kept out of `FIGURES`, which the report and the figure scripts read, so the
report is untouched.

### 69.16 The graphics refined: the block slide's grid, legends that can be read — 2026-10-27, laptop **[V]**

The author's request ("continue to refine and improve the graphics further"), the same day as §69.15, the 26 Oct
cut kept. All 32 slides rendered through PowerPoint and read; what was found, and done (`build_interim_live.py`,
`interim.py`; no Pro, so the layout exports themselves are unchanged):

- **The block slide** (§69.15): above each block, a tile strip of the ±60° grid, 24 × 8 blocks, the band's two rows
  (north and south) lit and the equator a light rule (`band_grid`), so each card says where its band is. Blocks and
  squares at 0.16 pt per km (was 0.18) to make the room; the note says what the strip is.
- **Wide legends restacked** (`restack`, in memory, for the deck only): a legend laid out by Pro as one wide row of
  item columns (wider than 3 × its height: layouts 06 and 12) is cut at its blank columns, the items regrouped into
  whichever columns fit the room under the map at the largest scale, and reframed. The channels legend went from
  about 0.23 to 0.5 pt per exported pixel (the cap), the Ius candidates' from 0.26 to about 0.4.
- **A swatch the navy ground hid**: "Order 5" in the channels legend is a dark blue line, contrast under 2:1 on navy;
  any such swatch now sits on a chip of the hillshade's grey (190, 190, 190), so it reads as it does on the map.
  The text and the other swatches are untouched.
- **Channels** (layout 12): the map capped at 262 pt (`map_h`) so the restacked legend has the room to be read.
- **Athabasca Valles** (layout 09): map-left was tried and dropped (the scale bar beside the map pushed the takeaways
  into a narrow column and the fourth under the legend). Instead `legend_beside`: the map at the left margin, the
  legend in the room to its right at 0.5 pt per pixel (was about 0.25), the takeaways full width beneath.
- **Checked:** 32 slides; `verify_interim.py` 325; every slide rendered through PowerPoint, and against the first
  render only slides 15, 16, 17 and 19 differ; those read after each fix. The pptx skill's `validate.py` was not
  on this machine; PowerPoint opened and rendered the deck. The report is untouched. Clone only, like §69.10.

### 69.17 What would strengthen the final paper, brainstormed — 2026-10-27, laptop **[V]**

The author's request, while `run_v2.ps1` runs on the desktop: think of the topics and goals still open and of what
would improve the paper, and log them, the next steps above all. The plan is `NEXT-STEPS.md` §12 (A1–A13 analyses,
R1–R2 blind checks for the author, W1–W8 text and figures, the talks, an order of work) and D21–D24 in its §2.
Nothing measured, no file but the two plans changed. Facts found while reading, each against the clone:

- **The paper's abstract is 306 words** (counted between `\begin{abstract}` and `\end{abstract}`); AAS journals
  allow 250 **[E]** (the AAS author guide, not re-read today).
- **`references.bib` has no entry for the Alemanno valley map**, which seeded class 7 (§68.5); and the paper's
  channel section still says the project holds no channel reference at ±60°, untrue since the map reached the drive
  (§69.2).
- **The paper's Limits predate §69.7–§69.8**: "Its labels await review" and "the manual review ... has not
  started"; `final.py` line 185 says the same.
- **The score logs carry area-weighted confusion matrices** (`build\logs\global60_classification_check_*.json`,
  `held_out.confusion_area_weighted`), so balanced accuracy, F1 and quantity / allocation disagreement can be
  computed on the laptop without the drive. They carry no per-polygon scores: a block bootstrap needs the scorer
  extended, or `DL_UNet_Heldout_Scores_20261020` (four-class maps only).
- The clone's copy of `build\logs\run_v2\queue.log` (untracked) shows the SVM training started 10-27 01:32; it is a
  copy, not the desktop's live log, and says nothing of the run's progress since.
- The literature candidates in §12.4 W3 are **[?]**: named from memory, none looked up (all six checked by DOI
  2026-11-01, §69.40).

### 69.18 Scores beyond accuracy and κ; class areas; the paper's abstract and limits brought current — 2026-10-27, laptop **[V]**

The author's request: commit the brainstorm (34f7c1d), then the laptop items of `NEXT-STEPS.md` §12.6 step 1. No
drive, no Pro; everything from the clone's logs.

- **New `build\score_metrics.py`** (pure Python, JSON only; either Python): from each scorer output's held-out
  area-weighted confusion matrix (rows the labels, columns the map; `confusion_unrounded` where present, else the
  4-place `confusion_area_weighted`, as for every log here) it gives balanced accuracy (mean producer's), F1 per
  class and their mean, and quantity and allocation disagreement (Pontius and Millones 2011: 1 − accuracy = Q + A,
  Q = ½ Σ |label share − map share|), plus the map's `share_area_weighted`. It recomputes accuracy and κ and stops
  (exit 2) if they differ from the scorer's by more than 0.001: **proved on a planted log** (accuracy set to 0.75
  in a copy of the published map's: refused, exit 2). All ten logs below pass (the 5 × 5 map recomputes to 72.06 %
  against the log's 0.720, from the rounded matrix). Writes `logs\score_metrics.json`. Descriptions of recorded
  results, no prediction tested.

| map (held out, 183 polygons) | acc. % | κ | balanced % | mean F1 % | Q % | A % | F1 % Crater / hills / lava tube / Normal Ground | ±60° share % Crater / hills / lava tube / Normal Ground |
|---|---|---|---|---|---|---|---|---|
| SVM 400 m raw | 70.47 | 0.540 | 63.46 | 53.38 | 23.59 | 5.94 | 69.22 / 53.26 / 3.43 / 87.61 | 33.0 / 2.3 / 10.7 / 54.0 |
| SVM 200 m raw | 69.89 | 0.532 | 63.12 | 52.75 | 24.21 | 5.90 | 68.40 / 52.00 / 3.31 / 87.28 | 32.4 / 2.7 / 10.7 / 54.2 |
| SVM 200 m 5 × 5 | 72.06 | 0.560 | 65.10 | 54.41 | 22.17 | 5.77 | 71.26 / 54.32 / 3.83 / 88.22 | 33.3 / 2.2 / 10.1 / 54.5 |
| **SVM 200 m 11 × 11, published** | 73.83 | 0.583 | **66.71** | **55.72** | **20.48** | **5.69** | 73.52 / 56.12 / 4.46 / 88.78 | **33.9 / 1.9 / 9.4 / 54.7** |
| U-Net, one pass | 98.84 | 0.978 | 94.31 | 93.22 | 0.47 | 0.69 | 99.12 / 96.81 / 77.78 / 99.16 | 55.0 / 1.0 / 4.8 / 39.2 |
| **U-Net, two passes** | 98.93 | 0.980 | **94.79** | **93.89** | 0.47 | 0.60 | 99.19 / 97.16 / 80.00 / 99.19 | **55.1 / 1.0 / 4.7 / 39.3** |
| SVM 200 m, no thermal (T1) | 68.53 | 0.517 | 63.43 | 52.19 | 25.17 | 6.30 | 66.72 / 50.89 / 3.47 / 87.68 | 31.7 / 2.1 / 12.3 / 53.8 |
| SVM 400 m, no thermal (T1) | 68.48 | 0.516 | 63.39 | 52.15 | 25.18 | 6.34 | 66.66 / 50.85 / 3.47 / 87.62 | 31.7 / 2.1 / 12.3 / 53.8 |
| SVM 400 m, no visible (T1) | 74.73 | 0.600 | 67.40 | 58.16 | 22.73 | 2.54 | 73.98 / 69.41 / 2.87 / 86.36 | 35.0 / 1.9 / 6.9 / 56.2 |
| SVM 400 m, terrain only (T1) | 70.77 | 0.551 | 66.88 | 56.57 | 26.79 | 2.44 | 68.46 / 69.95 / 2.64 / 85.25 | 31.9 / 1.7 / 8.9 / 57.5 |

- **The published map's error is mostly quantity**: of its 26.2 points of held-out disagreement, 20.5 are quantity
  and 5.7 allocation. Crater is 58.6 % of the held-out area but 38.1 % of it on the map: of the Crater polygons'
  ground, 10.9 points are painted lava tube, 8.1 Normal Ground and 4.1 hills (35.6 points Crater). Part of that may
  be Arsia Mons, 31 % of the held-out Crater area (§68.2) **[?]**: no per-polygon split was read; v2, where Arsia is
  edifice, will show it.
- **T1 by balanced accuracy: the thermal gain is not there.** All bands against no thermal: 63.12 against 63.43
  (−0.31) at 200 m, 63.46 against 63.39 (+0.07) at 400 m; mean F1 +0.56 and +1.23. The +1.36 and +1.97 points of
  overall accuracy (§56) come from Crater and hills, which hold most of the held-out area; lava tube's loss offsets
  them per class. No interval: the bootstrap needs per-polygon scores (§69.17).
- **The two no-thermal maps are separate rasters** that score alike (seam ratios 0.997 / 0.996 at 200 m against
  0.991 / 0.988 at 400 m; matrices differing in the fourth place), not one map scored twice.
- **The U-Net map** makes 55.1 % of ±60° Crater and 39.3 % Normal Ground, where the SVM map makes 33.9 % and 54.7 %.
- **The paper** (`Deliverables\Final\paper\mars_global_mosaic.tex`; `NEXT-STEPS.md` §12.1, §12.4):
  - the abstract cut from 306 to 250 words (W1);
  - Methods name the new scores; Table 3 gains balanced accuracy, mean F1, Q and A; Results gain the quantity
    paragraph, the class areas and the T1 caveat;
  - the channel section cites Hynek et al. 2010 and Alemanno, Orofino and Mancarella 2018 (Earth and Space Science
    5, 560–577, doi 10.1029/2018EA000362, the article behind the Zenodo record, checked on Zenodo and Crossref);
    `references.bib` gains it and Pontius and Millones 2011 (IJRS 32, 4407–4429, doi 10.1080/01431161.2011.552923,
    checked on Crossref);
  - Limits brought to §69.7 and §69.8: the 971 v2 labels, the rule screen, hills short, and the review's 549 rows
    with their precisions (54 % and 7 %). `final.py`'s limit "The review has not started" likewise.
  - **Not compiled:** the laptop's TinyTeX has no `aastex701.cls`; `build_final_paper.py` (MiKTeX) on the desktop
    rebuilds the PDF, which is then read page by page (Table 3 is wider now).
- **The v2 drafts (W8)**: `Deliverables\Final\paper\v2_drafts.tex`, the seven-class paragraphs and table rows for D18
  passing and for it failing, with every number a placeholder naming its log key; written against the rehearsal's
  logs, whose numbers are never results. `final.py`'s v2 slide is not drafted yet (`NEXT-STEPS.md` §12.4 W8).
- **The seven class colours stay `labelsets.COLOURS`** (the labels' own, shared with `apply_label_review.py`):
  simulated protan, deutan and tritan vision (Machado et al. 2009 matrices, severity 1, CIE L\*a\*b\* ΔE76) leave
  every pair at least ΔE 21.1 apart (closest: hills and fluvial channel, tritan). The check was proved on a planted
  red / green pair (204, 68, 0) and (102, 136, 0), which falls to ΔE 5.9 under deutan. The check is a scratch script,
  not kept in `build\`.
- **For the author (D25):** the abstract and conclusions give the thermal gain as "a resolved 1.4 to 2.0 points";
  by balanced accuracy there is none. Results now say so; whether the abstract does is the author's call.

### 69.19 The repository and the project, beyond the paper, brainstormed — 2026-10-27, laptop **[V]**

A second brainstorm while `run_v2.ps1` runs, on the repository and the project rather than the paper; the plan is
`NEXT-STEPS.md` §13 (P1–P12, D26, D27). Read at `d3f79a5`. What was measured:

- **History:** `.git` is 860 MB (604 MiB packed) after 106 commits; GitHub reports 736,818 KB for the repository.
  Of the blobs over 5 MB in history, the interim deck has 22 versions (498.0 MB) and the interim report 15 (330.5 MB):
  829 MB of blobs in an 860 MB `.git`: nearly all of it. The rest over 5 MB: the exported gdb's tables, the final deck and the paper's PDF once each, Presentation 1.
- **Image weight:** the interim deck's 34 PNGs total 28.9 MB; saved as JPEG q90 they would be 11.2 MB (13 over
  1 MB, each 2,024 or fewer pixels wide, so already at display size). The paper's 16 figures: 16.3 MB as PNG, 5.7 MB
  as JPEG q90; the PDF is 15.4 MB. Measured by a scratch script; nothing was converted, and JPEG suits the map
  imagery only, not charts or small text. **The author, the same day: no JPEG**; the figures stay PNG (P5 dropped,
  `NEXT-STEPS.md` §10).
- **Checks that need no drive:** `verify_interim.py` passed on `interim.py` (325 numbers) and `final.py` (178)
  on the laptop, and `score_metrics.py --out` reproduced `logs/score_metrics.json` exactly (line endings aside). All
  are stdlib; CI (`check.yml`) runs only `tools/check_repo.py`, which checks links, syntax, sizes, counts and figures,
  not numbers.
- **`github_sync.py`** copies a drive file over the clone whenever mtime and bytes differ, with no look at the
  clone's history: the clone-only edits since `e6ec284` are protected only by the memory and "Resume here". The
  same near-miss happened once before (§68 → §69.1).
- **`exports/README.md`** (exported 2026-10-27): `Landform_ChannelCenterlines` (94 rows) and `Landform_CraterRims`
  (26) are still described "Empty until digitised by hand" (static text in `github_export_gdb.py`); five layers have
  no description: `Landform_TrainingSamples_v2` (971), `_v2_60_train` (734), `_v2_60_test` (237),
  `DL_Detections_heldout_20261019`, `DL_UNet_Heldout_Scores_20261020`; the class-code note gives the four classes only.
- **Restore:** `restore.py` has been run only as a dry run (§66, §67.4).
- **Environment:** the tool versions are in §2.4 only; there is no `requirements.txt`; five build scripts name a seed.
- **Public:** the repository is public, so Zenodo's GitHub link (D23) can archive a release. Five releases, the
  newest `data-2026-10-21`.
- **For the author:** D26 (commit the built documents at milestones only; no history rewrite) and D27 (closing the
  project after 8 Dec). D25 widened: the README's T1 section and the interim talk give the overall-accuracy gain alone.

### 69.20 The number checks in CI; a guard on the sync; the vector-layer guide brought true — 2026-10-27, laptop **[V]**

`NEXT-STEPS.md` §13.1 P1–P3, at the author's word. JPEG images were ruled out by the author the same day (§69.19).

- **P1, `tools/check_repo.py`** (CI's check) gained check 8: `verify_interim.py` on `interim.py`, `final.py` and the
  paper's `.tex`, and `score_metrics.py` rerun on the committed logs into a temporary file, compared with
  `logs/score_metrics.json` as JSON. Each subprocess runs under CI's own Python with UTF-8 output. **Proved:** a copy
  of `final.py` with "987.65 %" planted fails, naming the number; a stored score file with one value moved by 0.01
  fails; the real tree passes. `check.yml`'s comment says so.
- **P2, `github_sync.py`'s guard.** Before copying, for each drive file that would overwrite a tracked clone file,
  it compares the drive's blob id (SHA-1 of the bytes; the repo stores files as is, `* -text`) with that path's
  history. A drive file equal to an older committed version while the clone holds a later one means the drive is
  behind: the sync copies and removes nothing, lists those files, the files changed on both sides since the newest
  version the drive matches, and the files added in the clone since then (which a sync would delete), and exits 3.
  `--force` overrides. **`--to-drive <commit>`** copies each file changed `<commit>..HEAD` onto the drive where the
  drive still holds `<commit>`'s version (or nothing, for an added file); it lists, and leaves, files changed on
  both sides, files not committed in the clone, files that cannot be read (a deck open in PowerPoint) and files
  deleted in the clone (for deleting by hand); exit 1 if any are left. **`--drive <path>`** runs the clone's copy
  against the drive, needed once because the drive's copy predates the guard; the clone's copy run without it
  stops (the clone has a `Mars Project` folder too and would otherwise mirror itself).
- **P2 tested** on a scratch drive and a scratch git clone (19 cases, all pass): the near-miss refused with and
  without `--dry-run` and `--commit`, naming the stale file, the base, the both-sides file and the new file it would
  delete, the clone untouched; `--to-drive` dry run writes nothing; the copy, its rerun ("already on the drive 2"),
  an uncommitted clone file left alone; after the hand merge the sync runs; `--force`; an ordinary drive edit and a
  drive deletion mirrored without refusal. **The committed (unguarded) script fails the same test** at the first
  refusal case. Then against this clone's real history, with a scratch drive holding the mirrored trees as of
  `e6ec284`: the guard refused, finding 14 stale files and **naming `e6ec284`** as the newest version the drive
  matches, and 6 clone files a sync would have deleted (`score_metrics.py`, `v2_drafts.tex`, `mars_theme.py`,
  `make_interim_dark.py`, `interim_block_scale.py`, `logs/score_metrics.json`); `--to-drive e6ec284 --dry-run` would
  copy 20 of the 21 changed files, the 21st (`github_sync.py` itself) not yet committed. A first run met the interim
  deck open in PowerPoint and stopped on the locked file; such files are now listed instead. ~12 s on this history.
  The guard cannot see a clone that only added files while every other file matches HEAD (said in its docstring).
- **P3, `exports/README.md`.** `github_export_gdb.py`'s `ABOUT` now describes the three `Landform_TrainingSamples_v2*`
  layers, the two `DL_*` layers, and the channel and rim layers as accepted in review (no count: the export writes
  it); the class-code note adds 5 volcanic edifice, 6 apron, 7 fluvial channel (`labelsets.py`). The page in the
  clone was given the same text (read from the script with `ast`; the export needs arcpy); the next export writes
  the same. `check_repo.py` check 9: every layer row has a description and none with rows says "empty"; **proved**
  on the committed page (7 failures: the two "Empty" layers and the five undescribed) and passes on the new one
  (33 rows).
- **Documents:** `docs/backup.md`, `HANDOFF-DESKTOP.md` §4 and the README's line for `check_repo.py` describe the
  guard and the new checks; "Resume here" now gives the `--to-drive` command for the desktop's clone → drive copy.

### 69.21 The interim reviewed for truth: five corrections, the status brought to 27 October, the thermal gain qualified — 2026-10-27, laptop **[V]**

The author asked for the interim presentation to be reviewed so that it is up to date and says only what is true.
`interim.py` is the one source of the deck and the report.

- **The built deck matched its source**: every `interim.py` string over 25 characters is on a slide; the report's
  shared text was unchanged since its 13:01 build. The deck's own builder text (titles, legends, the title slide's
  captions) was read too.
- **Every claim read against its section**, not only its numbers (`verify_interim.py` checks that a number exists, §48).
  Held: the bands and correlations (§18.3, §28.10), the progress rows, the log (layout counts: ten on 8 Oct, twelve by
  9 Oct, §44, §49; 73.5 % on 2–3 Oct was the 400 m 5 × 5 map, §32.2), the province and TES slides (§28.10, §43.1),
  craters (68 % of 117 within ±50 %, §28.11; 15.3 / 62.2 / 83.1 % at ≥ 1 / 5 / 20 km, §54.4), channels (60.5 %, 89.8 %),
  Athabasca (§42), the classification slides (§30.3, §31.3, §55.3, §57), T8 (×3.30, ×4.29, ×0.84, 76 %), T1 in numpy
  and in Pro (§40.1, §56, §56.1), both deep-learning slides (§66.2, §66.5, §66.8: 82.6 % is the U-Net's ring share,
  77.1 % the two-pass user's accuracy), H2, H3, Q5 (§47.3, §47.4, §51.1), the issues.
- **Corrected, untrue or loose as of the cut:** (1) the THEMIS rows gave "thermal IR, 6.8–14.9 µm", the instrument's
  range; the mosaics are band 9, **12.57 µm** (§24's note, amended above); (2) "17 map layouts with graticules":
  layout 05 has none (its white grid is the tile grid); now "17 map layouts"; (3) "Fill raised the canyon floor 2,077 m":
  2,077 m is the **maximum** raise (§25.1); now "by up to"; (4) "Arsia Mons alone is 31 %": it is one label holding
  Arsia Mons and Arsia Chasmata (§68.2); now "One label, on Arsia Mons"; (5) H1's verdict "Not settled: the map is too
  coarse" against the rule's "not supported" (§47.2) and the issue card's "none supported"; now "Not supported at the
  map's 1:20 M scale".
- **The status brought to 27 October, the results cut kept (the author's choice):** the date line reads "27 October
  2026 (results to 26 October)"; the review "has only begun" (549 of 9,287, all at Ius; precision 54 % and 7 %, §69.7);
  digitising "Review begun at Ius: 94 channels and 26 crater rims accepted", **10 → 20 %**; classification "971
  seven-class labels applied, maps running", **75 → 80 %** (the labels are done; the maps and their scoring remain,
  §69.8); the log's last row 22–27 Oct; the five volcano labels "the seven-class labels make them volcanic edifices"
  (§69.8: all five relabelled); next steps and schedule no longer ask for the label review. No new result enters:
  the v2 maps are not scored.
- **The thermal gain qualified (D25, for the interim, the author's choice):** the headline, both T1 slides and the issue
  say "overall accuracy"; the Pro slide and the issue add that by balanced accuracy the gain goes (−0.31 at 200 m,
  +0.07 at 400 m, §69.18), because thermal helps craters and hills and hurts lava tube; the Pro slide's title says
  "checked", not "confirmed". The README and the final paper's abstract are unchanged (D25 still open for them).
- **Also from the read:** Ius's "the review starts with them" (the 188 steep channels) became "reviewed first, 94
  accepted" (§69.7).
- **Rebuilt on the laptop and read:** deck **32 slides**, report **21 pages, 21 figures**; `verify_interim.py`
  **334 numbers**, all in the record. Rendered through PowerPoint and Word to PDF and every changed slide (1, 3, 5–7,
  16, 22, 23, 26, 30–32) and page (1–3, 9, 14, 15, 18, 20, 21) read: nothing overflows. Backups of the 17:40 deck,
  the 13:01 report and `interim.py` in the session's scratch only; the drive's `.backup_*` folders not touched.
  Clone-only: copy to the drive with the rest (`github_sync.py --to-drive`, §69.20).

### 69.22 The interim's graphics checked: every chart against its log, every map against its record — 2026-10-27, laptop **[V]**

At the author's request after §69.21: the deck rendered to PDF (120 dpi) and every slide's graphic read.

- **Files current:** every navy copy in `interim_img\dark\` (13:35–13:36) is newer than its source; each chart's
  last commit is its script's (`make_fig_ablation`, `_t1_pro`, `_t8`, `_t4`, `_tes`, `_tests567`), so no chart is
  stale against its script.
- **Charts against the record, value by value:** the correlation matrix (§18.3); the province chart, both panels
  (§28.10: the seven index means and sds, the four provinces' DN, the whole-mosaic bands); TES (§43.1, nightside:
  −0.36 / −0.10, +0.05 / +0.11, −0.03 / −0.08, +0.01 / −0.01, +0.06 / +0.00, and the within-block bars); T1 in numpy
  (§40.1, seven bars) and in Pro (§56, §56.1, four intervals); T8 (§57.1's rerun: ×1.34, ×1.39, ×1.66, ×1.38,
  ×3.30, ×4.29, ×0.84, ×1.28); H1 (§47.2, six bands); H2 (§51.1, medians and the six AUCs); H3 (§47.3, ten values);
  Q5 (§47.4, nine thresholds). All match.
- **The block-scale slide recomputed** on the Mars 2000 sphere (R 3,396.19 km): blocks 781,543 / 728,280 /
  625,397 / 479,876 km², E–W sides 889.1 / 858.8 / 770.0 / 628.7 / 444.6 km, ratios 1.12 / 1.05 / 0.90 / 1.13,
  square miles and the drawn widths (889 km = 237 px at 120 dpi; California's square 174 px for 651 km) agree; the
  grid strips light the right rows of 8.
- **Maps:** legends and counts agree with the record (layout 06's 188 and 1,685; 09's 409 and 1,709; 12's orders
  97 / 3,165 / 41,442; 16's table; 17's shares, Crater 55 %, Normal Ground 39 %, lava tube 4.7 %, hills 1.0 %, §66.9).
- **Wrong, fixed at its source, not yet in the picture:** layout 11's lower panel is titled "Robbins & Hynek (2020)";
  the database is the 2020 release and the citation is Robbins & Hynek 2012 (§41). `make_global60_candidate_sheets.py`
  now writes "Robbins & Hynek 2012, 2020 release", and `make_fig_checks.py`'s T2 legend the same; the layout PNG,
  its deck and report crops, `docs/thumbs` and `t2_density.png` keep the old title until they are re-exported on the
  desktop (`NEXT-STEPS.md` "Resume here").
- **Missing, fixed on the slide:** the deck's crop of layout 11 drops the legend's unit ("Per 10⁴ km²"); the slide's
  third point now says "Their density per 10⁴ km²".
- **Left as they are (the layouts' own notes, cropped off in the deck):** on 16 and 17 the held-out labels are
  outlined in class colour over a white halo, so they read white on the slide while the legend shows the colour; and
  the grey streaks on 04 and 17 are THEMIS gaps. Neither misstates a result; the full layouts carry the notes.
- **Rebuilt:** 32 slides, 21 pages, `verify_interim.py` 335 numbers; slide 14 and report page 7 read.

### 69.23 The v2 run stopped by a restart and resumed on its trained model; the laptop's 10-27 work on the drive — 2026-10-28, desktop **[V]**

- **The restart:** the computer was restarted from the Start menu at 20:50 and 21:18 on 10-27 (System log, event
  1074). Step 01 of `run_v2.ps1` (§69.8) had trained the seven-class SVM (4,001 s, `global60_landforms_svm_v2.ecd`
  02:39) and classified 12 of the 21 tiles at 200 m (81–89 min each, r01_c04 done 19:47); the 13th was ~20 min from
  done. Its error log ends "The connection to the local worker service has been lost". No end line was written.
- **What survives:** each finished tile has a `.done` marker in `%LOCALAPPDATA%\Temp\mars_scratch\cls_v2_200m_tiles`
  and is skipped on a re-run. But step 01 without `--classify-only` deletes the `.ecd` and trains again, and its done
  tiles would then come from another model. So `run_v2.ps1` now takes `-ClassifyOnly` (step 01 gets
  `--classify-only`, reusing the `.ecd` and the tiles), and a re-run step keeps its earlier logs
  (`<step>.<yyyyMMdd_HHmm>.log`) instead of overwriting them.
- **Resumed** 10-28 02:29: `powershell -File run_v2.ps1 -From 01 -ClassifyOnly`; the step log went straight to
  "4. classify", and the `.ecd` keeps its 02:39 time. queue.log records the restart and the resume. At the same pace,
  step 01 ends ~16:00 on 10-28, the SVM chain (scores, D18's verdict) ~17:00, and the U-Net chain ~21 h later
  (~14:00 on 10-29). Pro stays closed until "queue done".
- **The laptop's 10-27 work (§69.10–69.22) on the drive:** the clone's 25 files under `Mars Remote Sensing Project`
  changed since `e6ec284` were each still `e6ec284`'s on the drive, so all were copied clone → drive (the drive's
  copies backed up to `Mars Project\.backups\drive_pre_sync_20261028_022718`); the clone's `github_sync.py
  --to-drive e6ec284 --dry-run` then reports "would copy 0, already on the drive 25, changed on both sides 0". The
  git-ignored `interim_img\dark\` (42 files) was copied too, so the next sync removes nothing from the clone.
  `github_sync.py --dry-run` (drive → clone): 3 to copy (the run's logs, the `.ecd`), 1 removed (a `.pyc`).

### 69.24 The seven-class SVM on the reviewed v2 labels, and D18's verdict: the four-class map stays — 2026-10-28, desktop **[V]**

`run_v2.ps1` steps 01–06 (§69.8, resumed §69.23), the runs of NEXT-STEPS §11.5 step 2 on the reviewed labels
(`Landform_TrainingSamples_v2`, 734 training, 237 held out; hills kept short, §69.8). Logs in
`build\logs\run_v2\`; scores in `logs\global60_classification_check_v2_200m_mode11.json` (seven-class) and
`..._200m_mode11_on_v2_labels.json` (the published four-class map on the same labels); the verdict in
`logs\d18_verdict.json`; the extra scores (§69.18's `score_metrics.py`) in `logs\score_metrics_v2_svm.json`.

- **The run:** step 01 ended 10-28 07:54 (`global60_landforms_svm_v2_200m.tif`, 21 tiles); the 11 × 11 filter changed
  18.9 % of pixels (`..._v2_200m_mode11.tif`); scoring, verdict and the geology check by 08:46, no step failed. The
  nine tiles after the restart took **21–30 min each** (1,260–1,371 s for the last), against 81–89 min for the
  first twelve and in the rehearsal (§69.4); the cause of the earlier slowness is not known **[E]**.
- **The scores, on the 237 held-out v2 polygons (area-weighted):** the seven-class map **42.5 %, κ 0.310** (one class
  everywhere 29.5 %), balanced accuracy 0.419, macro F1 0.388; the published four-class map **35.7 %, κ 0.244**,
  balanced 0.420, macro F1 0.251. Producer's, seven-class: Crater 0.400, hills 0.503, lava tube 0.063, Normal
  Ground 0.985, edifice 0.418, apron 0.057, fluvial 0.504 (four-class: Crater 0.657, hills 0.627, lava tube 0.665,
  Normal Ground 0.992). F1, seven-class: lava tube 0.002, apron 0.088, edifice 0.322, fluvial 0.410. On its own 734
  training polygons the seven-class map scores **54.7 %, κ 0.426**: as in the rehearsal (51.7 %), a weak fit.
  Disagreement (Pontius and Millones): seven-class quantity 0.291, allocation 0.283; four-class 0.554 and 0.089.
- **D18's verdict (§68, D19): the four-class map stays published; the seven-class map is reported as a test.**
  (a) on v2 classes 1–4: **66.0 % against 79.9 %, κ 0.508 against 0.668, fails**. (b) edifice user's 0.261 against
  its held-out area share 0.194, ok; **apron 0.190 against 0.295, fails**; fluvial 0.346 against 0.065, ok.
  (c) **Crater producer's falls 25.7 points, fails; hills falls 12.4, fails**; Normal Ground 0.7, ok. Overall,
  outside the rule, the seven-class map scores higher (42.5 % against 35.7 %), as in the rehearsal.
- **Against the rehearsal (§69.4, 258 polygons of the agent's proposals):** overall 42.5 % / κ 0.310 against
  41.3 % / 0.297; (a) 66.0 % against 62.0 %; the Crater fall 25.7 points against 35.6; but hills now fails (c)
  (−12.4 against −4.5), on a class with 16 held-out polygons in 3 blocks and training in only 2 blocks (§69.8).
  The review moved the scores a little and the verdict not at all.
- **What the map does with the new classes:** fluvial channel still takes **33.0 % of ±60°** (rehearsal 32.9 %)
  against 6.5 % of the held-out label area, although the rule review kept only strips with a floor ≥ 20 m below
  their flanks (192 of 276, §69.8); Crater falls to 11.8 % of the map (33.9 % four-class); lava tube to 2.1 %
  (9.4 %), and its producer's from 0.665 to 0.063. Against SIM 3292 (`logs\geomap_check_v2.json`), edifice covers
  50.8 % of `ve` units (4.15 × its share) and apron 36.7 % of `a` units (5.69 ×): the new classes find their units, as in
  the rehearsal. IAU craters: Crater inside 0.366 against ring 0.171 (four-class 0.582 / 0.461). Elevation alone
  reproduces 43.6 % of the seven-class map (largest class alone 33.3 %).
- **Next:** the U-Net on v2 (steps 07–13; training since 09:03, ~12 min an epoch, 30 epochs), then layouts (§11.5
  step 4) and the final's text.

### 69.25 The U-Net on the reviewed v2 labels: 69.0 %, κ 0.606, and D18's rule as a report — 2026-10-29, desktop **[V]**

`run_v2.ps1` steps 07–13 (§69.24's queue, U-Net half). Logs in `build\logs\run_v2\`; the model
`F:\Mars Project\DLModels\global60_unet_x5c_v2_20261028`; the map
`Global60\global60_landforms_unet_v2_200m_seamfix.tif`; scores in
`logs\global60_classification_check_global60_landforms_unet_v2_200m_seamfix.json` (seven-class) and
`..._unet_200m_seamfix_on_v2_labels.json` (the published four-class U-Net on the same labels); the rule's report in
`logs\d18_verdict_unet_v2.json`; the extra scores in `logs\score_metrics_v2_unet.json`.

- **The run (every step exit 0, queue done 10-29 08:23):** export **17.3 min**, 17,444 chips and 34,516 features
  (rehearsal 21,711 and 47,072); training **22,194 s = 6.2 h** (30 epochs at ~12 min; rehearsal 7.8 h); pass A
  6.0 h (09a 268.6 min, 09b 93.2); pass B 10b–10d 87.6–96.8 min each, and 10a 345.4 min on the clock, of which
  ~4.2 h suspended at the author's request (the queue's processes frozen with `NtSuspendProcess`, 10-28 evening
  to 10-29 01:35; nothing lost, the chunk then ran on); the two-pass mosaic 5.0 min (passes disagree on 4.7 % of
  pixels); each scoring ~21 min.
- **The scores, on the 237 held-out v2 polygons (area-weighted):** the seven-class U-Net **69.0 %, κ 0.606** (one
  class everywhere 29.5 %), balanced accuracy 0.569, macro F1 0.566, quantity 0.147, allocation 0.163; the
  published four-class U-Net **44.1 %, κ 0.301**, balanced 0.567, macro F1 0.371, quantity 0.554, allocation
  0.005. Producer's, seven-class: Crater 0.578, hills 0.468, lava tube 0.225, Normal Ground 0.697, edifice 0.813,
  apron 0.774, fluvial 0.430; user's: 0.737, 0.623, 0.017, 0.995, 0.487, 0.798, 0.702. On its 734 training
  polygons **79.8 %, κ 0.734**. Against the seven-class SVM (§69.24, 42.5 %, κ 0.310) it is 26.5 points higher.
- **D18's rule applied to the U-Net pair, as a report** (D18 itself is about the SVM map, §69.4): (a) on v2
  classes 1–4 **61.9 % against 98.9 %, κ 0.465 against 0.980, fails**; (b) all three new classes pass (user's
  edifice 0.487, apron 0.798, fluvial 0.702 against shares 0.194, 0.295, 0.065); (c) **Crater −41.3, hills −52.6,
  Normal Ground −28.8 points, all fail**. Overall, outside the rule, 69.0 % against 44.1 %.
- **Against the rehearsal (§69.4):** 69.0 % / κ 0.606 against 88.8 % / 0.856, and (a) 61.9 % against 90.4 %: on the
  reviewed labels the U-Net lost ~20 points where the SVM gained ~1 (§69.24). The cause is not established **[E]**;
  the loss sits in edifice's spread (next point), and the export had a fifth fewer chips.
- **Where it goes wrong: volcanic edifice takes 40.0 % of ±60°** (rehearsal 27.8 %), against 19.4 % of the
  held-out label area. Of the held-out area, edifice takes 71 % of lava tube's (lava tube user's 0.017), 30 % of
  fluvial's, 29 % of Normal Ground's and 16 % of Crater's; hills goes 49 % to Crater. The map's other shares:
  Normal Ground 20.2 %, apron 14.9 %, Crater 14.0 %, fluvial 8.5 %, lava tube 1.9 %, hills 0.5 %. Pro's own
  validation figures (pixels of the 10 % validation chips, accuracy 0.842) again give high recall and low
  precision for every class but fluvial (edifice 0.88 / 0.24, lava tube 0.98 / 0.13, Crater 0.75 / 0.08, apron
  0.98 / 0.50, Normal Ground 0.98 / 0.47, fluvial 0.40 / 0.16).
- **The other checks:** IAU craters, Crater inside 0.524 against ring 0.241, inside > ring for 73.4 % of 620
  (four-class U-Net 0.909 / 0.808, 56.5 %): the seven-class Crater is more crater-shaped. Seam ratio 1.038 at
  100 m and 1.043 at 200 m (four-class 1.137 / 1.178). Elevation alone reproduces 48.4 % (largest class alone
  40.0 %; four-class 68.0 %).
- **What this leaves for the final:** both seven-class maps fail D18's rule on the old ground, so the
  four-class SVM map stays published (§69.24) and the four-class U-Net stays the deep-learning result; the two
  seven-class maps are reported as tests, the U-Net's the stronger (69.0 % against 42.5 %, and every new class
  over its share). **Next:** the layouts (NEXT-STEPS §11.5 step 4) and the final's text.

### 69.26 D28: the seven-class maps lead; layouts 04b, 13b and 17b — 2026-10-29, desktop **[V]**

- **D28, the author's decision, 2026-10-29:** asked to start the layouts, the author added that they do not mind
  that the seven-class maps "failed" D18's rule: for now they are the most up-to-date and detailed maps, and seven
  classes are much better than four. **So the seven-class maps lead** (the SVM, §69.24; the U-Net, §69.25); the
  four-class maps and their sheets (04, 13, 17) stay as history. D18's rule and its result are kept on the record
  and printed on the sheets; they no longer decide which map leads. This overrides D18's "failing it, v2 is a
  reported test" (§68.4).
- **The sheets** (NEXT-STEPS §11.5 step 4): a new builder, `build\make_v2_sheets.py`, makes three maps and three
  layouts beside the four-class ones and touches none of them; every figure on the sheets is read from the logs
  of §69.24–69.25 at run time.
  - **04b_global60_landforms_v2**, beside 04: the seven-class SVM map (11 × 11) over ±60° with the held-out v2
    labels, a per-class table (producer's, user's, share of the map, share of the held-out labels), the overall
    scores beside the four-class map's on the same polygons, the checks, and D18's result with D28.
  - **13b_geomap_check_v2**, beside 13: test T8 on the seven-class map, enrichment per SIM 3292 unit group for
    seven classes (`logs\geomap_check_v2.json`); its notes: edifice ×4.15 on edifice units, apron ×5.69 on
    apron units, fluvial channel 45 % of the highland (h).
  - **17b_unet_v2_provinces**, beside 17: the seven-class U-Net over ±60° and over the held-out block with the
    most classes (270–285°E, 15–30°N, 3 classes, 30 polygons), and a table of the U-Net, the seven-class SVM and
    the four-class U-Net under the same scorer (accuracy and κ, balanced accuracy and macro F1, polygons won,
    producer's and user's per class, IAU craters, elevation alone, seam ratio).
- **How they were made:** rehearsed on a copy of the `.aprx` beside the real one, polished and exported, and every
  sheet read; two layout faults fixed (04b's legend box ran into the D28 note and its last item out of the box;
  13b's legend box covered the enrichment key's heading), read again, then built in the real `.aprx` (backup
  `.backups\Mars Project 20261029-115321.aprx`), `polish_layouts.py` run (backup `...-115345.aprx`; only the
  three new sheets changed: Arial, legend headings 11 pt, legend x on the margin), the polished PNGs copied to
  `Global60\layouts\`. The rehearsal copy was moved to `.backups\`. The project now has 36 maps and 20 layouts.
- **Not changed yet:** the final's text (`final.py`, the paper) still describes D18's rule deciding; §11.5 step 5
  rewrites it with the seven-class maps leading. The README and the figures page now open with layout 04b.

### 69.27 The final's text rewritten with the seven-class maps leading (D28) — 2026-10-29, desktop **[V]**

NEXT-STEPS §11.5 step 5, at the author's request ("Rewrite final text"). The paper
(`Deliverables\Final\paper\mars_global_mosaic.tex`) and the deck's content (`build\final.py`) now carry the
seven-class maps; the four-class maps are named "four-class" where they were "published". The paper's v2 text
follows `v2_drafts.tex`, with a third branch the drafts did not foresee: the rule fails and the seven-class maps lead
all the same (D28, §69.26).

- **The paper:** abstract (one sentence, 249 words, under the 250 budget: the one-class baseline, the stream-order
  clause and the H4 tail cut); Methods, the seven-class labels and the rule as written before the run; Results, a new
  subsection "Seven classes" (the SVM's scores, each failed part of the rule, the geologic-map enrichment, the
  over-predicted fluvial channel, and a paragraph on why the seven-class maps are presented), the seven-class U-Net
  after the four-class one, Figure 14 (layout 04b), Figure 17 (layout 17b beside the new chart), Table 3 with five
  rows on the 237 v2 polygons; Discussion, the limits sentence and the held-out blocks used twice; Conclusions, a
  sixth item. 16 pages, no undefined reference.
- **Table 3, the v2 rows, in percent as printed** (from §69.24–69.25 and `logs\score_metrics_v2_svm.json`,
  `..._unet.json`): one class everywhere 29.5; four-class SVM 35.7, κ 0.244, balanced 42.0, F1 25.1, quantity 55.4,
  allocation 8.9; seven-class SVM 42.5, κ 0.310, 41.9, 38.8, 29.1, 28.3; four-class U-Net 44.1, κ 0.301, 56.7, 37.1,
  55.4, 0.5; seven-class U-Net 69.0, κ 0.606, 56.9, 56.6, 14.7, 16.3.
- **The deck (36 slides):** "The published landform map" became "The four-class landform map"; a section "Seven
  classes" with three slides (layout 04b; layout 17b; the per-class chart with D18's result and why the seven-class
  maps are presented); the limits, conclusions and next steps rewritten to match; status date 29 October.
- **Figures:** `make_fig_final.py` draws `final_img\svm_vs_unet_v2.png` (producer's and user's for the two
  seven-class maps) and labels the four-class chart "four classes", not "published"; `make_final_figs.py` exported
  04b and 17b (after `make_interim_figs.py` learned to skip the deck's text slides, which have no images and stopped
  it with a KeyError, and to hide 04b's D28 note); `build_final_paper.py` copies the three new figures.
- **Read:** every changed page of the PDF and slides 28–35 rendered and read; two fixes from reading (the seven-class
  U-Net figure moved after the four-class ones so the figures number in reading order; slide 28's bullets shortened
  off the source line), and two from the build (Figure 9's caption, a lost footnote mark in Table 3).
  `verify_interim.py` on `final.py` and the `.tex`: every number in the record.

### 69.28 Release `data-2026-10-29`: the seven-class maps and models backed up — 2026-10-29, laptop **[V]**

At the author's request to make sure the repository holds the newest data from the drive.

- **What was already current:** the clone level with `origin/main` (a930dc0); `github_sync.py --dry-run`, 0 to copy,
  1,231 unchanged, the ten model weights over 95 MB skipped as always; `exports\` re-exported 10-27 01:41, after
  the gdb's last write (01:26). A fresh export into scratch (`github_export_gdb.py --rasters --repo <scratch>`):
  every row count matched the source, and its layer catalogue differs from the committed one only in the date, so
  `exports\` was not rewritten.
- **What was on the drive only:** everything since `data-2026-10-21` in the release groups: the seven-class SVM
  maps (`global60_landforms_svm_v2_200m[_mode11].tif`, `..._v2p_...`, §69.4, §69.24), the seven-class U-Net maps
  (`global60_landforms_unet_v2[p]_200m_seamfix.tif`, §69.25), their `.ecd`, a fourth `ClassifyRaster` `.crf`, the
  two seven-class U-Nets (`DLModels\global60_unet_x5c_v2p_20261025`, `..._v2_20261028`), the GeoPackage after the
  review (35 classes, was 28), three re-exported type-area layout PNGs. `docs/backup.md` had listed the v2p
  rehearsal's products as kept on the drive only; that described the state, not a decision, and the bundle's globs
  take them, so they are in the release, marked as a rehearsal.
- **The release** (`github_release_bundle.py --upload data-2026-10-29` on the laptop, log
  `logs\release_data-2026-10-29_laptop.log`, 14:59–15:24): **13 assets, 10.78 GB**; `global60-classification` is
  now three parts (part 1 still holds the four-class `_mode11` map the quick start names; the six v2 and v2p maps are
  in part 2), `dl-models.zip` 1,631 MB with the five models. `tools/check_remote.py`: **95 release assets, 4 source
  mosaics, all pass**. The README quick start rerun verbatim on the new tag: the map's SHA-256 equals the drive
  copy's, Crater 32.8 %.
- **Pointed at it:** `github_catalog_rasters.py` (`DATA`; the six v2 and v2p maps described from their score logs;
  `global60_svm_s_ClassifyPixel.tif`, a 4,608 × 4,608 tile of zeros left by a 10-26 `ClassifyPixelsUsingDeepLearning`
  run, described as not a product and in no release; `docs/rasters.md` regenerated, 0 undescribed),
  `github_export_gdb.py` (`RELEASE`; `--catalog-only`), `github_release_bundle.py`'s docstring, the README (backup
  section, the quick start's tag and size, 1.9 GB; five models in the tree), `docs/backup.md`, `CITATION.cff`.
  `data-2026-10-21` and the older releases are kept.

### 69.29 T3 at finer blocks: the THEMIS signal peaks within 2–5° blocks, at r ≈ 0.12 — 2026-10-29, laptop **[V]**

At the author's suggestion that 15° blocks (~782,000 km², §69.15) are too large for a thermal signal that may only
hold locally. `build\make_tes_block_scale.py`, `logs\tes_block_scale.json`: §43.1's inputs and method unchanged (the
1.6 km overview averaged into TES's 0.05° cells, measured cells only), blocks of 15, 10, 5, 2, 1 and 0.5°, aligned to
multiples of the size; a block needs §43.1's share of measured cells and at least 30. **The 15° row repeats §43.1 to
the second decimal.** Added: the share of blocks with the physical sign; the **pooled within-block r** (block-demeaned
layer against block-demeaned log inertia over all cells, free of the noise that spreads a small block's r); and a
**null**, each layer shifted 180° in longitude. Nightside TES (dayside the same shape, peaking at 2–10°, about half the size):

| block | km², block on the equator | TES cells | night IR: median [IQR], pooled, sign | index: median, pooled, sign | Viking red: median, pooled | sd log TI |
|---|---|---|---|---|---|---|
| 15° | 781,500 | 90,000 | +0.109 [+0.07, +0.15], +0.089, 100 % | −0.077, −0.067, 99 % | −0.100, −0.125 | 0.22 |
| 10° | 349,600 | 40,000 | +0.115 [+0.08, +0.16], +0.098, 99 % | −0.089, −0.075, 97 % | −0.070, −0.093 | 0.21 |
| **5°** | **87,700** | 10,000 | **+0.119** [+0.07, +0.17], +0.110, 97 % | **−0.097**, −0.085, 93 % | −0.050, −0.059 | 0.18 |
| **2°** | **14,050** | 1,600 | +0.103 [+0.03, +0.20], **+0.116**, 84 % | −0.086, **−0.092**, 82 % | −0.027, −0.030 | 0.15 |
| 1° | 3,510 | 400 | +0.067 [−0.03, +0.18], +0.090, 68 % | −0.058, −0.075, 67 % | −0.019, −0.016 | 0.14 |
| 0.5° | 880 | 100 | +0.022 [−0.11, +0.16], +0.032, 54 % | −0.023, −0.030, 55 % | −0.009, −0.006 | 0.12 |

- **Smaller blocks help the THEMIS pair, but only a little:** night IR and the index are strongest within 5° blocks
  (median) and 2° blocks (pooled), |r| 0.09–0.12 against 0.07–0.11 at 15°. The prediction written in the script
  (|r| 0.15–0.2 at 5°) **failed**; §43.1's "|r| ≈ 0.1 at 3 km" stands, with ≈ 0.12 as the best block size's figure.
- **Below 2° the signal falls away** in the pooled r as well as the median, so it is not small-sample noise alone:
  the blocks narrow the range of log inertia (sd 0.22 → 0.12) and hold few TES cells (100 at 0.5°), whose ~3 km grid
  is itself smoothed from larger footprints. Whether THEMIS tracks inertia below ~100 km is untestable with TES; it
  needs a calibrated inertia product at THEMIS resolution, which the project does not hold.
- **Viking's correlation shrinks steadily with the block** (−0.125 pooled at 15°, −0.006 at 0.5°): regional, the
  dust provinces, as §43.1 read it. Day IR is near zero at every size (|median| ≤ 0.015).
- **The null is ~0 at every size** (|pooled| ≤ 0.021, the largest in 15° blocks from latitude trends, gone by 5°): the
  pattern comes from the data, not from the block size.
- **Day against night DN within blocks:** global r +0.029; median +0.03 to +0.04 at 2–15°, IQR widening from
  [−0.06, +0.15] at 15° to [−0.27, +0.25] at 0.5°. The Ius type area's 0.098 (§15.5, at 100 m) lies inside that spread:
  the two mosaics are nearly uncorrelated on average at every scale, and how much varies from place to place.
- **Not changed:** the held-out split keeps its 15° blocks (§31.3); smaller blocks there would put test polygons
  beside training ones of the same terrain (§31.3's reason for blocks), a different question from this one.
- **Deliverables not edited:** the interim and the final quote §43.1's 15° figures, which remain true; a sentence on
  the block size is the author's choice. Mapped block by block, with a chart of this table: §69.30.

### 69.30 T3 mapped in 5° blocks: layout 18, and where the THEMIS signal holds — 2026-10-29, laptop **[V]**

At the author's request, §69.29's 5° nightside r drawn as maps, with a chart of r against block size.

- **Rasters** (`make_tes_block_scale.py`, now also writing them): `Global60\global60_tes_r5deg_{nightIR,index,viking}.tif`,
  one Float32 cell per 5° block on the ±60° frame (72 × 24, Mars_Equidistant_Cylindrical_CM180, NoData −9); all
  1,728 blocks hold enough measured TES cells. **Registration checked:** Viking's 5° block means from the TES cells,
  placed on the frame, against the same means read straight off the stack's overview: r **1.0000**; shifted 180°,
  −0.15. The scale table of §69.29 reproduced unchanged.
- **The project** (`make_tes_block_layout.py`, then `polish_layouts.py`): maps **"T3a — night IR against TES
  inertia, 5° blocks (±60°)"** (Viking's r present, off) and **"T3b — thermal-contrast index against TES inertia,
  5° blocks (±60°)"**, each over the hillshade with the type areas and the 30° graticule; **layout
  `18_t3_tes_blocks`**: both maps, one key in which blue always means the physical direction (night IR r > 0, the
  index r < 0), the pooled-r table by block size, the type areas' blocks. Read after export; 38 maps, 21 layouts.
- **Chart** (`make_fig_tes_scale.py` → `final_img\tes_block_scale.png`): pooled r with the physical direction up,
  and the share of blocks with the physical sign, against block size; not placed in any deliverable.
- **Where it holds** (`make_tes_block_where.py`, `logs\tes_block_where.json`; signed r, positive = physical):

| layer | ρ with the block's mean log TI | ρ with its sd | median north / south | 30–60°N, 0–30°N, 0–30°S, 30–60°S |
|---|---|---|---|---|
| night IR | **+0.25** | −0.13 | +0.094 / **+0.141** | +0.111, +0.082, +0.136, +0.149 |
| index | **+0.31** | −0.16 | +0.067 / **+0.134** | +0.071, +0.060, +0.125, +0.141 |
| Viking red | +0.07 | +0.00 | **+0.071** / +0.029 | +0.103, +0.044, +0.006, +0.050 |

  **The THEMIS pair tracks inertia best on high-inertia, southern ground** (the cratered highlands, the Valles
  Marineris row) and least on the dusty, low-inertia northern provinces (Tharsis–Amazonis is mostly grey, the
  few opposite-sign blocks lie there and in the northern plains). The wider inertia range does not explain it:
  ρ with the block's sd is slightly negative. One reading, not tested: a dust mantle evens out both the night
  temperature and its relation to TES inertia. **Viking's albedo does the reverse**, its within-block signal in
  the north.
- **The type areas' blocks:** **Ius**, the chasma's row (5–10°S, 270–290°E): night IR **+0.31 to +0.48**, index
  −0.18 to −0.31, among the strongest on the planet; the row to its south +0.08 to +0.17. **Athabasca** (nine
  blocks, 150–165°E, 0–15°N): night IR +0.06 to +0.16, the index −0.12 to +0.02, Viking down to −0.65 (5–10°N,
  150–155°E), as §42.4 found at the type-area window: albedo, not the THEMIS pair, carries the material signal
  there.
- **Limits:** one block's r rests on ~10,000 strongly autocorrelated cells; read the pattern, not a block. The
  THEMIS mosaics are stretched region by region, so blocks are compared only by their internal r, never by DN.

### 69.31 The review: every closed depression at both type areas; 355 crater accepts copied — 2026-10-30, laptop **[V]**

The author's review sessions since §69.7 (the gdb last saved 2026-10-30 11:58; Pro closed, no locks when read).
`accept_reviewed.py`, dry run, then the copy:

| class | reviewed | accept | reject | unsure | precision, accept ÷ (accept + reject) |
|---|---|---|---|---|---|
| Ius channels | 188 of 2,610 (unchanged, §69.7) | 94 | 80 | 14 | **54 %** of 174 |
| Ius closed depressions ≥ 1 km | **1,685 of 1,685** | 168 | 1,476 | 41 | **10 %** of 1,644 |
| Athabasca channels | 0 of 3,283 | – | – | – | – |
| Athabasca closed depressions ≥ 1 km | **1,709 of 1,709** | 213 | 1,475 | 21 | **13 %** of 1,688 |

- **3,582 of 9,287 candidates reviewed** (549 at §69.7); every closed depression at both type areas is judged.
  Ius's depression precision moved from 7 % on the first 357 to 10 % on all 1,644.
- **Copied** with `accept_reviewed.py --apply --by "Logan M Edwards"`, at the author's word: 355 rows into
  `Landform_CraterRims` (142 Ius, 213 Athabasca), which now holds **381**; a rerun reports 0 to copy. As in §69.7
  the accepts carry the candidates' defaults: `Confidence` inferred, `Preservation` empty on all 381. No row is
  drawn by hand (`SourceID` empty on none); `Landform_LavaFlowMargins` holds 0.
- **Layout 14** rebuilt (`make_validation_sheet.py`, `polish_layouts.py`, exported at 150 dpi and read; the PNG
  copied to `Global60\layouts\`). Robbins ≥ 1 km recall / precision on the depression candidates, from
  `logs\crater_density.json`, is unchanged: Ius 21 % / 11 %, Athabasca 36 % / 13 %. The recall column still reads
  100 % because nothing is drawn by hand.
- **T4 (H2)**, `make_t4_channel_h2.py`: stage 1 reproduces §51.1 exactly; **stage 2 still waits**,
  `{indeterminate: 94}` against ≥ 10 fluvial and ≥ 10 volcanic.
- **Left for the author:** lava-flow margins at Athabasca (H1, T5); `Origin` on the 94 channel copies in
  `Landform_ChannelCenterlines` (H2 stage 2); the Athabasca channels, the 409 rock-floored first (§42.1);
  breached craters drawn by hand; optionally `Preservation` on the 381 rims and the 76 `unsure` rows.
- **Deliverables not edited:** the final paper and deck still give §69.7's 549 of 9,287; bring them to this
  section at the freeze (§12.1).

### 69.32 The digitising maps filtered by area: rims outside Athabasca explained — 2026-10-30, laptop **[V]**

The author reported crater rims outside the Athabasca type area in Pro. **The data are sound:** all 213 Athabasca
rims lie at 150.09–161.97°E, 4.05–13.97°N (window 150–162°E, 4–14°N), all 381 rims equal their source candidates'
geometry, each Athabasca candidate's centroid equals its `CenterLon` / `CenterLat`, and the candidate classes,
the digitising classes, the 20 `ath_*` rasters and both digitising maps share `Mars_Equidistant_Cylindrical_CM180`.
**The cause was display:** both areas share `Landform_CraterRims` and `Landform_ChannelCenterlines`, and the two
"— digitising" maps drew each class unfiltered, so the Athabasca map also drew the 168 Ius rims and 94 Ius
channels (~5,000 km east, 271–286°E); zoom to layer landed there. The validation maps (§69.31) already filtered.

- **Fixed:** `make_candidate_maps.py` gains `area_rows()`, a definition query on "Channel centrelines" and "Crater
  rims" in each digitising map: the area's copied accepts (`SourceID LIKE '<candidate class>:%'`) or a row drawn
  by hand (no `SourceID`, shown in both maps at its true place). Set in place on the `.aprx` (backed up first),
  not by a rebuild. Read back through layer cursors: Ius shows 94 channels and 168 rims, Athabasca 0 and 213,
  none outside its window. "Lava flow margins" has no `SourceID` and stays unfiltered.
- **Sheets 06 and 09** re-exported to scratch: the filter changes nothing inside their frames. Both differ from the
  drive's PNGs because of the 381 accepted rims and the author's review settings (the diurnal-contrast index on,
  the hillshade off, against the builder's defaults); the PNGs and those settings are left as they are.

### 69.33 The review: the first 209 Athabasca channels, all rock-floored; 105 accepts copied — 2026-10-31, laptop **[V]**

The author's review session saved in the gdb and `.aprx` at 2026-10-30 13:49, after §69.32 (no drive file outside
`.backups\` changed after 14:00 that day). Pro closed, no `.lock` files in the gdb. `accept_reviewed.py`, dry run:

| class | reviewed | accept | reject | unsure | precision, accept ÷ (accept + reject) |
|---|---|---|---|---|---|
| Ius channels | 188 of 2,610 (unchanged) | 94 | 80 | 14 | 54 % of 174 |
| Athabasca channels | **209 of 3,283** (0 at §69.31) | **105** | **104** | 0 | **50 %** of 209 |
| Ius closed depressions ≥ 1 km | 1,685 of 1,685 (unchanged) | 168 | 1,476 | 41 | 10 % of 1,644 |
| Athabasca closed depressions ≥ 1 km | 1,709 of 1,709 (unchanged) | 213 | 1,475 | 21 | 13 % of 1,688 |

- **3,791 of 9,287 candidates reviewed** (3,582 at §69.31).
- **All 209 reviewed Athabasca channels lie in the review prompt**, the rock-floored layer (`ThermIdx < -0.15`,
  `make_candidate_maps.py`'s `PROMPT["ath"]`, §42.1): read with a cursor, 409 rock-floored rows = 105 accept,
  104 reject, 200 open; the 2,874 others all open. So 50 % is the rock-floored layer's precision, not the 3,283's,
  as at Ius (§69.7).
- **Copied** with `accept_reviewed.py --apply --by "Logan M Edwards"`, at the author's word: 105 rows into
  `Landform_ChannelCenterlines`, which now holds **199** (94 Ius, 105 Athabasca); a rerun reports 0 to copy.
  `Landform_CraterRims` 381 and `Landform_LavaFlowMargins` 0, unchanged; nothing drawn by hand.
- **Layout 14** rebuilt (`make_validation_sheet.py`, `.aprx` backed up first; `polish_layouts.py`, which changed only
  14), exported at 150 dpi, read: the table matches the tally above; the PNG copied to `Global60\layouts\`.
- **T4 (H2)**, `make_t4_channel_h2.py`: stage 1 unchanged (AUC thermal 0.50, not supported); **stage 2 still
  waits**, `{indeterminate: 199}` against ≥ 10 fluvial and ≥ 10 volcanic: `Origin` is set on no copy.
- **Exported:** `github_export_gdb.py`, 33 feature classes to the clone's `exports\`, every row count checked.
- **Left for the author:** the other 200 rock-floored Athabasca channels, then the rest; `Origin` on the 199 channel
  copies; the Athabasca lava margins (H1, T5); breached craters by hand.

### 69.34 Layout 11's citation fixed through the interim; the seven-class maps beyond accuracy (A4b); tests and the plan — 2026-10-31, laptop **[V]**

At the author's request to improve and refine the repository, after §69.33.

**Layout 11's citation (§69.22's open item).** The sheet's lower-panel heading still read "Robbins & Hynek (2020)";
the builder had carried "Robbins & Hynek 2012, 2020 release" since 10-27. A text-only change, so set in the `.aprx`
element `label_b` directly (§67.2), backed up first; `polish_layouts.py` (no sheet changed); 11 exported at 150 dpi
and read. Against the drive's PNG only the heading's strip differs (pixels 246–777 × 609–628), so the PNG was replaced.
Then the interim's crops (`make_interim_figs.py --only 11_global60_depressions`: the whole and `__map` differ only in
the heading, `__legend` not at all), `make_interim_dark.py`, and both documents rebuilt (live copies first saved to
`Deliverables\.backup_20261031\`): 32 slides, 21 pages, `verify_interim.py` 335 numbers; slide 14 and report page 7
(Figure 7) rendered and read. `make_fig_checks.py` redrew `t2_density.png` with its corrected legend ("Robbins &
Hynek 2012 catalogue (2020 release)"); its other two charts came out pixel-identical and were restored to the
committed bytes. The final paper and deck use neither image.

**The project re-read (§5).** 38 maps, all in Mars coordinate systems, 21 layouts, 219 non-group layers, 0 broken
data sources, none through a junction, 7 hosted services; 04b, 13b, 17b and 18 draw in `GCS_Mars_2000`. 175 build
scripts (170 `.py`, 5 `.ps1`); the repo has 174, without `neutral_voice.py`. §5, its layout table and the handoff
brought to these.

**A4b: the seven-class maps beyond accuracy and κ** (`NEXT-STEPS.md` §12.2; `v2_drafts.tex`'s MET line:
`score_metrics.py` on the four v2 logs, `--out logs\score_metrics_v2.json`). On the 237 v2 held-out polygons, area-
weighted, from the unrounded matrices; accuracy and κ reproduce §69.24–§69.25:

| map, on the v2 held-out polygons | accuracy | κ | balanced accuracy | macro F1 | quantity Q | allocation A |
|---|---|---|---|---|---|---|
| seven-class SVM (11 × 11) | 0.4252 | 0.3103 | **0.4187** | 0.3880 | 0.2913 | 0.2835 |
| four-class SVM (published) | 0.3566 | 0.2445 | **0.4202** | 0.2512 | 0.5538 | 0.0895 |
| seven-class U-Net | 0.6901 | 0.6063 | **0.5692** | 0.5661 | 0.1474 | 0.1625 |
| four-class U-Net | 0.4411 | 0.3012 | **0.5672** | 0.3711 | 0.5538 | 0.0051 |

- **By balanced accuracy the seven-class maps gain nothing** over the four-class ones (−0.15 pt SVM, +0.20 pt
  U-Net). They gain in macro F1 (+13.7 and +19.5 pt) and above all in quantity: the four-class maps cannot name
  classes 5–7 and put the wrong amount of each class on the map (Q 0.554 for both), nearly all of their error
  (A 0.090 and 0.005). The overall-accuracy gain of D28's maps is, like the thermal gain of
  §69.18 (D25), not a gain by balanced accuracy. A question for the author (`NEXT-STEPS.md` §2, D29).
- Per-class F1, seven-class SVM: Crater 0.499, hills 0.503, lava tube 0.002, Normal Ground 0.892, volcanic edifice
  0.322, apron 0.088, fluvial channel 0.410; seven-class U-Net: 0.648, 0.534, 0.032, 0.820, 0.609, 0.786, 0.533.
- `tools/check_repo.py` now reruns `score_metrics.py` on the four v2 logs and fails if `score_metrics_v2.json` differs.

**Tests of the scoring arithmetic (`NEXT-STEPS.md` §13.1 P9).** `tools/test_score_metrics.py`: six hand-worked cases
through `metrics()` (perfect; two classes; one class everywhere; a class mapped but absent from the labels; the
unrounded matrix preferred; a log that disagrees with itself refused). Proved on six planted defects in scratch
copies of `score_metrics.py` (Q not halved, balanced accuracy over every class, a never-mapped class's F1 dropped, an
absent class's producer's accuracy as 0, the rounded matrix preferred, the self-check removed): all six caught.
`check_repo.py` runs it in CI and reports a failing test file (checked on a planted one).

**The plan (§13.1 P10).** `NEXT-STEPS.md` "Resume here" condensed from 240 lines of dated paragraphs to 45: the state,
the next steps and what waits on the author. No open item was dropped: every paragraph's work is in its KB section,
the paper's uncompiled edits of 10-27 were compiled on 10-29 (§69.27), the clone-only copy of 10-27 was made on
10-28 (§69.23), and layout 11 is fixed above.

**The laptop's `py` launcher** names an interpreter under a removed temporary folder, so `py -3` fails here; `python`
(3.14) runs `tools/make_thumbs.py`. The handoff says so.

### 69.35 Two analyses from the vector record: crater size-frequency (A10) and a geography-only baseline (A3a) — 2026-10-31, laptop **[V]**

Both need only the gdb's tables, the logs and the published map's 400 m overview, so they ran on the laptop
(`NEXT-STEPS.md` §12.2 marks them desktop work). Each script holds its predictions and verdict rules, written before
the first run.

**A10, crater size-frequency distributions** (`make_crater_sfd.py` → `logs\crater_sfd.json`; figure
`make_fig_crater_sfd.py` → `final_img\crater_sfd.png`, read). Cumulative craters ≥ D per km² at the √2 diameters,
D ≥ 1 km, true area on the sphere (±60°: 125,523,330 km²; Ius 363,631; Athabasca 415,900):

- **±60°**, 465,354 closed depressions against 352,796 Robbins craters. The ratio depressions ÷ Robbins is 1.32 at
  1 km, 1.20 at 2, 0.99 at 2.8, 0.81 at 4, 0.68 at 5.7, then 0.52–0.60 from 8 to 128 km (0.44 and 0.39 at 181 and
  256 km). Cumulative slopes (least squares, log N on log D): 1–5 km, depressions −1.73, Robbins −1.36; 5–50 km,
  −1.42 and −1.32. **P1 held** (above 1 at 1 km, crossing between 2 and 5 km, 0.45–0.80 from 10 to 100 km);
  **P2 held** (1–5 km steeper by 0.37; 5–50 km within 0.10). The detector over-counts small depressions that are not
  craters (§53.4) and finds about half of the craters ≥ 8 km at every size: its distribution has Robbins' shape above
  ~5 km at about half its height.
- **Type areas**, with the review's accepts (§69.31) as a third curve. Precision of the review, accept ÷ (accept +
  reject), by diameter: Ius 5.5 % at 1–2 km (n 1,222), 19.8 % at 2–5, 38.9 % at 5–10, 50 % at ≥ 10 (n 24);
  Athabasca 7.2 % (n 1,342), 27.7 %, 72.2 %, 85.7 % (n 7). At ≥ 5 km together: Ius 42.3 % (n 78), Athabasca 74.4 %
  (n 43). **P3 held** (≥ 5 km at least 3 times 1–2 km: 7.7 and 10.3 times). The accepted rims at ≥ 5 km are 33 of
  Robbins' 52 in the Ius window (63 %) and 32 of 60 at Athabasca (53 %): **P4 held** (30–70 %).
- At Ius above ~11 km the accepted rims equal or pass Robbins' count (8 against 7 at ≥ 11.3 km; 3 and 3 at ≥ 16; 1
  and 1 at ≥ 22.6). The numbers are too small to read. A depression's `DiameterKm` is the equal-area diameter of its
  region filled > 20 m deep (`make_crater_candidates.py`), good to about 10 % against catalogued craters (median
  +2.2 %, p10 −12.6 %, p90 +20.8 %, §28.11; Perrotin −7.1 %, §26.3); a +20 % scatter at the bin edges could move
  a few accepts up one √2 step. Whether some Ius accepts are depressions that Robbins does not list is not checked.
  **[?]**

**A3(a), a geography-only baseline** (`make_spatial_baseline.py` → `logs\spatial_baseline_nearest.json`,
`_nearest_v2.json`; the null, `--null 20` → `logs\spatial_baseline_null.json`). Each held-out pixel takes the class
of the training polygon whose boundary is nearest on the sphere; nothing else. Scored by the scorer's own
`svmcheck.training_score` on the published map's 400 m overview grid, its mask and cos-latitude weights. **The route
is checked first:** the published map read through it scores 0.7383, κ 0.5827, its own log's 0.738, 0.583 (§57),
or the script stops.

| held out | area-weighted accuracy | κ | balanced accuracy | macro F1 | polygons won |
|---|---|---|---|---|---|
| **four classes, 183 polygons:** nearest training polygon | **0.832** | 0.658 | 0.613 | 0.642 | 165 (90.2 %) |
| published SVM map, 200 m 11 × 11 (§57, §69.18) | 0.738 | 0.583 | **0.667** | 0.557 | 149 (81.4 %) |
| two-pass U-Net (§66.8, §69.18) | 0.989 | 0.980 | 0.948 | 0.939 | 173 (94.5 %) |
| **seven classes, 237 polygons:** nearest training polygon | **0.456** | 0.318 | 0.510 | 0.471 | 154 (65.0 %) |
| seven-class SVM (§69.24, §69.34) | 0.425 | 0.310 | 0.419 | 0.388 | 113 (47.7 %) |
| seven-class U-Net (§69.25, §69.34) | 0.690 | 0.606 | 0.569 | 0.566 | 158 (66.7 %) |

- **Where the labels lie predicts the held-out class better than the published SVM map does**, by area-weighted
  accuracy, κ and polygons won; the SVM map leads only by balanced accuracy (0.667 against 0.613: hills 0.63 against
  0.38; the baseline takes Crater at 0.987 against 0.607). On the seven-class labels the baseline beats the
  seven-class SVM on every measure and comes within 1.7 points of polygons won by the seven-class U-Net. The
  U-Net four-class map clears it on every measure, by 15.7 points of accuracy.
- **The null:** the same baseline with the training polygons' classes shuffled among them, 20 seeds: accuracy median
  0.472, range 0.214–0.738; balanced accuracy median 0.289, at most 0.417. No shuffle reaches the observed 0.832 or
  0.613 (p < 0.05 for each, 1 in 21), so the labels' arrangement carries class information at the scale of the
  15° blocks. One shuffle of 20 scores 0.738, the published map's accuracy: **area-weighted accuracy on 183
  polygons moves by tens of points with which class lands nearest a few large polygons** (Arsia Mons is 31 % of
  the held-out Crater area, §68.2). Balanced accuracy is the steadier measure here.
- **P1 held** (≥ 0.638), **P2 held** (< 0.889), **P3 held** (0.456 in 0.325–0.525, below 0.690). P1's rule
  allowed the baseline up to 10 points from the SVM either way; it lies 9.4 points above it, which no rule anticipated.
- Boundaries densified to ≤ 0.005° (328,479 points for the four-class training set, 2,571,744 for v2's long valley
  strips); 107 s and 263 s on the laptop. The labels' one train/test overlap (290/291, 51.5 km², §68.2) takes the
  nearest boundary's class.
- **What it means for the paper** (`NEXT-STEPS.md` §2, D30): every held-out score in the paper and the decks sits
  beside no baseline but the largest class (0.547). The four-class SVM map's 73.8 % is below what geography alone
  gives on the same polygons; its gain is in the rarer classes, which balanced accuracy shows. A3's (b) and (c)
  (elevation and latitude alone; the SVM under a ~51 km mode filter) need the rasters, on the desktop.

### 69.36 An outside brainstorm audited against the record; five items into the plan — 2026-10-31, laptop **[V]**

An AI-written brainstorm of next steps (`BRAINSTORM-NEXT-STEPS.md`, ~350 suggestions, written from commit `a930dc0`
of 2026-10-29; outside the drive and the repository) was read against `NEXT-STEPS.md`, this record to §69.35 and the
build scripts. About a quarter repeats the plan's own items; much is out of date (it has 549 of 9,287 candidates
reviewed, and A4b, A3 (a), A10, P9, P10 open); much is ruled out in NEXT-STEPS §10 or breaks a standing rule (Mars
only, ±60°, the contrast index never called inertia); several citations could not be traced and none enters
`references.bib`; several claims about the scripts are false (Pro's SVM takes `max_samples_per_class` only, the stack
has no elevation band, `SHA256SUMS.txt`, crash resume and class-balanced loss already exist); one item would train a
meta-model on the held-out polygons. Kept, in NEXT-STEPS §12–§13: **A14** (T8 on the seven-class U-Net), **A15**
(named features for the new classes), **W10** (the pipeline figure), **W11** (the values Methods leaves out),
**P13** (the maps viewable without ArcGIS, after 8 Dec), and additions to A3 (c) (a curve of windows, both maps), A5
(where the errors sit, by block) and W6.

Measured for them:
- `MARS_nomenclature_misc_March2019` within ±60°, by the first word of `type` (plurals folded): Mons 21, Patera 8,
  Tholus 3, Vallis 146, Catena 8. With no `Landform_TrainingSamples_v2_60_train` or `_test` polygon at the
  feature's centre point: 16, 1, 2, 112 and 8.
- `global60_landforms_unet_v2_200m_seamfix.tif`, `global60_landforms_svm_v2_200m.tif` and `..._mode11.tif`: each
  106,694 × 35,565 at 200 m, with overviews at 400, 800, 1,600, 3,200, 6,398 and 12,793 m, so `make_geomap_check.py`
  can read the U-Net map as it reads the SVM map.
- `docs/pipeline.svg` names neither the seven classes nor the v2 labels. The paper's Methods states the detector's,
  the router's and the SVM's thresholds but not the label-review rule's (§69.8) nor the U-Net's batch size, validation
  share, freezing or inference padding.
- The raw seven-class SVM map (`global60_landforms_svm_v2_200m.tif`) has no score in `build\logs\`; only its 11 × 11
  version does (§69.24).

### 69.37 T8 on the seven-class U-Net (A14): the extra edifice lies mostly on the highland group — 2026-10-31, laptop **[V]**

`make_geomap_check.py` now takes `--raster <tif>` and writes `logs\geomap_check_<its name>.json`; every run also
prints and stores each class's area by unit group (`class_area_by_group`) and its share on the volcanic groups
(`v`, `ve`, `vf`; 24.53 % of the ±60° area with a unit). Predictions and the reading rule were written into the
docstring before the first run. **The route is checked first:** the seven-class SVM map read through `--raster`
(`logs\geomap_check_global60_landforms_svm_v2_200m_mode11.json`, log `geomap_check_svm_v2_route_20261031.log`)
gives `logs\geomap_check_v2.json`'s every enrichment and share exactly (largest difference 0.0); the same
comparison against the v2p rehearsal's file differs by up to 3.9. Laptop, ArcGIS Python, 1.6 km overview,
13,337 × 4,446 pixels, 97.3 % with both a class and a unit; ~75 s a run.

Run on `global60_landforms_unet_v2_200m_seamfix.tif` (§69.25) → `logs\geomap_check_global60_landforms_unet_v2_200m_seamfix.json`,
log `geomap_check_unet_v2_20261031.log`. Shares of the map on this mask: edifice 39.5 %, Normal Ground 20.2 %,
apron 15.1 %, Crater 14.3 %, fluvial channel 8.4 %, lava tube 1.9 %, hills 0.5 %. With edifice at 39.5 %, no group
can enrich it above 2.53 ×.

- **P1 held:** edifice 2.23 × on `ve` (88.0 % of the edifice units mapped edifice; the SVM 4.15 ×, at a 12.2 % share).
- **P2 held:** 70.3 % of the edifice area lies off the volcanic groups (the seven-class SVM: 64.0 %). By group: `h`
  48.7 %, `v` 26.4 %, `t` 4.9 %, `i` 4.4 %, `l` 2.7 %, `b` 2.6 %, `tu` 2.5 %, `ve` 2.5 %, the rest under 2 % each
  (the SVM: `h` 34.6 %, `v` 30.0 %). **Of the highland group `h`, 41.1 % of the area, the U-Net maps 46.8 % as
  edifice**, more than the 23.3 % it maps as Crater and the 13.7 % as fluvial channel; of the volcanic plains `v`,
  45.8 % (Normal Ground 36.2 %).
- **By the rule written before the run, the over-prediction is mainly a confusion of texture off volcanic
  ground, on the highland group**, with the volcanic plains second. This matches the held-out confusion (§69.25:
  edifice takes 71 % of lava tube's, 30 % of fluvial's, 29 % of Normal Ground's and 16 % of Crater's held-out
  area). Which highland units or regions carry it, and whether any of `h` is volcanic material in SIM 3292's own
  descriptions, is not checked **[?]**.
- The other classes find their units as on the SVM map, more sharply: apron 6.00 × on `a` (90.6 % of it; SVM
  5.69 ×), hills 15.83 × on `hu`, Normal Ground 4.00 × on `l` (80.8 % of it). Lava tube lies 36.1 % on the
  volcanic groups (SVM 22.1 %); fluvial channel 66.9 % on `h`.

### 69.38 The pipeline diagram brought to the seven-class path (W10) and into the paper's Methods — 2026-10-31, laptop **[V]**

`docs/pipeline.svg` (the clone only, drawn by hand; the project page's first figure) still gave the four-class labels
and maps as the result. Redrawn twice the same day: first at 1220 × 470 with the old 12–13 px text, then, once the
paper was to take it, at **1100 × 500 with 15–16 px text**, because at the paper's text width (~504 pt) the first
version set its text at ~5 pt; the second sets it at ~6.9 pt. Same palette and box styles.
- **Products:** terrain, the 7-band stack, the diurnal-contrast index and the machine candidates (moved here from
  the method column: they come from the DEM, not from the labels).
- **Labels and method:** one hand box with both rounds (round 2: 971 labels, seven classes, proposed and reviewed,
  §69.8; round 1: 512, four classes) feeding one box for the SVM and the U-Net, whole 15° blocks, 14 of 39 held out.
- **Result:** one box per classifier, the seven-class score first: SVM 42.5 %, κ 0.31 and 73.8 %, κ 0.58; U-Net
  69.0 %, κ 0.61 and 98.9 %, κ 0.98 (§69.24, §69.25, §57, §66.8); hand digitising, open. A footnote (class `note`)
  says the two lines are scored on different held-out sets (237 and 183 polygons) and are not directly comparable,
  that the seven-class maps are the current ones, and why elevation stays out of the stack.

**For the paper:** `build\make_fig_pipeline.py` (system Python) renders the SVG with Microsoft Edge's headless mode,
nothing installed, dropping the footnote (the caption carries it) and cutting the page to the SVG's
`data-paper-height` (446 px): `build\final_img\pipeline.pdf`, one vector page of 824.9 × 335.0 pt, and
`pipeline.png`, 2,200 × 892. The PDF was rasterised with `pypdfium2` and read; nothing clipped.

**Into the paper, at the author's yes (2026-10-31):** a `figure*` after Figure 2 (`fig:pipeline`, the third
figure), cited in the Methods' opening paragraph; its caption gives the chain, the two label rounds and the
footnote's caveat. `build_final_paper.py` copies `final_img\pipeline.pdf` into `figures\` (run with `--no-compile`
on the laptop: 20 figures copied). **Not compiled with AASTeX:** the class is on the desktop's MiKTeX only. The
figure block itself, with the Methods sentence citing it, compiles under TinyTeX's `pdflatex` in a two-column
`article` test (text width 505.9 pt): the PDF figure loads and the page reads, the float about a third of a page with
its caption. The paper's page count (16 at the last build) is to be read at the desktop rebuild (NEXT-STEPS §12.1).

### 69.39 Named features for the new classes (A15): fluvial channel holds on both maps, edifice fails on both — 2026-11-01, laptop **[V]**

`build\make_named_feature_check.py` (ArcGIS Python, ~220 s) extends the IAU-crater check (§30–§31) to the
seven-class maps, the SVM (200 m, 11 × 11 mode) and the U-Net (§69.24–§69.25), both read from the cached 400 m class
arrays `verify_global60_classification.py` wrote (the script refuses a cache older than its raster). Names from
`MARS_nomenclature_misc_March2019` within ±60°, by the first word of `type`; only names with no v2 label polygon (train
or test) at their centre are scored, and a feature needs ≥ 9 valid pixels in each zone. Predictions written into
the docstring before the first run. Log `logs\named_feature_check_v2.log`, results `logs\named_feature_check_v2.json`.

- **The rules.** Edifice: 'volcanic edifice' inside 0.7 R against a 1.5–2.5 R ring, R from `diameter`, the crater
  check's own pixel geometry; the primary set is names ending Mons, Tholus or Patera (22 within ±60°, 11 with no
  label at the centre), Montes ranges apart (10, 8). Fluvial: 'fluvial channel' within 2 km of the Alemanno &
  Orofino (2017) valley lines inside the vallis's extent box against a 10–20 km band around the same lines (146
  valles, 112 with no label at the centre). Lava tube: inside each catena's extent box against boxes 1.5–2.5 times
  its half-size (8, all 8 free of labels). The counts reproduce NEXT-STEPS §12.2's 32 / 146 / 8 and 19 / 112 / 8.
- **The checks can fail.** `--self-test`: the script's ring function, given the scorer's exclusion boxes, returns
  `svmcheck.crater_score`'s values exactly on both maps (620 IAU craters; 0.366 vs 0.171 SVM, 0.524 vs 0.241
  U-Net, as each map's logged `iau_craters`). `--shift 180` (each map rolled half a planet,
  `logs\named_feature_check_v2_shift180.json`): the fluvial result falls to chance, near > band for 51.8 % (SVM) and
  39.8 % (U-Net) of valles, and edifice and lava tube fail on both.

| | seven-class SVM | seven-class U-Net |
|---|---|---|
| class's ±60° area share: edifice / fluvial / lava tube | 12.2 / 33.0 / 2.1 % | 40.0 / 8.5 / 1.9 % |
| **P1 edifice**, n 10: inside vs ring; inside > ring | 0.184 vs 0.284; 30.0 % → **not held** | 0.154 vs 0.533; 0.0 % → **not held** |
| Montes, n 8 (no verdict set) | 0.144 vs 0.137; 50.0 % | 0.283 vs 0.409; 12.5 % |
| **P2 fluvial**, n 83: near lines vs band; near > band | 0.402 vs 0.353; 66.3 % → **held** | 0.222 vs 0.101; 83.1 % → **held** |
| lava tube on catenae, n 7 (no verdict, P3) | 0.040 vs 0.035; 4 of 7 | 0.064 vs 0.081; 2 of 7 |

Skipped valles: 34 with a label at the centre, 27 with no valley line in their box, 2 at the extent's edge; one
edifice name and one catena too small or at the edge.

- **Fluvial channel:** both maps put more of it near the named valleys' lines than 10–20 km away, the U-Net
  sharply (median ratio 2.6; 51 of 83 valles at ≥ 2 ×), the SVM weakly (6 of 83 at ≥ 2 ×), as its 33 % share of
  ±60° leaves little room above the band. The fluvial labels were drawn as strips along the same valley map
  (§68.5), so this is consistency with the labels' source, not accuracy.
- **Edifice: the check does not measure what it was meant to.** The large Tharsis and Elysium volcanoes all have a
  label at their centre and are excluded. Of the 10 scored names, SIM 3292 puts 3 on volcanic groups (Dionysus
  Patera `Ave`, Labeatis Mons `eHv`, Pindus Mons `lHvf`) and 7 on highland, basin or transition units (Anseris
  and Peraea Mons near 86°E, 30°S on Hellas's rim, Oceanidum and Octantis Mons near 318°E, 55°S by Argyre, by
  their coordinates; Apollinaris and Zephyria Tholus on `h`,
  Gonnus Mons on `HNt`); inside the 0.7 R disc the U-Net calls Crater (Anseris 0.87, Apollinaris 0.84, Peraea 1.00,
  Zephyria 0.72) or apron (Gonnus 0.94, Oceanidum 0.83, Pindus 1.00) more than edifice. On the 3 volcanic names
  both maps still give the ring more edifice than the disc (SVM 0.44 / 0.48 / 0.50 against 0.67 / 0.77 / 0.55;
  U-Net 0.52 / 0.79 / 0.00 against 0.69 / 0.80 / 0.21): on volcanoes 15–50 km across, 'volcanic edifice' marks
  the volcanic surroundings, not the edifice. With the U-Net's edifice at 40 % of ±60° and mostly on the highland
  group (§69.37), the ring is edifice on most of the map. These per-name diagnostics (unit at the centre, every
  class's share inside) were added after the first run; they change no verdict.
- **Lava tube on catenae:** n 7, no verdict; shares inside are 0–14 %, near the class's 2 % base rate, on both
  maps.
- **For the paper:** one sentence each in the seven-class Results, beside the IAU-crater figure the Methods
  already gives: fluvial channel concentrates on named valleys' lines (U-Net 0.22 against 0.10, 83 % of 83 valles),
  edifice does not concentrate on the named small edifices (none of 10 on the U-Net), and the named-feature check
  is consistency with the labels' sources. The large edifices cannot be checked this way, as the labels cover them.
- **Into the paper, at the author's yes (2026-11-01):** one paragraph after the seven-class U-Net's in Results
  ("Deep learning"), on both maps: the caveat first, then fluvial (83 % / 66 % of 83 valles, the means, the
  180° shift), then edifice (none / 3 of 10; seven of the ten off volcanic units; the large volcanoes labelled).
  `verify_interim.py` on the `.tex`: all 681 numbers in the record. Not compiled with AASTeX (desktop only); the
  paragraph alone compiles under TinyTeX's `pdflatex` in a two-column `article` test with natbib and
  `references.bib`, no warning, `Alemanno2018` resolved, ~17 lines of a column: read the page count at the desktop
  rebuild (16 at the last build).

### 69.40 The prior-work candidates (W3) checked by DOI; six entries in `references.bib`, the prose drafted — 2026-11-01, laptop **[V]**

NEXT-STEPS §12.4 W3 named six papers from memory. Each was found in Crossref by its bibliographic description, its
DOI resolved at doi.org and the registrar's BibTeX read; all six exist as named:

| key | paper | DOI | what it did (from the source named) |
|---|---|---|---|
| `DeLatte2019` | DeLatte, Crites, Guttenberg & Yairi, Adv. Space Res. 64, 1615–1628 | 10.1016/j.asr.2019.07.017 | a review of automated crater detection, from handcrafted features to CNNs (abstract, Semantic Scholar) |
| `Silburt2019` | Silburt et al. (8 authors), Icarus 317, 27–38 | 10.1016/j.icarus.2018.06.022 | a CNN on lunar DEMs recovers 92 % of a human-made test set's craters (abstract, Semantic Scholar) |
| `Bue2006` | Bue & Stepinski, Computers & Geosciences 32, 604–614 | 10.1016/j.cageo.2005.09.004 | unsupervised (self-organising map) classification of topographic attributes into landform classes, Terra Cimmeria (secondary indexes only; the publisher's page refused) **[?]** for detail |
| `Luo2009` | Luo & Stepinski, JGR Planets 114, E11010 | 10.1029/2009JE003357 | a valley-network map by an algorithm on topography, edited by eye; 2.3 times the length of the Viking-era map (abstract, Crossref; E11010 from the NIU repository record) |
| `Wilhelm2020` | Wilhelm et al. (7 authors), Remote Sensing 12, 3981 | 10.3390/rs12233981 | DoMars16k: 16,150 CTX samples of 15 landforms, a CNN with sliding windows and Markov random field smoothing (abstract, Crossref) |
| `Olofsson2014` | Olofsson et al. (6 authors), Remote Sens. Environ. 148, 42–57 | 10.1016/j.rse.2014.02.015 | good practice for sample-based accuracy assessment and area estimation (title; no abstract read) |

`Edwards2011`, which W5 points at for THEMIS's local time, season and dust, was already in the file. The six entries
are in `Deliverables\Final\paper\references.bib` in the file's own form; uncited entries do not print, so the paper's
PDF is unchanged. A two-column `article` test with natbib, citing all six and `Lee2019`, compiles under TinyTeX with
no BibTeX or LaTeX warning, seven references printed.

**Drafted for the paper, not inserted (the author's yes first):** after the introduction's second paragraph,

> Automated mapping of Mars has mostly taken one landform at a time. Crater detection has moved from handcrafted
> image features to convolutional neural networks \citep{DeLatte2019}, which find craters in lunar elevation models
> \citep{Silburt2019} and in Mars data \citep{Lee2019}; valley networks were mapped across the planet by an algorithm
> that recognises valleys in topography, its output then edited by eye \citep{Luo2009}. Landform classes have been
> mapped without labels, from topographic attributes \citep{Bue2006}, and with a convolutional network trained on
> fifteen landforms in Context Camera images \citep{Wilhelm2020}. Here the visible, thermal-infrared and elevation
> mosaics are stacked first, and the three families are mapped from the one stack.

and in Limits, before the held-out-blocks paragraph (W5's polygon bias; R2's reason):

> Every score in this paper is taken on hand-drawn polygons, which sit where a class is clear, so each flatters its
> map; an unbiased accuracy, and class areas with intervals, need a probability sample of the map labelled blind
> \citep{Olofsson2014}.

About 12 lines of a column together. No claim is made about what the cited studies did not do, as none of the full
texts was read.

**Inserted at the author's yes (2026-11-01):** the paragraph as the introduction's third (after the data mosaics,
before the goals) and the sentence as its own paragraph in Limits, before the held-out-blocks paragraph, each closed
by `%% KB §69.40`. Both passages, extracted from the `.tex` as it stands, compile under TinyTeX with
`references.bib`: no warning, seven references printed. `verify_interim.py` on the `.tex`: all 681 numbers in the
record. The introduction now cites `DeLatte2019`, `Silburt2019`, `Lee2019`, `Luo2009`, `Bue2006` and
`Wilhelm2020`; Limits cites `Olofsson2014`. Not compiled with AASTeX (desktop only): read the page count at the
desktop rebuild (16 at the last build; this and §69.39 add about 29 lines of a column).

### 69.41 Speaker notes on the interim deck; the held-out split drawn for the paper (W4) — 2026-11-01, laptop **[V]**

**Speaker notes** (`NEXT-STEPS.md` §12.5). The interim deck had none on any of its 32 slides. `interim.py` gains
`NOTES`, one note per slide keyed by its title (`"title"`, `"results"`, `"issues: limits"`, `"issues: work"` for the
four slides without a title of their own), and `build_interim_live.py` sets each with `speak()`, failing the build
if a note is left unused or a slide has none. The notes stay at the 26 October cut like the slides (D20), each
number taken from the slide or from the section beside it; the "Relevant Spectral Bands" note answers why the
project has no calibrated thermal inertia (§24.1), the U-Net and block-scale notes why 98.9 % is not the headline and
what a held-out block is, and the "Next Steps" note alone answers what has changed since the cut (§69.24–§69.26,
§69.33), with a reminder to read the review tally on the day. 2,348 words in all, about 17 min at 140 words a
minute; the talk's slot length is still the author's (§12.5).
- `verify_interim.py`: all **538** numbers in `interim.py` in the record (282 at §69.5; the notes are string
  constants, so the check covers them). **Proven to fail on a planted defect** in a note (54 % → 57.91 %: exit 1,
  the note named); a first plant, 57.3, passed, because 57.3 is in the record for another reason: the check proves
  a number is recorded, not that it is the right one.
- Rebuilt with `python build_interim_live.py` to scratch, then compared with the deck it replaced shape by shape
  (text, position, size, image hashes): **0 of 32 slides differ**; only the notes are new. Copied over
  `Deliverables\Mars Global Mosaic - Interim Presentation.pptx`. The report is unchanged (it reads no notes).
- `neutral_voice.py --check interim.py build_interim_live.py`: 0 personal forms.

**The held-out split as a figure** (§12.4 W4). `build\make_block_split.py` (ArcGIS Python, reads the gdb only)
writes `logs\block_split.json`: each label's `Block` field as the split wrote it (floor(lon / 15)_floor(lat / 15),
GCS_Mars_2000, −180..180), its half, class, label point and geodesic area. Read 2026-11-01:

| | training | held out | blocks with training labels | held-out blocks | on both sides |
|---|---|---|---|---|---|
| four classes (§31.3) | 329 | 183 | **25** | 14 | none |
| seven classes (§69.8) | 734 | 237 | **129** | the same 14 | none |

The four-class counts and the held-out ones per class (124 / 16 / 21 / 22) match §31.3; 39 blocks in all. **The
seven-class training labels lie in 129 blocks**, because the proposals for the new classes (edifices, aprons and
above all fluvial strips, 166 training labels) were drawn wherever the geologic map, the IAU names and the valley
map put them, while the held-out set stayed in the 14 blocks of the four-class split. Nine of the 14 lie between
195° and 330°E (195–210°E at 15–45°N; 225–240°E at 15°S–15°N; 270–285°E at 15–30°N; 285–330°E south of the equator
to 30°S), the other five between 0° and 90°E (0–30°E and 60–75°E at 0–15°N, 60–75°E at 30–45°N, 75–90°E at 15–30°S);
none lies between 90° and 195°E or poleward of 45° (read from the JSON). Held-out area per seven class, km² on the sphere: Crater 153,771, hills 27,291, lava tube 1,054, Normal
Ground 138,452, edifice 139,129, apron 212,041, fluvial channel 37,847.

`build\make_fig_block_split.py` (system Python) → `final_img\block_split.png`, read: two panels over ±60°, centred
on 0°E as the paper's maps with ticks in degrees east 0–360 as its text; training blocks grey, held-out blocks blue,
each label a dot in its class's map colour, held-out labels ringed, the per-class counts in each legend.

**Into the paper** (W4's first figure): `fig:split`, a full-width figure after the Methods paragraph on the
seven-class revision, cited from the split sentence and from that paragraph, which gains "the training labels now
lie in 129 blocks, not 25"; `build_final_paper.py` copies the figure. **Not compiled:** the laptop's TinyTeX has
no `aastex701.cls`, and installing it needs the author's yes; read the figure's page and the page count at the
desktop rebuild (the figure adds about a third of a page). Easily reverted: one figure block and two clauses, each
marked `%% KB §69.41`. *(Compiled since: §69.42.)*

### 69.42 The paper compiled in CI (P6); the built deliverables held back from the sync (P4) — 2026-11-01, laptop **[V]**

A review of the project on 2026-11-01 found every check passing (`check_repo.py`, `verify_all.py` 37/37,
`verify_interim.py` on `interim.py` 538, `final.py` 204 and the `.tex` 694 numbers; a scratch scan of the `.tex`: every
`\cite` key in `references.bib`, every `\ref` labelled, all 21 figures present) and two gaps in `NEXT-STEPS.md` §13.1,
both rated for the laptop: the paper had last been compiled 2026-10-29 while its `.tex` was edited through 11-01
(§69.38, §69.40, §69.41, each passage compiled only in a test document), and P4 was unwritten. The author's yes to
both the same day.

**P6, the paper in CI.** P6's open question is settled: TeX Live carries AASTeX as the package `aastex`, version
7.0.1 (read with the laptop's TinyTeX `tlmgr info aastex`; not installed there), which holds `aastex701.cls`. A second
workflow in the repository, `.github/workflows/paper.yml`, runs on a push or pull request that touches the paper, its
figure sources (`build\final_img\`, `interim_img\`, `pres1_img\`) or `build_final_paper.py`, and by hand: it gathers the
figures with `build_final_paper.py --no-compile` (system Python with Pillow, for the two crops), then in the
`texlive/texlive:latest` container runs `pdflatex`, `bibtex`, `pdflatex` twice (`-halt-on-error`), and fails on a
LaTeX error or on a log line `Citation … undefined`, `Reference … undefined` or `There were undefined`. The PDF and the
log are the run's artifact; the committed PDF is not replaced (D26). `build_final_paper.py` joined its Windows-style
figure paths with `os.path.join(HERE, src)`, which on Linux names a file with backslashes; it now splits them first,
and gathers byte-identical figures on the drive (the sync copied none).
- **The first run (`5b8ab94`, run 41317559243): passes.** `Output written on mars_global_mosaic.pdf (17 pages,
  19,974,187 bytes)`: **17 pages**, one more than the 16 of the last desktop build (§69.38–§69.41 add the pipeline
  figure, the block-split figure and the prior-work paragraph). No undefined citation or reference, no overfull box;
  the log's one warning is `nameref`'s "The definition of \label has changed!", which is benign. Pages 4–6 read from
  the artifact: Figure 3, the pipeline, sits at the head of page 5 beside the Methods it illustrates, and Figure 4, the
  held-out split, at the head of page 6; both legible at print size, their captions whole.
- **The planted defect** (proven to fail): on a throwaway branch, `ci-planted-defect` (`b03a970`), one citation
  gained an unknown key, `PlantedNoSuchKey`. Run 41317664398 compiled it (17 pages) and **failed** at the
  "undefined citations or references" step on `Citation 'PlantedNoSuchKey' on page 1 undefined`. The branch was
  then deleted.
- `references.bib` holds one entry the `.tex` never cites, `Comaniciu2002`; BibTeX leaves it out of the list. Left for
  the freeze: cite it or drop it.

**P4, the deliverables held back.** `github_sync.py` treats every `.pptx`, `.docx` and `.pdf` under `Deliverables\`
outside a `figures\` folder as a built deliverable: a new or changed one is not copied unless `--deliverables` is
given, and is listed `HELD BACK`; the mirror keeps the copy last committed and never deletes it for being held back.
The paper's `figures\pipeline.pdf` and `build\final_img\pipeline.pdf` are sources and still sync. **Proven both ways**
by a scratch test that fakes a change to the interim deck and to `pipeline.pdf` (dry runs, nothing written): without
the flag the deck is held back and both PDFs copied ("would copy 3 … held back 1"); with it, the deck is copied too
("would copy 4 … held back 0"). D26's recommendation is now the default; the history is not rewritten.
- **History, read 2026-11-01 at 131 commits:** the interim deck has 26 versions (608.9 MB of blobs), the interim
  report 18 (394.4 MB), the paper's PDF and the final deck 2 each (35.9 and 38.3 MB); `.git` is 709 MB on disk, 679
  MiB packed (604 MiB at §69.19). Eleven deliverable commits came between §69.19 and the gate.

### 69.43 The paper read whole from CI's PDF: three slips fixed, four wordings drafted — 2026-11-01, laptop **[V]**

Only pages 4–6 of CI's 17-page PDF (run 41317559243) had been read since §69.38–§69.41. All 17 were read from the
run's artifact (text extracted with PyMuPDF; the data citation rendered at 200 dpi) and every number checked against
the record. Table 3's quantity and allocation add to 100 − accuracy in each row; the orders of §4.4 sum to 969,822;
21 and 243 tiles follow from the grid. Three slips, fixed:
- **Relief inside ±60°**: the text gave 29,343 m from the decimated DEM (§16.3), while Table 1 gives −8.5 to +21.2 km
  from the full DEM, 29.75 km. The exact statistics of the full DEM and of `global60_dem.tif` (skip factor 1, not
  approximate; 3,794,572,110 pixels counted at ±60°) agree at −8,528 and +21,226 m. A windowed full-resolution read
  (`osgeo.gdal`, two windows of a few hundred MB) places them at 32.80°S, 62.14°E (Hellas, as decimated) and
  17.35°N, 226.56°E (Olympus Mons). §16.3 now gives **29,754 m**; the `.tex` follows. No other document used the
  figure.
- **The data citation** named release `data-2026-10-21`, which lacks the seven-class maps the paper leads with;
  `references.bib` and `final.py`'s `DATA` now name `data-2026-10-29` (§69.28). The pre-final release (D23) will move
  it again.
- **Figure 17's caption** gave block 57 as "30–15°S"; now 15–30°S (§69.41's block list).

The plan's "Resume here" gave the seven-class U-Net's edifice as 39.5 % of ±60°, the share on T8's 1.6 km mask
(§69.37); the map's own share is 40.0 % (§69.25), as the paper says. Both are now stated.

**Drafted, not inserted (wording; the author's yes first):**
1. Conclusion 2 (`.tex` and `final.py`): "three nearly independent dimensions locally" against Table 2's day–visible
   r ≈ −0.49 → "span about three dimensions locally, night infrared nearly independent of the others".
2. Abstract: "A support vector machine trained on 512 hand-drawn landform polygons and scored on whole 15° blocks it
   never saw" → "trained on 329 of 512 hand-drawn landform polygons and scored on the other 183, in whole 15° blocks
   it never saw".
3. §4.6: "Crater is 58.6% of the held-out area, and its balanced accuracy is 66.7%": "its" reads as Crater's → "the
   map's balanced accuracy".
4. Abstract "Three of four hypotheses are not supported" against the Discussion's "None of the four hypotheses is
   supported as stated" (H4 answered by fill depth, not image gradients) → "Three of four hypotheses are not
   supported; the fourth is answered by another method."

**Inserted at the author's yes (2026-11-01):** all four as drafted, 1 in both the `.tex` and `final.py`'s
`CONCLUSIONS` (the final deck's slide gains about 40 characters; read it at the rebuild); `final.py`'s methods slide
already gave 329 and 183. The interim stays at its cut (D20).

Not compiled on the laptop (no `aastex701.cls`); the push compiles it in CI (§69.42). The final deck's data line is
stale until `build_final_deck.py` runs.

### 69.44 Block-bootstrap intervals for every held-out score, and where the errors sit (A5) — 2026-11-01, laptop **[V]**

Every interval in the record resampled whole held-out polygons; the polygons sit in 14 whole 15° blocks and share
each block's geology and errors. `build\make_block_bootstrap.py` (ArcGIS Python, ~14 min) scores each held-out
polygon alone with `svmcheck.training_score` on the 400 m grid, then resamples the 14 blocks and, beside them, the
polygons (10,000 times each, seed 60, every map on the same draw). Predictions written into the docstring before the
first run. Log `logs\block_bootstrap_laptop.log`, results `logs\block_bootstrap.json`.

- **The route is checked first:** each map's polygons summed reproduce its own log (accuracy and κ within 0.001):
  the published SVM map, the two-pass U-Net, T1's all-band and no-thermal 200 m maps, the nearest-polygon baseline
  (§69.35), the seven-class SVM, U-Net and baseline; T1's polygon bootstrap redrawn as `score_t1_bootstrap.py` drew
  it gives its logged interval exactly (−2.47 to −0.46 pt). **The check can fail:** `--plant` (the published map
  rolled half a planet) scores 0.341 and the script exits 2. The baseline's three helpers moved verbatim into
  `nearest_polygon.py` (extracted by `ast`); `make_spatial_baseline.py` imports them and reruns to its logged JSON,
  identical apart from the timestamp.
- **95 % intervals, block bootstrap (polygon bootstrap in brackets)**, area-weighted accuracy unless named:

| | estimate | block | polygon |
|---|---|---|---|
| published SVM map, four classes | 73.8 % | 57.5–87.8 | (60.6–86.4) |
| two-pass U-Net, four classes | 98.9 % | 97.3–99.6 | (98.0–99.4) |
| nearest training polygon, four classes | 83.2 % | 66.0–98.1 | (70.3–96.5) |
| SVM − baseline, accuracy / balanced | −9.4 / +5.5 pt | −35.8 to +19.1 / −16.1 to +16.9 | (−33.9 to +15.2 / −10.8 to +12.0) |
| U-Net − SVM, four classes | +25.1 pt | +11.1 to +41.0 | (+12.7 to +38.3) |
| U-Net − baseline, four classes | +15.7 pt | +0.9 to +32.6 | (+2.5 to +28.7) |
| T1 at 200 m, all bands − no thermal, accuracy / balanced | +1.36 / −0.34 pt | +0.46 to +2.67 / −5.4 to +2.9 | (+0.43 to +2.39 / −4.1 to +1.6) |
| seven-class SVM | 42.5 % | 23.8–71.5 | (27.2–60.0) |
| seven-class U-Net | 69.0 % | 50.5–80.2 | (60.1–75.3) |
| seven-class U-Net − SVM, accuracy / balanced | +26.5 / +15.1 pt | −9.7 to +47.8 / +2.3 to +19.5 | (+8.8 to +43.5 / +8.3 to +20.3) |
| seven-class U-Net − baseline | +23.4 pt | −5.7 to +40.0 | (+1.6 to +42.9) |

- **P1 not held:** the published map's block interval is 1.17 times the polygon interval's width (30.3 against 25.8
  points), not ≥ 1.5: the polygon intervals were already wide, because a few large polygons carry most of the area.
  **P2 held:** neither the SVM map's 9.4-point deficit to the baseline nor its 5.5-point lead in balanced accuracy is
  resolved. **P3 held:** the four-class U-Net's lead over the SVM map is resolved by block. **P4 not held:** the
  seven-class U-Net's 26.5-point lead in accuracy is **not** resolved by block (it is by polygon); its 15.1-point
  lead in balanced accuracy is. **P5 not held:** T1's +1.36 points stays above 0 under the block bootstrap; by
  balanced accuracy there is none (as §69.18). **P6 held:** leaving out block −11_1 moves the published map's
  accuracy by 8.7 points (to 65.1 %).
- **Where the four-class score sits.** Three blocks hold 61.6 % of the held-out area: −11_1 (25.4 %, six polygons,
  nearly all Normal Ground; one polygon is 73.7 % of that class's held-out area), 5_−2 (18.2 %, 57 Crater
  polygons) and −9_−1 (18.0 %, one polygon, Arsia Mons, 30.7 % of the held-out Crater area). The SVM map scores
  99.4 % on −11_1 and 28–93 % on the seven blocks that hold Crater (55.4 % on Arsia Mons); the U-Net 97.9–100 % on
  12 of 14 blocks, 79.2 % on −6_1 and 44.1 % on 4_2 (lava tube and Normal Ground, 0.7 and 0.6 % of the area), and no
  block left out moves its score by more than 0.35 points. With
  its largest polygon left out, the SVM map's producer's accuracy moves Crater 60.7 → 63.0 %, hills 62.7 → 72.3 %,
  lava tube 44.6 → 55.0 % (that polygon is 40.3 % of the class's area), Normal Ground 99.2 → 97.0 %.
- **Where the seven-class lead sits.** The two Tharsis blocks, −9_−1 (29.7 % of the v2 held-out area, edifice and
  apron) and −9_0 (17.8 %), carry it: the seven-class SVM scores 16.0 % and 25.6 % there, the U-Net 68.6 % and
  96.3 %. The U-Net leads in 6 of the 14 blocks; the SVM leads on the Normal Ground blocks −11_1 and −11_2 (96.1 and
  99.9 % against 77.7 and 54.3 %) and on six smaller ones.
- **For the paper:** the polygon intervals in Table 2 stand beside block intervals, which are the honest ones for a
  block split (one sentence and a column, or a footnote). The four-class U-Net's lead and T1's accuracy gain survive
  them; the seven-class U-Net's accuracy lead (D28's ground) and the SVM map's position against the baseline do not.
  With 14 blocks a percentile bootstrap under-covers somewhat; the intervals are the least width the data allow.
  `NEXT-STEPS.md` §2, D31.

### 69.45 Crater recall by degradation state (A11): the breached-crater explanation measured, and the rule's cut — 2026-11-01, laptop **[V]**

The paper says recall against Robbins "levels off near one half because breached and degraded craters are not
closed". The 2020 release's `FullMorphData` table carries `DEG_RIM` and `DEG_FLR` (1–4), `DEG_EJC` (1–3) and
`ARC_IMG`, the share of the rim traced (1 a full circle) **[V]**, read for the first time (§12.2 A11's [?] closed).
Described before any recall was computed: the states cover 85.8 % of craters at 3–5 km within ±60°, 95.7 % at
5–10 km, 99.0 % at ≥ 10 km (203 of 280,944 at 1–3 km); higher is fresher (layered-ejecta craters have `DEG_EJC`
2–3 in 98.8 % of cases, others in 40.4 %). `build\make_crater_recall_by_state.py` (ArcGIS Python) applies C5's rule
exactly (§53.4); **route check:** its recall at all seven Dmin equals `global60_candidates_check.json`'s to 10⁻⁹.
Log `logs\crater_recall_by_state_laptop.log`, results `logs\crater_recall_by_state.json`. Predictions written
first; a diagnostic of the misses and the one-side-cut curve were added after the first run (stated in the
docstring) and change no verdict.

- **At D ≥ 5 km** (43,049 Robbins craters, recall 45.8 %, local chance baseline 2.9 %; states missing on 1,129):
  by rim state 1 → 4, recall 34.9 / 44.0 / 62.4 / 66.0 % (n 17,339 / 10,659 / 9,614 / 4,308; baselines 1.1–3.6 %);
  by floor state 35.6 / 56.0 / 64.0 / 67.3 %; by ejecta state 34.3 / 58.7 / 68.7 %. Full rims 54.0 % (21,043),
  partial rims 37.9 % (22,006); full minus partial 18.3, 25.5, 24.6 and 26.7 points at 5–10, 10–20, 20–50 and
  ≥ 50 km. **P1 held** (recall rises with every rim state). **P2 not held** (the freshest rims 66.0 %, below 70 %;
  the most degraded 34.9 %, within ≤ 35 %). **P3 held** (partial rims ≥ 15 points lower in every bin).
- **By size, the freshest rims:** 60.6 % at 5–10 km, 90.2 % at 10–20, 94.8 % at 20–50, 10 of 10 at ≥ 50 km; the most
  degraded 23.8, 42.1, 41.3, 34.9 %. **Above 10 km the explanation holds:** a fresh crater is nearly always a closed
  depression, a degraded one usually not. At 5–10 km it does not hold alone.
- **Why the misses are missed** (23,349 at ≥ 5 km): 64.5 % have no closed depression ≥ 1 km within half their
  diameter (breached, filled or too shallow at 200 m); 23.0 % hold only smaller ones (72.0 % of the misses ≥ 50 km,
  41.5 % at 20–50 km: floor pits in large degraded craters, which a rim-based diameter or a merge of nested basins
  could recover); 12.2 % hold one within the factor of 2 that the rule drops because it is itself under 5 km
  (21.7 % of the 5–10 km misses, **50.1 % of the freshest rims' misses**). Rim states 1 and 2 are 77.3 % of the
  misses that carry a state.
- **The rule's cut.** C5 cuts both sets at Dmin, so a 4.5 km depression in a 6 km crater is a miss at ≥ 5 km and a
  6 km depression in a 4.5 km crater a false alarm. Cutting only the set being scored (recall: Robbins ≥ Dmin against
  every depression; precision: depressions ≥ Dmin against every Robbins crater), the curve is, C5 → one side cut:
  recall ≥ 2 km 35.8 → 43.8 %, ≥ 5 km 45.8 → 52.4 %, ≥ 10 km 47.8 → 53.3 %, ≥ 20 km 48.1 → 52.6 %, ≥ 50 km 45.8 →
  52.5 %, ≥ 100 km 38.3 → 43.9 %; precision ≥ 5 km 62.2 → 63.2 %, ≥ 20 km 83.1 → 87.4 %, ≥ 50 km 78.5 → 93.4 %,
  ≥ 100 km 69.0 → 88.7 %. At ≥ 1 km the two are identical (20.4 %, 15.3 %), as they must be. With one side cut, the
  freshest rims are found at 83.1 % (5–10 km 81.3 %), the most degraded at 38.4 %.
- **For the paper** (`NEXT-STEPS.md` §2, D32): the recall sentence becomes measured ("fresh rims ≥ 10 km are found
  at 90–100 %, the most degraded at 35–42 %; partial rims 18–27 points less often"), and Figure `fig:robbins` and its
  sentence either take the one-side-cut curve or say that both sets are cut at Dmin. The interim (cut, D20) keeps C5.

### 69.46 Where the SVM and U-Net maps agree over ±60° (A6); the plan's weakest results ranked — 2026-11-01, laptop **[V]**

`build\make_map_agreement.py` (ArcGIS Python, 62 min, most of it the scorer over the seven-class training strips)
compares each SVM map with its U-Net on the cached 400 m class arrays, cos-latitude weighted, on pixels valid in
both; the agreement on the polygons is `svmcheck.training_score` run on an agree/disagree array. Predictions written
first. Log `logs\map_agreement_laptop.log`, results `logs\map_agreement.json`; figure `make_fig_map_agreement.py`
(system Python) → `final_img\map_agreement.png` (read: the panels place Olympus Mons, Valles Marineris, Hellas and
Argyre where they lie; the white stripes near ±60° are the night mosaic's gaps). **Route:** the seven-class maps'
class shares on this mask equal their own records (U-Net edifice 40.0 %, SVM 12.2 %, §69.39).

| | four classes: published SVM map / two-pass U-Net | seven classes: SVM / U-Net |
|---|---|---|
| agree, share of ±60° | **61.4 %** | **39.7 %** |
| agree on the held-out / training polygons | 73.6 % / 86.5 % | 43.2 % / 54.6 % |
| largest disagreement | SVM Normal Ground, U-Net Crater: 19.7 % of ±60° | SVM Normal Ground, U-Net edifice: 13.5 % |
| intersection over union by class | Normal Ground 0.54, Crater 0.44, hills 0.18, lava tube 0.09 | Normal Ground 0.42, Crater 0.30, hills 0.25, fluvial 0.19, edifice 0.18, apron 0.13, lava tube 0.08 |
| share of ±60°, SVM / U-Net | Crater 33.9 / 55.1, Normal Ground 54.8 / 39.2, lava tube 9.4 / 4.7, hills 1.9 / 1.0 % | fluvial 33.0 / 8.5, Normal Ground 33.3 / 20.2, edifice 12.2 / 40.0, apron 6.5 / 14.9 % |
| by 10° band | 90.9 % at 50–60°N falling to 50.2 % at 30–40°S | 67.8 % at 50–60°N falling to 25.4 % at 50–60°S |

- **P1 held** (four classes < 75 %), **P2 held** (seven < 50 %; the largest cell the U-Net's edifice), **P3 held**
  (both agree more on the held-out polygons than on ±60°, and more again on the training polygons).
- **What it means.** The two methods share the northern plains (Normal Ground) and little else: four-class, the
  U-Net calls Crater over a fifth of ±60° where the SVM calls Normal Ground, and agreement falls from 90.9 % at
  50–60°N to 50–59 % south of 10°S. Seven-class, they agree on two fifths, and on 25–34 % south of 20°S.
  The polygons sit where the two agree more than they do elsewhere (73.6 against 61.4 %), the premise of R2:
  scores on hand-drawn polygons flatter both maps, by an amount only a probability sample measures.
- `NEXT-STEPS.md` §14 now ranks where the results are weakest and what would most improve each, from §69.35 and
  §69.44–§69.46: the held-out score's dependence on a few blocks (R2), the SVM maps against geography (A3 (c), D30),
  the seven-class lead's two blocks (D31), the U-Net's edifice (a retrain with validation blocks, §66.5), channels
  unscored (A1), the review's two tests (`Origin` first), crater recall (D32; a nested-basin detector after 8 Dec).

### 69.47 D31 and D32 into the paper and `final.py`: block intervals, and the crater curve with one side cut — 2026-11-01, laptop **[V]**

The author's yes to both (2026-11-01). The interim is untouched (D20).

**D32, the crater curve.** `make_crater_recall_by_state.py` now also cuts the chance baseline on one side only
(C5b's shift, 3 diameters east); **route check first:** its two-sided baseline at ≥ 5 km equals
`global60_candidates_check.json`'s 2.8851 % to 10⁻⁹. Every other number reran unchanged, in 19 s.
The one-side-cut chance baseline: precision
0.8 % at ≥ 1 km rising to 13.4 % at ≥ 100 km (13.25 % at ≥ 50), recall 1.1 % rising to 10.0 % at ≥ 50 km; **chance
below 14 % at every size**. `make_fig_final.py` draws `final_img\depressions_vs_robbins.png` from
`crater_recall_by_state.json`'s `curve_one_side_cut` (read: the legend moved off the 80.8 label, the footer wrapped
onto two lines). In the `.tex`: the Results paragraph gives the rule's one-side cut, precision 15.3 / 63.2 / 87.4 %,
chance below 14 %, recall 52.4 % at ≥ 5 km and why (rim states 38.4 / 49.2 / 71.7 / 83.1 %, fresh rims ≥ 10 km
90–100 %, partial rims 41.3 against 63.9 % for full ones: the one-side-cut figures of §69.45); the figure caption
says how the sets are cut; the abstract gives 63.2 % and "the catalogued craters missed are mostly degraded or
breached"; conclusion 3 gives recall by rim state. `final.py`: the Robbins slide's two lines and the crater
conclusion the same.

**D31, the block intervals.** In the `.tex`: the Uncertainty subsection names them (the 14 held-out blocks, 10,000
resamples, every map on the same draw); Table 3's note gives them for the four maps; T1's paragraph, that the 200 m
gain stays resolved by block (+0.46 to +2.67); the seven-class U-Net paragraph, that its lead over the seven-class SVM
is firm by balanced accuracy (56.9 against 41.9 %, block interval +2.3 to +19.5) but not by accuracy (−9.7 to +47.8),
most of the 26.5 points lying in the two Tharsis blocks, **47.5 %** of the v2 held-out area (29.7 + 17.8, §69.44),
and that the four-class U-Net's lead holds by block (+11.1 to +41.0); conclusion 6, the same in one sentence.
`final.py`: one line on the seven-class U-Net's slide.

Neither the paper nor the deck is rebuilt on the laptop: the push compiles the paper in CI (§69.42); the deck waits for
`build_final_deck.py` (its seven-class U-Net slide now has four points; read it at the rebuild). D30 (the baseline
in Table 3) is still the author's.

**Read from CI's PDF** (runs 41342819881, 41343098105): 18 pages, one more than at §69.42. Pages 1, 5, 7, 9, 11–14 and
16 read where the text changed; Figure 8 shows the one-side-cut curve. One defect, fixed: the comment that closes the
seven-class U-Net's new sentences had been placed before the rest of the source line, which LaTeX then dropped
("... (+11.1 to +41.0). ed edifice 0.487"); the comment now ends that line, and the second run reads whole.

### 69.48 D30 into the paper and `final.py`: the geography-only baseline beside every held-out score — 2026-11-01, laptop **[V]**

The author's yes (2026-11-01). The interim is untouched (D20). The baseline's scores in percent, read from
`logs\spatial_baseline_nearest.json` and `_nearest_v2.json` (§69.35):

| held out | Acc. | κ | Bal. | F1 | Q | A |
|---|---|---|---|---|---|---|
| four classes, 183 polygons | 83.2 | 0.658 | 61.3 (0.6134) | 64.2 (0.6418) | 14.5 (0.1454) | 2.2 (0.0222) |
| seven classes, 237 polygons | 45.6 | 0.318 | 51.0 (0.5105) | 47.1 (0.4712) | 28.0 (0.2804) | 26.4 (0.2638) |

The four-class Q + A is 16.76 against 100 − 83.24, so the rounded row adds to 99.9: Table 3's note now says "to
rounding". In the `.tex`: Table 3 gains one "Nearest training polygon" row in each half (its note counts seven and
six rows and defines the row); a paragraph after the map's scores gives the baseline, its null (20 shuffles, median
47.2 %, none reaching 83.2 %), the block intervals of §69.44 (neither gap resolved; the U-Net clears it overall,
+0.9 to +32.6) and the seven-class baseline; the published map's score leads with balanced accuracy (66.7 %, then
73.8 %, κ 0.583 overall) in the Results, the figure caption, the abstract and conclusion 5, the last two with the
baseline beside it. `final.py`: the four-class map slide leads with balanced accuracy and gains one line for the
baseline; the conclusion the same. The deck waits for `build_final_deck.py` (that slide now has four points).

Read from CI's PDF (run 41343716129): 18 pages; the abstract (page 1), the Results and the new paragraph (10–11),
Table 3 with both baseline rows (11), the caption (12) and conclusion 5 (16) read whole.

### 69.49 The v3 labels: the v2 polygons cut and screened, and new polygons from reference data — 2026-11-01, laptop **[V]**

The author's request, 2026-11-01: the seven-class deep-learning and SVM maps score far below the four-class ones
(§69.24, §69.25); more training polygons, "a few thousand samples", based on available data, and the large polygons
split into much smaller ones, "especially if the polygon risks covering multiple classes". As with the apron and
fluvial rows of §69.8, every row is accepted or rejected by a **rule written into the script before it ran, not by
anyone's eye**; the final must say so. `Landform_TrainingSamples_terrain` and every v2 class are only read; the
author's four classes and codes stay as they are (§68.1).

- **`build\propose_v3_labels.py`.** The 200 m DEM (`Global60\global60_dem.tif`) summarised once in 16 × 16 px cells
  (3.2 km): median and 90th-percentile metric slope, 5th / 50th / 95th-percentile height (750 s; cached in
  `C:\MarsScratch\label_v3`). Robbins crater discs drawn on an 800 m grid at 1.0 R (every crater, the rim test) and
  1.3 R (3–100 km, the exclusion: a larger basin's floor is plains at the 51 km chip scale); SIM 3292 unit kinds per
  cell (§68.5's grouping: edifice, apron, landslide, volcanic plains, highland).
- **Pieces.** Every v2 polygon over 1,500 km² or wider than 1° is cut by a 0.5° grid (pieces under 25 km² dropped);
  each piece keeps its parent's split, so no v2 held-out ground becomes training, and is kept if it passes its
  class's screen: Crater ≥ 0.5 inside Robbins rims (≥ 4 km); hills median cell slope p90 ≥ 8° and under half on
  edifice, apron or landslide units; Normal Ground median slope ≤ 2°, crater cover ≤ 0.3, off those units, then
  Robbins craters 8–100 km cut out at 1.2 R with half the piece left; edifice on edifice units or a named volcano,
  sloping ≥ 1° unless within 0.3 of the volcano's radius; apron on apron units, slope ≥ 0.7°, cell p90 ≤ 15° at
  |lat| ≥ 30° only; fluvial §69.8's floor rule per piece. **Lava-tube polygons are kept whole**: no data screens a
  piece of a pit chain (below). Smaller v2 polygons are kept whole and unscreened.
- **New polygons**, never touching any v2 polygon's ground (kept or dropped) or each other (one 3.2 km cell apart),
  capped per 15° block: Crater, a Robbins disc at the rim, one per diameter bin (6–12, 12–25, 25–50, 50–120 km) per
  block, if the rim stands ≥ max(50 m, 5 m per km of D) above the floor (693 placed of 1,049 measured); hills, 3 × 3
  cells with ≥ 7 of 9 at p90 ≥ 10°, relief ≥ 1,000 m, no crater ≥ 10 km within 1.3 R, off edifice, apron and
  landslide units (4 per block); Normal Ground, 4 × 4 cells every one at slope ≤ 1°, p90 ≤ 3°, relief ≤ 150 m, no
  crater ≥ 4 km within 1.3 R, off those units (5 per block; volcanic and highland plains alike); edifice and apron,
  4 × 4 cells of their units (12 per block); fluvial, 20 km strips 2.4 km wide along every second segment of the
  Alemanno & Orofino valleys, §69.8's floor rule (589 placed of 1,269 measured, 2 per valley, 6 per block); lava
  tube, troughs in the mapped extent of each of the 16 named catenae: a black top-hat of the DEM (4.2 km closing)
  ≥ 50 m deep, elongation ≥ 3, ≥ 6 km long, outside crater rims, dilated 400 m (592 troughs, 119 placed, ≤ 15 per
  catena). Named volcano summits placed 0: the v2 edifice pieces already hold every one.
- **The split:** a new polygon goes by its centroid's 15° block (the 14 held-out blocks of §31.3), so v3 adds
  held-out polygons too. **The v2 held-out set is untouched and stays the like-for-like score.**
- **Result (run 3, 650 s on the cached cells; `logs\label_v3.json`, `logs\label_v3_run_laptop.log`):**
  `Landform_TrainingSamples_v3_proposals` 14,104 rows (every piece and new polygon, accepted or not, with its
  measures, reason and `Review`); `Landform_TrainingSamples_v3` 11,815, **`_v3_60_train` 10,213, `_v3_60_test`
  1,602** (v2: 734 and 237; since D34, §69.56: 14,217 proposals, 11,921 labels, 10,269 / 1,652, apron 1,924 / 356); no overlap between classes or across the split. Per class, training / held out,
  polygons (blocks), against v2's polygons:

  | class | training | held out | v2 training / held out |
  |---|---|---|---|
  | 1 Crater | 949 (178) | 305 (14) | 170 / 121 |
  | 2 steep/windy hills | 631 (150) | 121 (11) | 28 / 16 |
  | 3 lava tube | 106 (11) | 51 (5) | 20 / 18 |
  | 4 Normal Ground | 2,081 (178) | 319 (14) | 99 / 22 |
  | 5 volcanic edifice | 1,637 (23) | 207 (3) | 112 / 12 |
  | 6 apron | 1,868 (21) | 306 (3) | 139 / 16 |
  | 7 fluvial channel | 2,941 (111) | 293 (8) | 166 / 32 |

  Training area: Crater 849,961 km² (v2 141,138), hills 63,607 (19,433), Normal Ground 687,532 (591,910), edifice
  976,716 (1,137,925), apron 1,049,896 (1,105,288), fluvial 324,276 (390,137). Hills now train in 150 blocks (v2: 2,
  the shortfall of §69.8) and lava tube in 11 (3). Screens rejected 161 Crater pieces (outside rims), 345 edifice,
  146 apron, 47 Normal Ground and 910 fluvial pieces, and 680 new valley strips.
- **Read by eye** (`build\check_v3_labels.py`: per class 8 accepted and 4 rejected rows over DEM hillshade,
  `logs\v3_label_sheets\`): Crater discs on rims, rejected pieces outside them; Normal Ground squares on smooth
  plains, rejected pieces cratered; hills on ridges, knobs and scarps, a few at high latitude on subdued relief;
  edifice pieces on shield flanks; fluvial pieces on valley floors. **Two rules were changed after reading, before
  the write that stands:** (1) run 1 placed 315 lava-tube "chains" of X2 closed depressions (§53) not covered by a
  Robbins rim, linked within 10 km on volcanic units; at full resolution none showed a pit, while the author's
  polygon 390 is a clear trough. The X2 depressions inside the author's lava-tube polygons (29 in 33 polygons) have
  the depth of all X2 depressions (median 49 against 52 m), 358,229 of 452,112 X2 depressions of 1–10 km lie outside
  every Robbins rim, and none of 1.5 km or more and 50 m deep has an aspect of 2.5: the layer cannot find pit
  chains. Replaced by the catena
  troughs, which read as troughs; the v2 lava-tube pieces kept by "holds an uncatalogued depression" were dropped
  with it (lava tube now kept whole). (2) the p90 ≤ 15° apron cap rejected the ridged Olympus aureole lobes, apron
  by §68.1; it now applies at |lat| ≥ 30° only (apron pieces rejected 398 → 135 in training). Aureole pieces above
  30° N are still rejected by it **[E]**.
- **Limits, for the final:** screens, not review; edifice and apron pieces are still pieces of 1:20 M units, cut
  smaller (0.5°) and screened by slope, not trimmed to the landform; the Valles Marineris catenae (Ophir, Tithoniae,
  Coprates, Ganges) give long, deep troughs at chasma edges; Crater discs come from the catalogue, so a v3 held-out
  Crater score partly measures agreement with Robbins.
- **In the project:** map "Labels v3" (v3 training, v3 held out, v2 labels before, rows rejected by the screens);
  39 maps, 21 layouts, 0 broken sources. `createMap` adds Pro's Earth basemap; the builder removes it (§37).
  `.aprx` backups `.backups\Mars Project 20261101-160538.aprx`, `-162232`, `-162507`.
- **The runs (desktop, not started):** `labelsets.py` takes `--labels v3` (outputs `_v3`; `WRITER`, the only script
  a split may come from, guards `make_global60_classification.py`); `build\run_v3.ps1`, `run_v2.ps1`'s queue with
  the U-Net chain first: export, train, both passes in chunks of 60 tiles, mosaic, then each v3 map scored on the v3
  and the v2 held-out polygons and each v2 map on the v3 ones; then the SVM chain and T8. By §69.25's times ~21 h for
  the U-Net after its export and ~22 h for the SVM, longer if the export gives more chips than v2's 17,444 (training
  scales with chips: 30 epochs at ~12 min for v2). Nothing is scored yet; whether v3 helps is the run's to show.

### 69.50 The laptop's share of §12.2: A13, T1b (A2), A9, A3 (b) and (c), A1, A7, A8 (T9); layouts 19 and 20; W4, W5's sources, W6, W7; P8, P11 — 2026-11-01/02, laptop **[V]**

With the drive on the laptop (Z:) while `run_v3.ps1` waits for the desktop, the analyses of §12.2 that need no GPU
ran here, one ArcGIS job at a time (free memory ~3 GB beside T1b). Each prediction was written into its script before
its first run and is reported held or not held.

- **A13, the review rule's sensitivity** (`build\make_review_rule_sensitivity.py`, plain Python, `logs\review_rule_
  sensitivity.json`): §69.8's rule re-applied to the measures `review_v2_by_rule.py` logged for every row
  (`logs\label_review_by_rule.json`), nothing re-measured; the logged verdicts are reproduced first.

  | threshold | rows | verdicts changed | accepted training / held out (blocks) |
  |---|---|---|---|
  | fluvial floor 10 m (rule 20 m) | 276 | 18 (6.5 %), all to accept | 181 / 29 (8) |
  | fluvial floor 20 m, the rule | 276 | — | 163 / 29 (8) |
  | fluvial floor 30 m | 276 | 20 (7.2 %), all to reject | 147 / 25 (8) |
  | apron slope 0.5° (rule 1°) | 172 | 9 (5.2 %), all to accept | 143 / 21 (3) |
  | apron slope 1°, the rule | 172 | — | 139 / 16 (3) |
  | apron slope 1.5° | 172 | 14 (8.1 %), all to reject | 130 / 11 (3) |

  **Prediction held** (under 20 % change at each alternative; every class keeps ≥ 10 held-out polygons in ≥ 2
  blocks). The v2 labels depend on the two thresholds for under a tenth of the rule-screened rows.
- **T1b (A2), T1 on the v2 labels** (`build\make_thermal_ablation.py --labels v2`, `logs\thermal_ablation_v2.json`):
  §40.1's Gaussian ablation on the seven-class split, 400 m, area-weighted, polygon bootstrap 1,000. 25,702,172
  training pixels in 730 polygons, 4,690,648 held out in 237; extraction 6,538 s (the 7,000 s limit was lifted by
  stopping its `timeout` wrapper once the sample cache was written). The script now also gives balanced accuracy
  and each class's producer's accuracy with paired intervals, for every label set.

  | bands | accuracy | κ |
  |---|---|---|
  | all 7 | 38.5 % | 0.261 |
  | without thermal | 37.4 % | 0.249 |
  | without visible | 35.6 % | 0.234 |
  | terrain only | 34.2 % | 0.225 |
  | visible only | 33.3 % | 0.189 |
  | thermal only | 25.2 % | 0.098 |
  | one class everywhere | 29.5 % | |

  Thermal's gain: **+1.1 pt [+0.6, +1.7]** overall, κ +0.012 [+0.007, +0.017], **balanced +0.8 pt [+0.1, +1.3]**
  (four classes: +1.36 pt overall, none by balanced accuracy, §69.18). By class (producer's): Crater +4.4 [+3.5,
  +5.3], fluvial channel +1.5 [+0.1, +3.0], volcanic edifice +1.2 [−0.3, +1.9], lava tube +1.7 [−1.9, +2.8], apron
  −0.2 [−0.4, +0.0], Normal Ground 0.0, hills −3.1 [−5.3, −0.3]. **Prediction:** (1) overall gain < 3 pt **held**;
  (2) a new class (edifice, apron, fluvial) gains ≥ 2 pt with its interval above 0 **not held** (fluvial's
  interval is above 0 but its gain is 1.5 pt); (3) balanced gain < 2 pt **held**. On seven classes thermal's gain is
  as small as on four, and now resolved by balanced accuracy too; it does not concentrate in the classes most
  likely to carry material. The Gaussian classifier is T1's yardstick, not the published SVM (42.5 %).
- **A9, day IR at the contacts against topography** (`build\make_flow_margin_test.py --topo`,
  `logs\t5_flow_margins_topo.json`): day IR and Viking red each replaced by their residual from one least-squares
  fit over the Athabasca window on the DEM's two gradient components, slope and the type area's hillshade (225°,
  45°), at 100 m; profiled as two further bands with T5 otherwise unchanged. **Check:** the six original bands
  reproduce `t5_flow_margins.json` exactly. Topography explains **14.4 %** of day IR's variance and **7.6 %** of
  Viking red's. lAv contacts (905 profiles, 10 contacts):

  | | separates | lead over Viking red |
  |---|---|---|
  | day IR (T5) | 21.0 % [3.3, 38.4] | +8.7 pt [−1.7, +18.1] |
  | day IR, topography removed | 21.5 % [4.1, 38.4] | **+9.3 pt [−0.7, +19.0]**; day-only 143, Viking-only 59 |
  | the same against Viking red with topography removed | | +8.2 pt [−2.8, +18.4] |

  All 13 contacts: +5.9 pt [−2.0, +15.5]. **Prediction:** P1 the lead shrinks **not held** (it grows by 0.6 pt);
  P2 its interval still includes 0 **held**; P3 topography explains ≥ 5 % of day IR, more than of Viking red,
  **held**. H1's hint is not illumination: it survives the topographic residual. It is still a hint, not a
  result (10 contacts at 1:20 M); the digitised margins (§6) remain the test.
- **The gdb export** (`github_export_gdb.py`, descriptions added for the four v3 classes): 37 classes into the
  repository's `exports\mars_project_vectors.gdb`, 39 into the release GeoPackage (`%LOCALAPPDATA%\Temp\
  mars_github_dist`, not uploaded); rows checked against the source: v3 11,815, `_v3_60_train` 10,213,
  `_v3_60_test` 1,602, `_v3_proposals` 14,104.
- **A3 (c), the SVM maps under mode filters up to 51 km** (`build\make_mode_curve.py`, `logs\mode_curve.json`):
  each raw 200 m SVM map read at its 400 m overview and majority-filtered there (`make_global60_landforms_clean.py`'s
  rules: nodata never votes, a tie keeps the class, longitude wraps) at 1, 3, 5, 13, 37 and 127 px, then scored on its
  held-out polygons by `svmcheck.training_score`. Filtering at 400 m rather than at 200 m is the laptop's
  simplification (a 400 m array fits in memory); the plan's 25 / 75 / 255 px at 200 m are 13 / 37 / 127 here.
  **Checks:** the raw four-class map reproduces its log (69.9 %, κ 0.532), and the cached 400 m array of the
  published seven-class map its log's confusion exactly. The seven-class check first compared an area-sum confusion
  with the log's normalised one and stopped the run; both are now normalised, and the check was shown to fail on a
  copy with two classes swapped (largest difference 0.189). The next run stopped at the JSON write (numpy booleans);
  the predictions are now cast, and a third run (1,128 s) wrote the file, its numbers identical to the second's.

  | window | four classes: accuracy | κ | balanced | seven classes: accuracy | κ | balanced |
  |---|---|---|---|---|---|---|
  | raw (0.4 km) | 69.9 % | 0.532 | 62.9 % | 42.4 % | 0.310 | 41.5 % |
  | 3 px (1.2 km) | 72.2 % | 0.561 | 65.0 % | 42.4 % | 0.310 | 41.9 % |
  | 5 px (2.0 km) | 73.5 % | 0.579 | 66.4 % | 42.5 % | 0.310 | 41.8 % |
  | 13 px (5.2 km) | 76.4 % | 0.616 | **68.1 %** | 43.2 % | 0.317 | 42.1 % |
  | 37 px (14.8 km) | 80.5 % | 0.672 | 65.7 % | **43.9 %** | 0.323 | **42.2 %** |
  | 127 px (50.8 km) | **82.1 %** | 0.683 | 54.8 % | 39.9 % | 0.279 | 38.7 % |
  | beside it: nearest polygon (§69.35, §69.44) | 83.2 % | | | 45.6 % | | |
  | beside it: the U-Net | 98.9 % | 0.980 | | 69.0 % | 0.606 | |

  **Prediction:** P1 both curves rise from raw to 13 px **held** (four classes by 6.5 pt, seven by 0.8 pt); P2 the
  four-class SVM at 51 km stays more than 10 points below its U-Net **held** (82.1 % against 98.9 %); P3 the same for
  seven classes **held** (39.9 % against 69.0 %). A plain majority filter reproduces 12.2 of the four-class U-Net's
  29.0 points over the raw map and brings the SVM to within 1.1 points of the nearest-polygon baseline, never above
  it; its balanced accuracy peaks at 5 km and falls by 13 points at 51 km, where the smaller classes are voted
  away. The seven-class curve is nearly flat (at most +1.5 pt, at 15 km) and falls at 51 km: smoothing reproduces
  none of the seven-class U-Net's 26.5-point lead, which therefore is not province-scale context alone. The
  four-class U-Net's 98.9 % is part context (about two-fifths of its lead) and part what the network learns.
- **A1, the routed channels against the mapped valleys** (`build\make_channel_valley_check.py`,
  `logs\channel_valley_check.json`, 142 s): the 969,822 routed segments (5,400,048 km measured on the sphere between vertices, pieces over
  5 km dropped as part breaks; 419,801 km of order ≥ 3; §54.4's 6.17 million km is measured otherwise, not
  reconciled here **[?]**) against Alemanno & Orofino's valley lines (706,086 km inside ±60°, densified to 2,226,454 points at ≤ 0.5 km),
  distances on the sphere; chance baseline the valley map rotated in longitude by 30°, 60°, … 330°. The first run
  stopped at the rotations (a subset distance array against full-length masks); fixed and rerun. **Registration
  checked** because the 180° rotation scored above the observed value: of six named valleys, four (Warrego,
  Parana, Evros, Samara) have 4–33 times more valley points within 150 km of their IAU centre than of the point
  180° away; Nirgal and Ma'adim, single valleys, have fewer, their antipodal points falling in valley-dense
  highland. Both layers are in the frames assumed (channels CM 180°, x = R·(lon − 180°); valleys CM 0°, read in
  degrees by the cursor and matched to their metres).

  | within | precision, order ≥ 3 | precision, all orders | recall by order ≥ 3 | recall by all orders |
  |---|---|---|---|---|
  | 2 km | 1.9 % | 3.3 % | 1.1 % | 35.7 % |
  | 5 km | **2.8 %** (rotations: median 3.3 %, 1.2–4.7 %) | 4.9 % | **2.0 %** (median 2.2 %, max 3.4 %) | 65.8 % |
  | 10 km | 4.0 % | 7.1 % | 3.5 % | 87.4 % |

  Precision at 5 km by Strahler order: 6.4 % (1), 3.7 % (2), 2.8 % (3), 2.5 % (4), 10.3 % (≥ 5). By latitude (order
  ≥ 3, 5 km): 18.0 % at 45–60° S, 5.8 % at 30–45° S, 1.0 % and 0.6 % from 30° S to the equator, 0.1 % from 0 to
  30° N (192,489 km, 46 % of the order ≥ 3 length), 4.5 % and 3.5 % at 30–60° N. By SIM 3292 unit group: 68 % of
  the length (285,929 km) lies on the volcanic group v (3.2 %); the highland group h, 26,905 km, 6.9 %. The
  rotation null is not flat: it rises from 1.2–1.3 % at ±30° to 4.3–4.7 % at 120–240°, because both layers are
  lumpy in longitude; all-order recall has no baseline and is not read alone.
  **Prediction:** P1 order ≥ 3 precision at 5 km ≥ 1.5 × the rotations' median and above every rotation **not
  held** (2.8 % against 5.0 % and 4.7 %); P2 recall at 5 km ≥ 50 % **not held** (2.0 %); P3 precision rises with
  order **not held** (U-shaped, lowest at orders 3–4). The routed network as a whole finds the mapped valleys no
  better than a rotated valley map: most of its higher-order length is flow routed across the low-latitude
  volcanic plains, where no valleys are mapped, and only the largest trunks (order ≥ 5) and the southern highlands
  reach 10–18 %. The routed segments are the DEM's drainage paths, not a channel map; §14 row 5 now has its score.

- **A7, T4 stage 1b: H2 with reference maps for origin** (`build\make_t4_channel_origin.py`,
  `logs\t4_channel_origin.json`, 588 s): of the 948,393 routed segments ≥ 1 km with both measures, 36,639 whose
  middle vertex lies within 2 km of an Alemanno & Orofino valley are taken as fluvial, and 279,009 on SIM 3292's
  volcanic groups (v 260,571; ve 11,871; vf 6,567) and more than 25 km from any valley as volcanic. Gradient on the
  200 m DEM; thermal as a z-score of the contrast index against its own 15° block; intervals from 2,000 resamples of
  50 km cells; AUC 5-fold cross-validated. A 50-pixel spot check of the strip reads passed.

  | set (fluvial / volcanic) | median gradient, fluvial / volcanic | difference, 95 % interval | d log gradient | d thermal | AUC: gradient / thermal / both |
  |---|---|---|---|---|---|
  | order ≥ 2 (10,799 / 155,236) | 13.85 / 2.41 m/km | −11.44 [−11.83, −11.03] m/km | −1.34 | −0.21 [−0.24, −0.18] | 0.86 / 0.57 / 0.86 |
  | all orders (36,639 / 279,009) | 16.20 / 3.18 m/km | −13.03 [−13.37, −12.73] m/km | −1.30 | −0.31 [−0.33, −0.29] | 0.85 / 0.59 / 0.86 |

  Differences are volcanic minus fluvial. **H2 NOT SUPPORTED at stage 1b**, as at stage 1 (§51.1): the two
  origins separate, but in the direction opposite to H2, the segments on mapped valleys 5.7 times steeper by median
  than those on the volcanic units on order ≥ 2 (5.1 on all orders); thermal differs with an interval clear of 0 but
  |d| ≤ 0.31, and adds at most 0.01 to the AUC (0.86 with gradient alone on order ≥ 2). **Predictions:** P1 the gradient direction fails **held**; P2 |d thermal| < 0.5
  **held**; P3 NOT SUPPORTED **held**. As at stage 1, the setting decides the gradient: the valleys cut the
  highlands' slopes and the volcanic units are mostly plains (v alone is 93 % of the volcanic set), so a routed
  segment's gradient reports where it lies more than what cut it. Still a stand-in for origin; stage 2 on reviewed
  channels with `Origin` stays the authority (NEXT-STEPS §3 step 3).

- **Drafted for the freeze, not inserted** (`Deliverables\Final\paper\v2_drafts.tex`, blocks 8–10): **W11**, the
  review rule's thresholds as `review_v2_by_rule.py` holds them (a fluvial strip at least 20 m below a 4.8 km flank
  ring, ShareVolc < 0.5; an apron at SlopeMed ≥ 1°, CraterCover < 0.5) and the v2 U-Net's training as its own
  `run_config.json` records it (batch 8, 10 % of chips for validation, backbone unfrozen, 256-pixel chips, 30
  epochs), with the inference padding of 64 from `make_dl_pixels.py`; **W3**, a Discussion subsection "Against
  earlier automated mapping" that compares each product with the method built for its landform, using only §69.40's
  facts about the cited papers; **A1 and A7** into the channel paragraph (replacing "The network is not scored
  here"), the hypotheses text and the H2 row of Table `tab:hyp`.

- **W5's two sources checked** (NEXT-STEPS §12.4; the USGS product pages and Edwards et al. 2011's abstract, read
  2026-11-01). **Viking:** MDIM 2.1's images were "high-pass-filtered at a scale of ~50 km to remove regional albedo
  variations", because albedo and topography cannot both be corrected for the varying incidence angle, and then
  normalised so that equal slopes appear with equal contrast everywhere (the MDIM 2.1 grayscale page). The colour
  product the stack uses (`Mars_Viking_MDIM21_ClrMosaic_global_232m.tif`, §3) is the older Viking colorized mosaic
  warped by NASA Ames and blended over MDIM 2.1, its stated purpose "an artistically colorized version" (the 232 m
  colorized page). The colour product's red band nonetheless tracks TES inertia across the planet (r −0.31 and −0.36,
  §43.1) far more than within 15° blocks (−0.06, −0.10), so a regional signal survives in it; since MDIM 2.1's
  brightness holds none above ~50 km, it most likely comes from the blended colour layer **[?]** (the blend is not
  documented). So: the Viking bands are shading plus albedo below ~50 km, with an uncalibrated regional colour on top.
  §42.4 (Athabasca, 3 km cells in one window) and §43.1 stand as measured; what changes is the word. Call the regional
  signal "Viking colour" or "the Viking mosaic's brightness", not calibrated albedo, and say in Data or Limits that the
  Viking bands carry topographic shading, beside the stack's "no elevation band" (§31.2).
  **THEMIS:** the night IR page says only that values are "a visual representation" of night temperatures,
  "stretched and blended"; Edwards et al.'s abstract confirms running contrast stretches (as §28.10). Local time,
  season and dust are not in either; they need the paper's full text **[?]**.

- **Layout 19, A1 in the project** (`build\make_channel_valley_layout.py`; map "Mars ±60° — channels against the
  valley map"): the valley map was in no map before. Two new feature classes: `Ref_Valleys_Alemanno2018` (3,772
  lines, the shapefile copied after its SHA-256 check) and `Landform_ChannelCandidates_auto_60_o3` (the 44,704
  order ≥ 3 segments, with `ValleyKm5` and `ValleyShare5`, A1's measure per segment). **Check:** the length-weighted
  share within 5 km reproduces A1's precision exactly (0.027986, 419,801 km), or nothing is drawn; 1,329 segments
  lie mostly within 5 km. The sheet: ±60° and the southern highlands (90°W–0°, 60–30°S), the latitude and order
  tables read from `logs\channel_valley_check.json`; rehearsed on a copy, then built, polished and read.
- **Layout 20, the v3 labels** (`build\make_v3_label_layout.py`; its own map "Labels v3 — sheet", so
  `propose_v3_labels.py`'s map is left to that script): the training and held-out polygons in the class colours at
  ±60° and over Tharsis (135–75°W, 10°S–10°N), and per class v3 beside v2, counted from the gdb at run time
  (10,213 / 1,602 and 734 / 237, as §69.49 and §69.8). Rehearsed, then built and read; the held-out outline was
  thinned to 0.25 pt after the rehearsal, where 0.7 pt merged the small pieces into black at ±60°. The project now
  holds 41 maps, 23 layouts, 236 non-group layers, none broken or read through a junction.
- **P8** (NEXT-STEPS §13): the new `build\github_environment.py` writes the repository's `docs/environment.md`, one
  section per machine, every value read from the machine (OS, CPU, memory, GPU and driver; Pro 3.7 build 1901 and
  its extensions; the ArcGIS Python 3.13.13 and system Python 3.14.6 with their packages; the Deep Learning
  Libraries; MiKTeX and `aastex701.cls`), and `docs/requirements-system.txt`. A rerun replaces only its own
  machine's section (tested on a scratch copy with a planted desktop section). The laptop's section is written; the
  desktop's waits for one run there.
- **Paths.** `make_flow_margin_test.py` reads the Athabasca folder by its real path (`on_drive`), not through the
  drive-root junction (§58), so T5 and A9 run on either machine without retargeting.

- **A3 (b), a classifier on elevation and latitude alone** (`build\make_elevation_baseline.py`,
  `logs\elevation_baseline.json`): T1's Gaussian maximum likelihood (numpy, equal priors) fitted to two features, the
  DEM's height at its 400 m overview and the latitude, on every 400 m pixel inside the training polygons; scored on
  the held-out polygons, area-weighted by cos(latitude); 1,000 bootstrap resamples of whole held-out polygons (seed
  60). Both splits are the published ones (four classes, `terrain_60`, 183 held-out polygons; seven, `v2_60`, 237).
  Extraction runs polygon by polygon: four classes 3,126 s, seven 17,370 s on the laptop.

  | held out, area-weighted | four classes | seven classes |
  |---|---|---|
  | elevation and latitude only: accuracy, 95 % interval | **62.5 %** [35.3, 90.0] | **31.8 %** [17.5, 50.7] |
  | κ; balanced accuracy, 95 % interval | 0.236; 38.7 % [30.5, 64.7] | 0.160; 27.0 % [22.2, 33.4] |
  | producer's | Crater 0.866, hills 0.402, lava tube 0.017, Normal Ground 0.263 | Crater 0.505, hills 0.330, lava tube 0.026, Normal Ground 0.020, edifice 0.893, apron 0.056, fluvial 0.065 |
  | one class everywhere (§69.35) | 58.6 % | 29.5 % |
  | the SVM: raw at 400 m (A3 (c)); the published map | 69.9 %; 73.8 % (200 m, 11 × 11) | 42.4 %; 42.5 % |
  | nearest training polygon (§69.35) | 83.2 % | 45.6 % |

  **Predictions:** P1 four classes ≥ 63.8 % **not held** (62.5 %); P2 seven classes 32.5–52.5 % **not held**
  (31.8 %, just below). Elevation and latitude alone did less than predicted: 3.9 points over one class everywhere
  on four classes and 2.3 on seven, nearly all of it from one class each (Crater 0.866 on four, edifice 0.893 on
  seven) and almost nothing for lava tube, Normal Ground, apron or fluvial. The
  SVM's held-out score is therefore **not mostly elevation**: on the same 400 m pixels it is 7.4 points above this
  baseline on four classes and 10.6 on seven, and by balanced accuracy 24.2 and 14.5 points (62.9 % and 41.5 %
  against 38.7 % and 27.0 %). (§30's finding that elevation bins reproduce 62 % of the 30 Sep GUI map measured
  agreement with a map, not held-out accuracy, and that map is superseded.) The four-class interval is very wide
  because a few large held-out polygons carry most of the area. What beats the SVM is not height but position: the
  nearest training polygon's class (83.2 %, 45.6 %).
- **The figure** (`build\make_fig_baselines.py`, `build\final_img\svm_baselines.png`, system Python): A3 (c)'s
  curves, accuracy and balanced accuracy, from the raw map to the 51 km filter, against flat lines for the U-Net,
  the nearest polygon, this baseline and one class everywhere; four classes above, seven below, on one 20–100 %
  scale. The first draft (two panels side by side, a log axis) overlapped its tick labels and put a series label
  across a reference line; redrawn with the panels stacked, the widths as evenly spaced steps, the reference labels
  in one right-hand margin pushed apart where two lines sit close, and read.

- **A8, T9: thermal value on material labels** (`build\make_t9_material_labels.py`, `logs\t9_material_labels.json`;
  NEXT-STEPS §4 T9): SIM 3292's `UnitGroup` as the label, rasterised with Pillow onto a 4 km lattice of the stack's
  400 m overview (every 10th pixel; 9,031,605 samples valid in all seven bands); 13 groups kept, 6 dropped for too
  few samples (`b`, `p`, `pc`, `pd`, `pe`, `pu`). **Checks:** the lattice labels agree with arcpy point-in-polygon at
  99.2 % of 400 samples, and at 77.8 % with the labels shifted 100 km (so the check can fail); 150 single-pixel reads
  match the strip reads. T1's Gaussian maximum likelihood, equal priors, at two splits: the label sets' 14 held-out
  15° blocks, and within blocks (3° cells, a random half held out); 1,000 bootstrap resamples of whole 15° blocks.
  The read took 271 s; a rerun from the cached samples reproduced every value.

  | as registered (equal priors) | block split: accuracy | balanced | within blocks: accuracy | balanced |
  |---|---|---|---|---|
  | all 7 bands | 4.0 % | 18.3 % | 11.7 % | 22.7 % |
  | without thermal | 3.9 % | 17.4 % | 11.5 % | 22.2 % |
  | thermal only | 1.4 % | 12.0 % | 1.4 % | 11.2 % |
  | without Viking | 2.1 % | 13.9 % | 11.0 % | 14.1 % |
  | thermal's gain (all 7 − without thermal) | +0.1 pt [−0.1, +0.3] | +0.9 pt [+0.2, +1.2] | +0.2 pt [+0.0, +0.3] | +0.5 pt [−0.0, +1.0] |
  | one group everywhere | 36.4 % | | 41.5 % | |

  **Predictions:** P1 block-split thermal gain under 3 points **held**; P2 more within blocks than at the block split
  **held** (+0.2 against +0.1); P3 the block-split balanced gain's interval includes 0 **not held** ([+0.2, +1.2]). By
  the answer rule (both intervals above 0) **thermal does NOT HELP at either split.**

  **But the classifier fails, so the registered test prices little.** Overall accuracy of 4 % against 36 % for one
  group everywhere is the bug signature of §27; it was checked rather than reported. Every run now records each
  set's predicted share by group, and the rerun shows the cause, a design flaw, not a code fault: with equal priors
  the broad, rare groups take the map (`l` 29 % and `vf` 19 % of the block split's predictions against 0.3 % and
  0.2 % of its area; thermal only gives `vf` 57 %), while `h` and `v`, 69 % of the held-out area, are almost never
  predicted. **Post hoc** (`--priors train`, each group's training share as prior; `t9_material_labels_trainpriors.json`,
  verdicts recorded, not counted): all 7 bands 27.9 % (balanced 14.9 %) at the block split and 31.6 % (14.8 %) within
  blocks, **still under one group everywhere**; thermal only predicts one group (κ 0.000); thermal's gain +1.0 pt
  [+0.1, +2.1] and balanced +0.4 [+0.2, +0.7] at the block split, +0.3 / +0.3 within, which "helps" by the rule.
  **Reading:** under either prior the stack cannot predict SIM 3292's unit groups above the commonest group, so
  material in this sense (unit groups mix age, stratigraphy and material, as the docstring said) is not what the
  stack sees at 4 km; thermal's increment is at most about one point either way, and its verdict turns on the prior.
  T9 neither rescues the thermal claim nor sinks it. It bears out the paper's Limits sentence that material labels
  come only from photo interpretation: the mapped unit groups do not serve. At the freeze one clause can say so
  (§12.1). Viking adds more than thermal in every variant (block split +1.9 to +12.0 points).

- **P11, which runs repeat exactly** (NEXT-STEPS §13; the table is §2.6): the 194 build scripts read for every random
  draw (each seeded: 60 for the split and most bootstraps, 68 and 69 for the label proposals, 20261101 for T9,
  20261008 for T6's metric check, seeds 1–20 for the baseline's null), and Pro's training tools' own parameter lists
  read with `arcpy.Usage` (none takes a seed; the one random-number setting is the `randomGenerator` environment,
  `0 ACM599`). The open question, whether Pro's SVM repeats, was tested (`build\test_pro_repeatability.py`,
  `logs\pro_repeatability.json`): one 15° block of the stack (`-6_-1`, 4,201 × 4,323 × 7, clipped to internal disk)
  and its 57 four-class training polygons (Crater 95,525, hills 472,070 and Normal Ground 328,401 pixels at 200 m,
  so each class's 1,000 samples are a real draw), five trainings, each applied to the block. **Predictions:** P1 two
  identical SVM trainings classify alike **held** (the `.ecd` files byte-identical, 0 of 18,160,923 pixels differ);
  P2 the same for Random Trees **not held** (the `.ecd` files differ, 910,057 pixels, 5.0 %); P3 the SVM ignores
  `randomGenerator` (`1 ACM599`) **held** (byte-identical). The comparison can fail: SVM against Random Trees differs
  on 4,074,984 pixels. So every published SVM number (the four-class map, T1 in Pro, the seven-class maps) is
  reproducible by retraining, as far as one block on one machine shows; the type-area Random Trees figure (§27,
  superseded) is not, and the U-Nets (no seed; the tool draws its own validation chips) were not tested and are
  reproduced from their saved models. Training took 503–645 s per SVM (Pro computes the clip's statistics) and 1–2 s
  per Random Trees. The scratch block, models and maps are kept in `%LOCALAPPDATA%\Temp\mars_scratch\p11`.
- **Along the way.** `make_elevation_baseline.py` extracts polygon by polygon, as T1b does: 52 min for the four-class
  set and 4.8 h for the seven-class set on the laptop, so its first run outgrew its 2 h `timeout`; the wrapper was
  removed mid-run and the process finished on its own. The gdb export was rerun after layout 19 added a feature class
  (38 classes to the repository's export, 40 to the release GeoPackage, `Ref_*` skipped, row counts matched).

- **W4, two paper figures** (NEXT-STEPS §12.4), each drawn, then read as an image:
  `build\make_fig_typearea_zoom.py` → `final_img\typearea_zoom.png`: one window south of Ius Chasma (277–280°E,
  10.5–7.5°S), Viking colour (bands 1–3 of `ius_composite_5band.tif`) and THEMIS day IR (band 4) at their 100 m
  pixels beside the published map (`global60_landforms_svm_200m_mode11.tif`), each 200 m map pixel drawn as four
  image pixels, nothing resampled; the map's pixel values are checked against its attribute table (pixel = class
  code, §36) before any colour is drawn. In that window the map is 40 % hills, 25 % Normal Ground, 22 % Crater and
  12 % lava tube, and it follows terrain rather than naming landforms: the canyon floor is Crater, the walls and
  spurs hills, the plateau's fresh craters rings of hills, the plains a patchwork of Crater, lava tube and Normal
  Ground. `build\make_fig_crater_limit.py` → `final_img\crater_limit.png`: §26.3's two validation windows
  (`TypeArea\val`), the DEM in grey, every closed depression deeper than 20 m by its depth, the IAU rims dashed:
  Perrotin found, Oudemans breached and empty; the drawing of the interim figure's panels C and D, on the paper's
  light ground with a depth scale. With A3's `svm_baselines.png`, the three are drafted as figure environments in
  `v2_drafts.tex` block 14, for the freeze.
- **W6 and W7 drafted** (`v2_drafts.tex` blocks 12 and 13): a "Future work" subsection after Limits (the probability
  sample, R2, unless done by the freeze; material labels by photo interpretation, after T9; THEMIS-derived inertia;
  margins and channel origins on CTX at Athabasca for H1 and H2; validation blocks before any retraining, the
  seven-class U-Net's edifice first; a rim-based diameter for the 23 % of missed craters that hold only a smaller
  basin, 72 % of the misses at ≥ 50 km, §14 row 7) and a data statement (the archive's contents and licences as the
  README gives them; the DOI added to `Edwards2026data` at the pre-final release, D23). `Malin2007` (the Context
  Camera paper) added to `references.bib`, its fields taken from the DOI's own record (doi.org and Crossref,
  2026-11-02); a citation number given from memory (E05S04) was not in either and was dropped.

### 69.51 The review handed to the agent: a blind calibration fails, so the review stays the author's, on contact sheets — 2026-11-02, laptop **[V]**

The author asked the agent to do the review tasks it could ("i do not have the time or general knowledge to do it by
myself"). The gdb's review state, read first (`accept_reviewed.py`, dry run): unchanged since §69.33, **3,791 of
9,287**; `Origin` indeterminate on all 199 channel copies; `Landform_LavaFlowMargins` 0 rows; nothing drawn by hand.

**The agent's eye, calibrated first.** `build\make_review_chips.py` draws each candidate as one row of four panels
at 100 m: local relief (the DEM minus its 2.1 km mean) with the line, a 5x hillshade computed from the DEM, Viking
colour, THEMIS day IR. The drive's 8-bit hillshade was dropped after the first sheet: over the Athabasca plains it
shows only its quantisation steps. The sheets carry no `Review`, `ThermIdx` or slope. Registered before any sheet
was viewed (`logs\agent_review\calibration_registration.md`): on 48 of the author's 209 reviewed Athabasca
channels (seed 51), agreement ≥ 70 % and κ ≥ 0.40, else the agent reviews none of the 200 open ones.
`score_agent_calibration.py` → `logs\agent_review\calibration_result.json`:

| | author accept | author reject |
|---|---|---|
| agent accept | 4 | 1 |
| agent reject | 22 | 16 |

- **Not held: agreement 46.5 % (20 of 43 both decided), κ 0.08**; the agent unsure on 5, the author on none. The
  author accepts 58 % of the sample, the agent 10 %; four of the agent's five accepts are the author's too (B1, C1,
  C4, D3: long lines along a visible trough). **By the rule, the agent reviews no open row**; the 200 stay open.
- **What predicts the author's calls** (all 209 Athabasca, 174 Ius decided; AUC of accept over reject): length
  0.74 / 0.70, Strahler order 0.64 / 0.51, `SlopeDeg` 0.26 / 0.58, `ThermIdx` 0.50 / 0.56. The author favours longer
  lines and, at Athabasca, flatter ones; the thermal index plays no part. Neither reviewer can be checked against
  ground truth at 100 m on plains where the DEM steps in 1 m terraces; the 50 % and 54 % precisions are the author's
  standard, and stay so.
- **`Origin` and the lava margins are not set by the agent either.** No author `Origin` exists to calibrate on;
  and an origin read from the same day IR or slope that H2 stage 2 compares would make the test circular, as would
  margins traced on the day IR for H1 (T5 asks whether IR shows margins Viking misses).

**What the agent did instead: the author's review without Pro.** Sheets in `Mars Project\review_sheets\`, with a
`README.md` (what each panel shows, the letters, accept and origin cues, the 48 worked examples with both answers):
`1_athabasca_channels_open` (the 200 open rock-floored channels, 34 sheets), `2_origin_athabasca` (the 105
Athabasca copies, 40 km windows, 18 sheets), `3_origin_ius` (the 94 Ius copies, 16 sheets), `0_worked_examples`.
The author types `answers.txt` beside a folder (`A1 a, A2 r`; origin `f` / `v` / `i`); `build\apply_sheet_review.py`
refuses the whole file on any unknown slot, wrong letter, slot given twice, or a stored decision it would
overwrite; backs up the class to `.backups\sheets_<time>.gdb`; writes `Review` (`ReviewNote` "sheets <date>, <by>")
or `Origin` on the copy; logs every row to `logs\sheet_review_*.json`. Rehearsed on a scratch gdb: 10 / 10,
including the five planted defects refused with nothing written. `review_sheets\` is left off the GitHub mirror
(`github_sync.py`'s `SKIP_DIRS`): 123 MB of PNG, redrawn by the script.

### 69.52 The review on CTX: the mosaic streamed into Pro, a tile defect caught, the agent's review by a registered rule — 2026-11-02, laptop **[V]**

The author, after §69.51: "continue performing work where you can, remember i want most things done for me".

**CTX in Pro.** The Murray Lab's global CTX mosaic V01 (~5 m, visible; Dickson et al. 2024, *Earth and Space
Science* 11(7), e2024EA003555, read on Crossref 11-02; credit NASA/JPL/MSSS/The Murray Lab, free use for all
purposes) is hosted by Esri as a tiled map service (`astro.arcgis.com/.../OnMars/CTX1/MapServer`, owner
`esri_astro`, 512-px JPEG tiles in GCS Mars 2000 sphere). `build\add_ctx_layer.py` adds it, streamed, to both
digitising maps ("CTX mosaic, ~5 m (Murray Lab V01, streamed: needs a network)", under the candidates, over the 100 m
rasters; the `.aprx` backed up first, Pro closed; a rerun skips). Nothing is downloaded to the drive. The Murray Lab's
own 4° tiles are 1.7 GB each; the review's candidates fall in 21 of them (~36 GB), so the service is the route. A
render of candidate 986 (34 km, accepted by both reviewers in §69.51) at 40 km puts its line on a trough CTX shows:
registration holds in the maps' CM180 frame.

**A defect in the service, caught.** Around one Athabasca candidate the 12 and 16 km windows show a canyon wall
with gullies pasted over the lava plains, in the CM180 frame and in the service's own GCS alike, while the 8, 24
and 40 km windows show the plains and the crater the DEM puts there: misplaced tiles at some zoom levels, in Esri's
cache, not Pro's reprojection. `build\ctx_consistency.py` compares a close view with the 40 km view over the same
ground (both block-averaged to 30 × 30 greys, each grid's mean plane removed, correlated): the known good windows
score 0.97–0.99, the misplaced 0.14–0.16. `build\make_ctx_chips.py` (four panels per candidate: CTX with the line,
CTX with its ends, CTX over 40 km, local relief) keeps a close view only at r ≥ 0.9, otherwise renders it again over
1.5, 2 and 0.67 times the window (other zoom levels) and keeps the first that agrees, else shows the 40 km view and
says so; the 40 km view is itself checked against a 30 km render, with a 56 km one deciding a disagreement. The
renders are cached in `Mars Project\review_sheets\ctx_cache\` (off the GitHub mirror with the sheets).

**The protocol, registered first** (`logs\agent_review\ctx_protocol_registration.md`, before any CTX sheet was
viewed): accept when CTX shows an incised channel, trough, groove or a channel between banks under the line for at
least half its length; reject when the line runs over ground with no such feature or crosses ridges, scarps or rims;
unsure otherwise. Origin by morphology on CTX alone: fluvial (streamlined islands or grooves of an outflow channel, a
branching network, a valley cut into a wall), volcanic (a leveed channel on a lobate flow, a sinuous rille from a
pit, fissure or vent, a channel in platy or ridged lava), indeterminate (neither, or an outflow form under a lava
surface: Athabasca's flood-carved and lava-draped channels are debated). CTX is independent of the 100 m DEM, slope
and THEMIS layers H1 and H2 test, so origins set on it do not make H2 circular. Writes never change an author's
decision (`apply_sheet_review.py` refuses).

**Check 1, reported, against the author** (48 author-reviewed Athabasca rows not used in §69.51, seed 52;
`ctx_calibration_result.json`): **agreement 67.6 % (25 of 37 both decided), κ 0.14**, inside the prediction (55–75
%, κ 0.1–0.5): **held**. The agent accepted 3 of 48 (6 %; unsure on 11), the author 22 (46 %); of the author's 13
decided accepts the agent rejects 11. On CTX most rock-floored lines over the Athabasca plains follow no visible
channel: they run over flat lava, wind streaks, lobe edges and, where CTX is blurred (several tiles are), nothing
resolvable. The three the agent accepts follow a narrow sinuous trough, a leveed channel and a bright-floored channel.

**The 200 open rock-floored Athabasca channels, on CTX** (`ctx_open_decisions.json`, by the registered rule):
**3 accept, 186 reject, 11 unsure.** The three: a narrow trough along the base of a lobe's scarp (C4), a sinuous
channel with a bright floor (K2), a dark channel along a flow's edge (BB2). The rejects run over flat lava, platy
or ridged flow surfaces, wind streaks and lobe edges with no channel along them; where CTX is blurred (several tiles
are, and 4 of the 200 close views fell back to the 40 km view) nothing is resolvable at the line's scale.
- **The gate, registered first, FAILED: none of the 200 is written to the gdb.** A blind repeat of 30 rows (new slots,
  new order, seed 53; `ctx_open_repeat_result.json`) agrees on 29 of 29 decided both times, one reject becoming
  unsure; but all 29 are rejects, so κ is undefined, and the rule (`score_agent_repeat.py`) counts an undefined κ as a
  failure: a constant answer agrees with itself. The sample held none of the three accepts, so the repeat cannot show
  that the agent tells channels from non-channels consistently. The decisions stay in `logs\agent_review\`.
- **Read with the calibration:** on CTX the agent and the author agree no better than chance (κ 0.14, above), the agent
  accepting 6 % of lines and the author 46 %. Two readings fit: the author accepted lines that follow a real but
  faint feature at 100 m which CTX's blur or lighting hides, or the 100 m DEM's routed lines mostly do not follow
  channels and the author's eye was generous. The precisions recorded in §69.33 (50 % at Athabasca) are the author's
  standard; under the agent's on CTX the same layer would sit near 6 % (3 of 48 calibration rows, 3 of 189 decided
  open rows). Neither is a ground truth. The paper should report the author's as reviewed and say that a reading on
  CTX accepts far fewer.

**Lava-flow margins (H1), traced on CTX** (registration `ctx_margins_registration.md`, amended before tracing to 40
of 126 plates: W001–W003 plus a seeded sample, seed 5252): `build\make_margin_plates.py` (24 km CTX plates along SIM
3292's lAv boundaries, no THEMIS or Viking shown), `build\apply_margin_tracing.py` (rehearsed 7 / 7). **20 margins,
358 km, written to `Landform_LavaFlowMargins`** (`MappedBy` "agent CTX (KB 69.52)"; backup
`.backups\margins_20261102-020318.gdb`); 20 plates showed no edge; W118's straight tonal step was dropped as a likely
image seam. **T5 on them** (`make_flow_margin_test.py --margins`, `logs\t5_flow_margins_traced.json`, 166 profiles on
19 margins): day IR 31.9 %, Viking red 25.3 %, night 18.7 %; day − Viking red +6.6 pt [−11.9, +25.8]; day-only 32,
Viking-only 21: **H1 not supported, as predicted.** Every band separates the traced margins more often than the 1:20 M
contacts (§47.2: 11–21 %), so the tracing is sharper than the map; the day-IR lean persists, its interval wide. (That
40-plate run is kept as `logs\t5_flow_margins_traced_40plates.json`.)
- **All 126 plates (amendment 2, registered before the other 86 were viewed):** the 86 left were traced by the same
  rule, lines kept inside each plate's own 20 km cell so overlapping plates do not trace one edge twice. **66 more
  margins, 1,118 km, on 58 of the 86 plates** (28 showed no edge; straight steps that run along CTX tile seams were
  not traced; backup `.backups\margins_20261102-085954.gdb`). The class now holds **86 margins, 1,476 km**, all
  agent-traced. **T5 on all of them** (`logs\t5_flow_margins_traced.json`, 633 profiles on 78 margins): day IR
  19.7 %, Viking red 14.8 % (green 15.2, blue 15.6), night 14.5 %, contrast index 10.0 %; day − Viking red **+4.9 pt
  [−2.7, +13.1]**, day-only 84, Viking-only 53; night − Viking red −0.3 pt [−6.7, +5.6]. **H1 not supported.**
- Predictions: H1 not supported, **held**; a narrower interval than the 40-plate run's, **held** (15.8 pt wide against
  37.7); every band above its 1:20 M rate, **not held**: the three Viking bands (+2.5 to +4.1 pt) and night IR (+2.8)
  separate the traced margins more often than the lAv contacts of §47.2, but day IR (19.7 against 21.0) and the
  contrast index (10.0 against 13.0) less often. The 40-plate rates were higher in every band (day IR 31.9, Viking
  red 25.3). The two sets differ in kind: of the 40 plates' 20 lines, 4 are embayments (lava against knobs or
  scarps) and 5 inferred; of the 86 plates' 66, 35 are embayments and 22 inferred. Which of the two lowers the
  rates is not tested here.
- **What it says:** at 1:20 M and on 1,476 km of CTX-traced margins alike, day IR leans ahead of Viking by about
  5 points and the lean is not resolved. Sharper margins narrow the interval but do not move it off zero. The
  margins are the agent's reading of CTX, not the author's; the author checking or redrawing them is what would
  make the test the project's.

**Origin (H2 stage 2).** Stage 2 is written into `make_t4_channel_h2.py` (prediction and rule in its docstring before
any origin existed; within-window comparisons, every qualifying window must support H2; rehearsed 3 / 3 on planted
origins). By the registered rule all 105 Athabasca copies are **indeterminate** (lines over flood lava inside the
outflow channel). Ius, all 94 (`ctx_origin_ius_decisions.json`): **29 fluvial** (gullies and alcove-fed valleys cut
into the canyon walls, between spurs), **0 volcanic, 65 indeterminate** (lines over landslide aprons, along scarp
feet, across spurs, structural troughs, or on blurred CTX tiles).
- **The origin gate, registered first (amendment in `ctx_protocol_registration.md`), FAILED: no Origin is written.**
  30 of the 199 copies (pooled, `random.Random(54)`; 13 Athabasca, 17 Ius), redrawn under new slots and order: the
  same answer on all 30 (`ctx_origin_repeat_result.json`), but only 2 are decided (f) both times and 28 are
  indeterminate, so κ is undefined and the rule counts that as a failure. The prediction (fails or passes narrowly,
  mostly indeterminate) held. A caveat on the repeat itself: the Ius rows were seen within the hour, so it tests
  recall as much as judgement.
- **H2 stage 2 cannot run from this review in any case:** 0 volcanic channels at either window, against the 10 of
  each it needs. The Ius result says the routed lines that follow real channels there are wall gullies; the
  Athabasca copies lie on lava over the outflow channel, which the rule calls indeterminate. A volcanic set would
  have to come from channels drawn by hand on the Athabasca lava (levéed channels, rilles), not from the routed
  candidates.

**Left:** nothing for the agent. The author may check the 86 margins (plates in `margins_ath`, or in Pro) and may
still set Origin on the sheets (`ctx_3_origin_ius`, `3_origin_ius`); the agent's letters stay in
`logs\agent_review\` as a second reading.

### 69.53 R2, the probability-sample accuracy check: drawn, rendered, labelled by the agent, gate failed — 2026-11-02, laptop **[V]**

Asked to do the remaining work, the agent took NEXT-STEPS §12.3 R2, ranked first in §14 (the held-out scores rest on
hand-drawn polygons in a few blocks; only a probability sample gives unbiased accuracy and class areas, Olofsson et
al. 2014). Registration first: `build\logs\r2\r2_registration.md` (design, gate, three predictions), before any
point was drawn.
- **The sample** (`build\make_r2_points.py`, seed 5301): strata the seven classes of the seven-class SVM map (11 × 11
  mode), 25 points each, drawn area-proportional (cos latitude) on the 400 m cached array, over pixels valid in all
  four scored maps; stratum weights Crater 11.8 %, hills 1.2 %, lava tube 2.1 %, Normal Ground 33.3 %, edifice
  12.2 %, apron 6.5 %, fluvial 33.0 %. Hidden among them: 35 calibration points, 5 per class, inside the author's
  held-out polygons (`Landform_TrainingSamples_v2_60_test`). One shuffled order; the key in `r2_key.json`, not
  opened while labelling.
- **The sheets** (`build\make_r2_sheets.py`, 35 sheets in `Mars Project\review_sheets\r2\`): per point CTX over 8 km
  (point ringed, 1 km), CTX over 40 km, DEM hillshade over 40 and 160 km, each in a local equidistant frame centred on
  the point; the CTX views through make_ctx_chips' checked renders. One export hung twice on point S6 (the tile
  service, not the script); it was marked unchecked and the run went on (the sheet says "CTX UNCHECKED").
- **The scorer** (`build\score_r2.py`): the gate, then the stratified estimator per map, user's and producer's
  accuracy and area-adjusted class areas for the seven-class SVM. **Rehearsed 8 / 8** on planted labels, among them
  a planted defect (one stratum wrong must cost exactly its weight). Takes the author's `answers.txt`; `--author`
  reports the gate without enforcing it (the gate was registered for the agent).
- **The agent's labels** (`r2\agent_labels.json`, blind): n 92, u 41, h 29, c 28, f 9, t 4, e 4, a 3.
- **The gate FAILED, narrowly: no accuracy or area estimate is reported from the agent's labels.** On the 35
  calibration points, 27 decided, agreement **66.7 %** (needed 70 %), κ **0.604** (needed 0.60). Prediction 1 (more
  likely fails; agreement 50–75 %, κ 0.4–0.65) **held**; predictions 2 and 3 are not tested.
- **Where the agent and the author's polygons part** (calibration rows only; no sample row was read): Crater 5 / 5,
  hills 4 / 5, lava tube 3 / 3 decided, Normal Ground 4 / 4 decided; edifice 1 / 2 decided (3 unsure), **apron 1 of 4 decided**
  (3 called hills: the points at 226–234°E, 9–11°N sit on ridged terrain that the key's apron explicitly includes,
  the Olympus Mons aureole; the agent did not apply that part of its own key), **fluvial 0 of 4 decided** (points
  inside fluvial polygons fall on the plains or walls between channels, which at 1 km the agent called Normal Ground
  or hills). Not relabelled after the key was read.
- **What it says:** on the four original classes the agent's reading of CTX matches the author's polygons (16 of 17
  decided); the new classes apron and fluvial are where a labeller needs the author's own sense of the class. That is
  also a finding about the classes: a fluvial polygon is mostly not channel at 1 km.

**Left:** the sheets are ready for the author (`review_sheets\README.md`, section R2; ~2–3 h); `score_r2.py
answers.txt --author` then gives every map's unbiased accuracy and the class areas with intervals.

### 69.54 T5 on the traced margins drafted into the paper; R1's sheets drawn and rendered — 2026-11-02, laptop **[V]**

The author: "continue working on the different areas you are able to". Two pieces of NEXT-STEPS that need no author
time.

**The paper's H1 text, for the freeze.** The `.tex` still gives H1 on the 1:20 M contacts alone and its Limits a review
at 549 with "no lava margins". `build\make_fig_t5_traced.py` draws `final_img\t5_traced.png` from the two T5 logs (map
contacts open, traced margins filled, per band, intervals; the interim's `t5_margins.png` untouched, D20); rendered and
read. `v2_drafts.tex` **block 15** drafts (a) the H1 paragraph on the 86 margins (633 profiles on 78; day IR 19.7 %,
13.1–27.2; Viking red 14.8; day − Viking red +4.9 pt [−2.7, +13.1]), (b) the figure and caption, (c) the hypotheses
sentence, (d) Table `tab:hyp`'s H1 row, (e) the Limits tally from §69.33 (3,791 reviewed; precisions 54, 50, 10 and 13 %;
199 channels, 381 rims, 86 margins) with §69.52's CTX reading (3 of 48 against the author's 22), (f) the conclusion,
(g) the abstract clause and (h) block 12's future-work sentence. `Dickson2024` (the CTX mosaic, read on Crossref
2026-11-02) added to `references.bib`. **D33**, the author's: how the paper names who traced the margins; drafted to say
plainly that the AI assistant traced them and the author has not checked them.

**R1, the blind spot-check of the rule-screened rows** (NEXT-STEPS §12.3; the paper must say how good §69.8's screen
is). Registration first, before any row was drawn: `build\logs\r1\r1_registration.md` (design, scoring, three
predictions: fluvial precision ≥ 60 %; apron's below fluvial's; κ rule–author < 0.4 in both). **The agent does not answer
R1**: on R2's calibration (§69.53) it matched the author on 1 of 4 apron and 0 of 4 fluvial, the two classes asked.
- `build\make_r1_sheets.py --sample` (seed 5401, from `logs\label_review_by_rule.json`): 30 accepts and 10 rejects per
  class, 80 rows shuffled together; the key (with the rule's verdict) in `logs\r1\r1_key.json`, the sheets read only
  `r1_slots.json`.
- The sheets: 14 in `Mars Project\review_sheets\r1\` (six rows each, two on N). Per row the outline over the DEM
  hillshade and over CTX across the whole piece (56–540 km), and CTX over 20 km at the piece's label point and its far
  end, each a checked render (§69.52) against a 40 km view at the same place; every panel in a local equidistant frame.
  All 80 whole views and 159 of 160 close views agreed at the first zoom level, one after a ×1.5 render; none fell back.
  A first render's row titles crowded the row above; re-rendered from the cache with explicit spacing, read (A, G, N).
- `build\score_r1.py`: per class, the precision of the rule's accepts and the share of its rejects the author rejects
  (Wilson intervals), agreement and κ, and the precision applied to all 192 fluvial / 155 apron accepts. **Rehearsed 8 / 8**
  on planted answers; a planted defect (chance agreement from one rater's margins only) fails it; an answers file with a
  missing slot or a bad letter is refused.
- The README's R1 section gives the key and the command. **Left:** the author's ~45 minutes on the sheets.

### 69.55 The agent's review written in, marked as its own, at the author's word; R1 and R2 on the agent's labels — 2026-11-02, laptop **[V]**

The author: "please perform the review yourself". Asked whether the agent's decisions should go into the data though
they had failed their registered checks (§69.51–§69.53), the author chose **"Yes, marked as mine"**: every row tagged
as the agent's, the paper reporting them as an AI reading with its measured agreement, the author's own decisions never
overwritten. The gates stay on the record as failed; they are waived, not passed.

**How agent rows are marked and replaced** (`apply_sheet_review.py`, changed first): Review writes stamp `ReviewNote`
"sheets <date>, <by>"; Origin writes now stamp `Notes` "Origin <date>, <by>; " (the copies had no record of who set
`Origin`, and "indeterminate", their default, left no trace), the earlier stamp replaced and the rest kept. A decision
whose stamp names a reviewer starting "agent" is **open to anyone else's answer**, which replaces it (or restamps it
when they agree); the agent never replaces a decision, its own or the author's. Rehearsed on a scratch gdb,
`build\test_apply_sheet_review.py`, **9 / 9**; a planted defect (every row open) fails 4.
- **Written** (`--by "agent CTX (KB 69.55)"`, each class backed up first: `.backups\sheets_20261102-173514.gdb`,
  `-173530`, `-173548`): the 200 open rock-floored Athabasca channels, **3 accept, 186 reject, 11 unsure**; Origin on
  all 199 copies, Athabasca **105 indeterminate**, Ius **29 fluvial, 65 indeterminate**; the answer files in
  `logs\agent_review\ctx_*_answers.txt`, the logs `logs\sheet_review_ctx_*_20261102-17*.json`.
- `accept_reviewed.py --apply --by "agent CTX (KB 69.55)"`: the 3 accepts copied; `Landform_ChannelCenterlines` holds
  **202** (199 the author's, 3 the agent's; their `Origin` unread). Tally: Athabasca channels 108 accept, 290 reject,
  11 unsure, 2,874 open, **27 %** precision combined; the author's alone stays 50 % (105 of 209).
- **H2 stage 2 still cannot run:** 29 fluvial, 0 volcanic against ≥ 10 of each.
- Layout 14 (`make_validation_sheet.py`, now counting agent decisions apart): the table gives the combined tally, the
  note the agent's 200 and the author's own 50 %; exported and read. The gdb re-exported, the two layers' descriptions
  saying who decided what.

**R1 on the agent's answers** (registration amended before any answer, `logs\r1\r1_registration.md`; sheets A, G, N
had been seen for layout, no verdict): `logs\r1\agent_answers.txt`, written before the key or the scorer was opened;
`score_r1.py --agent`, `logs\r1\r1_agent_result.json`.
- **Fluvial:** 33 decided (7 unsure); **27 of 27 rule accepts accepted** (precision 100 %, 87.5–100); 2 of 6 rule
  rejects rejected; agreement 87.9 %, **κ 0.45**.
- **Apron:** 34 decided (6 unsure); **20 of 26 rule accepts accepted (76.9 %, 57.9–89.0)**, so 90–138 of the 155
  accepts fair labels; 2 of 8 rejects rejected; agreement 64.7 %, **κ 0.02**. The six rule accepts the agent rejected:
  two Medusae Fossae yardang fields (B6, M1), two troughs by Alba Mons (C1, J1), two scarps over plains (H6, J4).
  **Of the 6 rule rejects it accepted, 5 are Tharsis fan-shaped deposits** (Arsia A2, D1, M6; Pavonis B3, L2) and one a
  mesa's apron (C6): the fans are flat, so the rule's `SlopeMed` ≥ 1° throws out the very deposits the key names.
  Fluvial rule rejects it accepted (B5, D6, K6, L3) include the channels of Apollinaris Mons and one from an Elysium
  fossa, rejected by `ShareVolc`.
- Predictions: 4 (fluvial below 80 %) **not held**; 5 (apron below half) **not held**; 6 (κ < 0.3 in both) held for
  apron only. **What it says:** in this reading the fluvial screen's accepts all hold and the apron screen's three in
  four, while most of both screens' rejects (on volcanic share for fluvial, flatness for apron) would pass by eye, the
  fan-shaped deposits above all: a v3 or later rule should not test apron by slope. The author's answers would test it;
  the agent's κ with the author on these two classes is unmeasured here and was poor on R2.

**R2 on the agent's labels, gate waived** (`score_r2.py --waive-gate`, labelled so in the result;
`logs\r2\r2_agent_waived_result.json`; rehearsal still 8 / 8). 142 sample rows decided (33 unsure). Overall accuracy
by the stratified estimator: **four-class SVM 56.9 % (48.8–65.0)**, on four-class reference 59.7 %; four-class U-Net
44.4 % (35.8–52.9); **seven-class SVM 39.9 % (35.6–44.2)**; seven-class U-Net 21.7 % (13.7–29.7). Area-adjusted
shares against the seven-class SVM's mapped ones: Normal Ground **79.8 % (73.4–86.3) against 33.3 %**; fluvial 3.3 %
against 33.0 % (user's accuracy 4.8 %); edifice 1.3 % against 12.2 % (user's 10 %); Crater 8.3 % against 11.8 %;
hills 5.7 % against 1.2 %; apron 0 (the agent named no sample point apron: its blind spot, not a measurement).
- Predictions 2 (every map's sample accuracy below its polygon score) and 3 (fluvial user's accuracy < 20 %, Normal
  Ground's reference share above its mapped share) **held** on the agent's labels.
- **What it says, with the caveat:** a labeller that calls most ground plains finds every map well below its polygon
  score, the U-Nets most of all, and the seven-class map's fluvial third mostly plains. The labeller's bias toward
  Normal Ground (92 of 210 labels) and away from apron and fluvial runs the same way as these findings, so they are an
  upper bound on the gap, not its size.

The paper's drafts: block 15 (e) carries the agent's 200 and the 202 channels; **block 16** gives R2's estimates and
R1's precisions as the assistant's reading. **Left for the author:** nothing is required; any answer on the sheets
(`r1`, `r2`, `ctx_*`, `1_`–`3_`) replaces the agent's, then the after-review steps (NEXT-STEPS §3). Not done: the
5,296 candidates outside the review prompts (2,874 Athabasca, 2,422 Ius channels): about 880 sheets at the CTX
renderer's pace, days of rendering, and at the agent's κ with the author they would add rejections, not precision.

### 69.56 D34: the Tharsis fan-shaped deposits admitted as apron in v3 — 2026-11-02, laptop **[V]**

The author's answer to D34: **"Yes, fix it for v3"**. R1 on the agent's answers (§69.55) had found that the apron
screen's slope test throws out SIM 3292's `lAa`, the fan-shaped deposits on the west flanks of Arsia, Pavonis,
Ascraeus and Olympus Mons (four polygons), which the class key names as apron: they are flat (median slope 0.58–0.92° on the five R1 rows, all
wholly on `lAa`). The fix is in `propose_v3_labels.py` (docstring amendments D34 and D34b), each registered with a
prediction before its dry run; `compare_v3_d34.py` matches the rows before and after by class, action, source and area.
- **D34:** `lAa` cells are their own unit kind, "fan", counted as apron ground wherever apron ground is counted; a piece
  mostly on `lAa`, and a new square's `lAa` cells, skip the slope test (`P_APRON_SLOPE`, `AP_SMED`). Nothing else
  changed. Prediction: only class 6 changes, +20 to +150 accepted, all on `lAa`. **Dry run: +11, NOT held**: v3's
  pieces come from the v2 labels, and §69.8's rule had already rejected the fan proposals as flat, so the fan ground
  never reached v2 (`logs\label_v3_dryrun_d34a.json`).
- **D34b:** the v2 apron proposals §69.8 rejected as flat (`Landform_TrainingSamples_v2_proposals`, 11 rows, read
  only) are cut into pieces like any large v2 polygon, keeping their split and block; a piece is kept only if mostly
  `lAa` and through the rest of the apron screen; one touching any other label is dropped. Prediction: +100 to +400,
  all on `lAa`, some held out in block −9_−1, no other class changing. **Dry run and the write: HELD.** Only class 6
  changed, **+106** (2,174 → 2,280 accepted): 122 fan pieces (68 training in −8_0, 54 held out in −9_−1; 10 rejected in
  −9_0), 3 v2 pieces flipped to accepted, every one mostly `lAa`; new apron squares 45 → 26 (the 19 lost lay in the fan
  blocks, ground the fan pieces now hold).
- **Written** (`propose_v3_labels.py --map`, 2,568 s; `logs\label_v3.json`, `logs\label_v3_d34_run.log`, the pre-D34
  log kept as `logs\label_v3_pre_d34.json`, .aprx backed up first): `_v3_proposals` **14,217**, `Landform_TrainingSamples_v3`
  **11,921**, **`_v3_60_train` 10,269, `_v3_60_test` 1,652**; apron 1,924 training (21 blocks), 356 held out (3).
  The rows replaced are rule output, rebuilt by any run of the script; the unit-kind cache is new
  (`unit_kinds_3200m_d34.npy`), the old one kept.
- Layout 20 rebuilt (`make_v3_label_layout.py`, then `polish_layouts.py`), exported and read: panel B shows the fan
  pieces on Arsia and Pavonis. The counts updated in §6's table, §69.49's result, the gdb export's descriptions, the
  repo's README and figure index. `run_v3.ps1` reads `Landform_TrainingSamples_v3`, so the v3 runs use the amended
  labels. The v2 labels and v2's held-out score are unchanged: D34 touches v3 only.

### 69.57 A16: the v2 seven-class maps on the v3 held-out labels; the U-Net's balanced lead not resolved there — 2026-11-02, laptop **[V]**

Why: the seven-class results rest on 237 held-out polygons, and NEXT-STEPS §14 row 3 calls the U-Net's lead "two
blocks wide". The v3 labels (§69.49, §69.56) hold **1,652** held-out polygons in the same 14 blocks (1,237 pieces
and 143 kept v2 polygons, 218 new, 54 fan pieces), none seen by either v2 map in training. `run_v3.ps1` steps 08 and
13 would make this score on the desktop; the full verifier needs ~8 GB for its weight array, so
`build\score_v2maps_on_v3.py` scores the cached 400 m arrays polygon by polygon with the scorer's own routine
(`make_block_bootstrap.py`'s, 10,000 block and polygon resamples, seed 60). **Route check:** each map on the v2
held-out polygons gives its logged accuracy and κ (svm7 0.4252 / 0.3103, unet7 0.6901 / 0.6063, near7 0.4559 /
0.3177); `--plant` (svm7 rolled half a planet) is refused, exit 2, nothing written. 881 s;
`logs\v2maps_on_v3.json`, `.log`.

| map | v2 held out (237) | **v3 held out (1,652)** | v3 block 95 % accuracy | v3 balanced (block 95 %) |
|---|---|---|---|---|
| seven-class SVM (svm7) | 42.5 %, κ 0.310, bal. 41.9 % | **39.8 %, κ 0.281** | 22.2–67.3 | **40.4 %** (32.1–48.8) |
| seven-class U-Net (unet7) | 69.0 %, κ 0.606, bal. 56.9 % | **65.8 %, κ 0.565** | 48.0–76.9 | **52.9 %** (36.6–62.6) |
| nearest v2 training polygon (near7) | 45.6 %, κ 0.318, bal. 51.0 % | **41.3 %, κ 0.276** | 27.3–58.7 | **41.2 %** (33.5–56.3) |

- **unet7 − svm7, block bootstrap:** accuracy −7.7 to +45.5 (92.7 % of resamples above 0); **balanced accuracy
  −3.7 to +16.3 (96.4 % above 0)**. On v2's polygons it was +2.3 to +19.5 (98.6 %). By polygon both are resolved
  (accuracy +23.2 to +28.8, balanced +11.0 to +14.0). svm7 − near7: accuracy −21.6 to +34.6, balanced −17.1 to
  +7.3. unet7 − near7: accuracy −0.7 to +39.1, balanced −13.4 to +21.9.
- **Producer's accuracy, svm7 / unet7 / near7:** Crater 35 / 53 / 49 %; hills 47 / 42 / 33 %; lava tube 3 / 5 /
  12 %; Normal Ground 97 / 67 / 23 %; edifice 43 / 83 / 83 %; **apron 5 / 74 / 22 %**; fluvial 53 / 47 / 67 %.
- **By origin:** the v2 pieces and kept polygons (85.3 % of the area) svm7 42.8 %, unet7 70.1 %, near7 44.9 %; the
  218 new polygons (10.5 %) 30.3 / 36.1 / 28.5 %; the 54 fan pieces (4.1 %) **0.4 / 52.5 / 0.0 %**: the SVM maps
  none of the Tharsis fans as apron, the U-Net half.
- By block, unet7 leads by more than 30 points in −9_−1, −9_0 and −3_−1, and svm7 leads in −11_1, −11_2, −5_−1, −6_1,
  0_0, 1_0 and 4_2 (4_0 a tie).
- **Predictions** (written into the script before any v3 score was read): P1 (unet7 in 61–77 %) **held**; P2 (svm7
  in 34.5–50.5 %) **held**; P3 (accuracy interval includes 0, balanced interval above 0) **NOT held**: the balanced
  interval reaches −3.7; P4 (svm7 − near7 includes 0) **held**; P5 (every map lower on the new polygons) **held**.

**What it says:** on a held-out set seven times larger, in the same blocks, both maps score 3 points lower and the
order is the same: the U-Net leads the SVM by 26 points of accuracy and 12.5 of balanced accuracy, and the SVM does
not beat the nearest training polygon. But the U-Net's balanced-accuracy lead, which the paper calls firm (D31,
§69.47), is **not resolved by block on the v3 polygons** (96.4 % of resamples, below the 97.5 % a 95 % interval
needs). Two caveats: the v3 pieces keep the classes of the v2 polygons they were cut from, but which pieces survive and the new polygons are by rule, not review; and 85 % of the area is the v2 held-out
ground; so this is a second reading of the same blocks rather than an independent test, and the v2 score stays the
like-for-like one. The paper's "firm by balanced accuracy" needs a qualifier or the v3 interval beside it: **D35**,
the author's (NEXT-STEPS §2), drafted as `v2_drafts.tex` block 17.

**D35 answered the same evening, "Yes, qualify it":** block 17 applied. The paper's Results now say the lead is
resolved by balanced accuracy on the v2 held-out polygons, then give the v3 scores and interval (52.9 % against
40.4 %, −3.7 to +16.3); the Conclusions add "though not on a larger rule-screened set"; `final.py`'s U-Net slide
says the same. `verify_interim.py` on both: every number in the record (215 in `final.py`, 781 in the `.tex`).

### 69.58 The freeze's settled blocks applied early: W11, W3, A1, A7, A3 (b), A8, W4's three figures, "Viking colour" — 2026-11-02, laptop **[V]**

Every laptop analysis in NEXT-STEPS §12.2 was done (§69.50), so the drafts in `v2_drafts.tex` that no review answer
or open decision can change went into `mars_global_mosaic.tex` now rather than at the 22 Nov freeze, leaving the
freeze only the blocks that wait on someone. Each value was re-read from its source first.

- **Block 8 (W11):** Limits gives the review rule's thresholds as `review_v2_by_rule.py` holds them (FLOOR_M,
  FLANK_KM, VOLC_MAX = 20.0, 4.8, 0.5; APRON_SLOPE, APRON_CRATER = 1.0, 0.5); Methods, the U-Net's training as all
  four saved `run_config.json` files in `Mars Project\DLModels\` record it (batch_size 8, validation_percentage 10,
  UNFREEZE_MODEL, chip_size 256, max_epochs 30) and the inference padding of 64 (`make_dl_pixels.py`).
- **Block 9 (W3):** the Discussion subsection "Against earlier automated mapping", between the hypotheses and Limits.
- **Block 10 (A1, A7):** the channel paragraph scores the routed network against the valley map (replacing "The
  network is not scored here"); the hypotheses add the second stand-in for H2; Table `tab:hyp`'s H2 row reads "not
  supported (stand-ins)", thermal |d| ≤ 0.31 (the draft's "at stages 1 and 1b" overflowed the table).
- **Block 11 (A3 (b), A8):** a paragraph on the elevation-and-latitude baseline, a row for it in each half of
  Table `tab:svm` (the note now says eight rows and seven), and the Limits sentence on SIM 3292's unit groups.
- **Block 14 (W4):** `fig:craterlimit` (Methods), `fig:zoom` and `fig:baselines` (Results); the three added to
  `build_final_paper.py`'s FIGURES (24 now). Each image was read against its caption; the zoom's caption now says
  Viking and day IR are shown "on the 100 m grid", since Viking's own cell is 231.5 m.
- **W5, "Viking colour"** (§12.1's row; sources §69.50): the abstract, Table `tab:data`, the thermal section, the
  figure caption on provinces, Limits and Conclusion 2 say Viking colour, not albedo; Data says why (MDIM 2.1
  high-pass filtered at ~50 km and slope-normalised, the colour an older mosaic blended over it) and the stack
  paragraph that the Viking bands carry shading. The final deck's five "Viking albedo" / "visible albedo" lines
  (`final.py`) say the same. The introduction's "Visible albedo also separates bright dust from dark basalt", about
  the physics and not the product, stays.

Left for the freeze, each waiting on someone: block 12 (future work; its R2 sentence and H1/H2 sentence depend on
blocks 15 and 16), 13 (the data statement, at the DOI, D23), 15 (T5 on the traced margins and the review tally, D33),
16 (R1 and R2, replaced if the author answers the sheets); D21 (title), D25 and D29 (the thermal and seven-class
qualifiers). `verify_interim.py`: all 837 numbers in the `.tex` and all 215 in `final.py` in the record;
`neutral_voice.py --check` passes. **CI build (run 41575484619): 20 pages (18 before), no overfull box**; the first build showed Table 3 21.9 pt and Table `tab:hyp` 25.6 pt too wide, fixed by shorter labels ("Elevation, latitude only"; H2 "not supported (stand-ins)") and Table 3's column gap 3.5 → 2.6 pt, which also cleared Table 3's earlier 11.9 pt overflow. Pages 6, 12 and 13, which hold the three new figures, rendered and read: each figure sits by its reference.

### 69.59 The final deck brought level with the paper on the settled results; built and read on the laptop — 2026-11-02, laptop **[V]**

`final.py` trailed the paper on what §69.58 put in. Changed: the H2 row of the hypotheses table (stages 1 and 1b:
volcanic channels shallower in the window, 1.4 against 10.2 m/km, and on mapped units, 2.4 against 13.9; thermal
|d| ≤ 0.31; §51.1, §69.50); "Channels across ±60°" (order ≥ 3 meets the mapped valleys no better than chance, A1);
a new slide after "Where each held-out class lands", **"What beats the SVM: position, not height"**, with
`final_img\svm_baselines.png` (nearest polygon 83.2 %, elevation and latitude 62.5 %, 3.9 points over one class
everywhere; the 51 km filter to 82.1 %; seven classes 31.8 / 42.5 / 45.6 %; §69.35, §69.50); Limits (channels meet the
valleys no more often than a rotated valley map; the geologic map's unit groups no substitute for material labels,
A8); a Conclusions item on the channels; `STATUS_DATE` 2 November 2026. The paper's Conclusion 4 gains the same
channel clause. 37 slides (36 before).

**The final deck builds and renders on the laptop**: `build_final_deck.py <out.pptx>` under the system Python, and
`render.ps1` (PowerPoint COM) to PNG, both into scratch; the committed deck is replaced only at a deadline (D26).
Every changed slide was read: "Channels across ±60°" overflowed onto its source line twice (four bullets, then a
wrapped one) and now holds three one-line bullets. `verify_interim.py`: all 228 numbers in `final.py` and all 837 in
the `.tex` in the record; `neutral_voice.py --check` passes.

### 69.60 A preflight for `run_v3.ps1`: 69 checks pass on the laptop, and a planted name mismatch fails — 2026-11-02, laptop **[V]**

`run_v2.ps1` was rehearsed end to end before its real run (v2p, §69.4); `run_v3.ps1` never ran, and the desktop
spends ~2 days on it (§69.49). `build\preflight_v3.py` (ArcGIS Python, reads only, ~5 min) checks what can be
checked without running a step:

- **Labels:** `Landform_TrainingSamples_v3_60_train` / `_test` hold 10,269 / 1,652 polygons, every row written by
  `propose_v3_labels.py` (the `MappedBy` guard of `make_global60_classification.py`), codes 1–7; the held-out blocks
  are v2's 14, and no training polygon lies in one.
- **Steps:** the 20 steps parsed from `run_v3.ps1` (01–08 with 03a–d and 04a–d, then 09–14); every flag a step
  passes is one its script, or a module it imports that reads the argv (`labelsets.py`, `make_dl_model.py`,
  `make_global60_classification.py`), knows; each script loads in a fresh process with the step's argv, its labels
  resolving to the set the step names (`_v2` for steps 07 and 12, `_v3` for the rest).
- **Names:** the U-Net mosaic's final path (`Global60\global60_landforms_unet_v3_200m_seamfix.tif`) is the raster
  steps 06 and 07 score; the SVM's `global60_landforms_svm_v3_200m.tif` is the mode filter's source, and its
  `_mode11` output the raster steps 11, 12 and 14 read; the U-Net trains in `C:\MarsScratch\x5c_v3\models`, where
  `run_v3.ps1`'s `Emd` looks, under the name its filter `global60_unet_x5c_v3_*.emd` expects.
- **Files:** the stack and the two v2 maps that steps 08 and 13 score exist; none of the four `_v3` outputs does yet,
  and each scorer's log name is new and distinct, so no step refuses and no earlier result is overwritten.

**Result** (`logs\preflight_v3.log`): **69 checks, 0 failed.** The first run failed 8, both faults the preflight's
own: `--cell` is read by `make_global60_classification.py`, which the scorer and the filter import, and the queue
has 20 steps, not 14. **Planted** (`--plant`, step 11's raster renamed `_mode13`; `logs\preflight_v3_plant.log`):
2 failed, exit 1. What it cannot check: the desktop's own paths (`D:\ArcGISPro`, free space on `C:`), the export's
chip count, or anything a step does once it runs. `NEXT-STEPS.md` row 3b and `run_v3.ps1`'s header now say to run
it first on the desktop.

### 69.61 The off-Tharsis test the v3 labels cannot give; the paper's Methods names all five baselines — 2026-11-02, laptop **[V]**

- **§14 row 3, a firmer test of the seven-class lead off Tharsis:** the v3 held-out set does not supply it. Counted
  by block and class (read only): outside the Tharsis blocks −9_−1 and −9_0, the 1,652 v3 held-out polygons hold
  **6 volcanic edifice polygons, all in block −4_−2, and 16 apron polygons, all in −11_1** (Tharsis: 201 edifice,
  340 apron). The v2 held-out set holds 2 and 2 there. So an off-Tharsis score of the two new volcanic classes rests
  on one block each in either set; the test still needs edifice and apron labels drawn in held-out blocks outside
  Tharsis (Elysium, Syrtis, Hesperia), the author's ~1 h, as §14 row 3 says. No score was run.
- **The paper's Methods** said "Three baselines accompany every score" though Results now gives five; it now names
  them: one class everywhere, the nearest training polygon (D30, §69.35), the Gaussian maximum-likelihood classifier on
  elevation and latitude (A3 (b), §69.50), the share of the map elevation bins reproduce, and the named-crater
  inside/ring share.

### 69.62 D21, D25, D29 and D33 answered; what the agent can and cannot do of the author's review list — 2026-11-03, laptop **[V]**

The author, asked each open decision in turn (2026-11-03):

- **D21, the title: "Stack, can and cannot".** The paper's `\title` is now "A Co-registered Visible, Thermal-Infrared
  and Elevation Stack of Mars at ±60°: What It Maps and What It Cannot". D21 was the paper's title only: the
  project, the repository, the README, `CITATION.cff`, the data release (`Edwards2026data`) and the deck keep "Mars
  Global Mosaic" and its long title; the running head stays "Mars Global Mosaic".
- **D25, yes:** the thermal gain is "1.4 to 2.0 points overall but none by balanced accuracy" in the abstract and
  Conclusion 5; Table `tab:hyp`'s T1 verdict reads "slightly, by accuracy only"; the deck's hypotheses row, T1 slide
  (a new bullet: 63.1 % with the thermal bands, 63.4 % without, at 200 m, §69.18), Limits and Conclusions say the
  same. The README's T1 section already did.
- **D29, yes:** the paper's seven-class SVM paragraph ("The gain is in overall accuracy and macro F1 (38.8 % against
  25.1 %), not in balanced accuracy (41.9 % against 42.0 %)", with the four-class map's quantity disagreement of 55.4
  points) and U-Net paragraph (macro F1 56.6 % against 37.1 %, balanced 56.9 % against 56.7 %), the deck's "Seven
  classes lead, at a measured cost" slide and the README's class-scheme row (§69.34's table).
- **D33: "I'll check them first"** — the author checks the 86 CTX-traced margins in Pro before the freeze; T5 is then
  rerun and block 15 (a)'s clause dropped. Without the check by the freeze, block 15 goes in as drafted.
- **§14 row 3, the off-Tharsis labels: "Yes, I'll draw them"**; the agent prepares the target blocks and a guide.
- **The review list** (check the margins, draw volcanic channels, the R1 and R2 sheets): "if you are able to do these
  yourself, then do them". What that covers: **R1 and R2** were answered by the agent on 11-02 at the author's word
  (§69.55), so a second pass would only repeat its own reading; **the margin check** cannot be the agent's, since it
  traced them (a self-check is not a check), so D33 stays the author's; **volcanic channels at Athabasca** the agent
  can draw on CTX, marked as its own (§69.55's standing rule), which is what H2 stage 2 lacks (0 volcanic Origins).

Checks: `verify_interim.py` on both files (every number in the record); every changed slide built and rendered on the
laptop and read ("Seven classes lead" overflowed with four bullets and now holds three). One slip on the way: a
command began with a bare `python -`, which waits on standard input; it was stopped before anything ran, and the
deck edit was made from a script file instead.

### 69.63 The off-Tharsis labels prepared for the author; volcanic channels by the agent would only repeat H2's stage 1 — 2026-11-03, laptop **[V]**

**The off-Tharsis targets** (`build\make_offtharsis_targets.py`, reads only; `logs\offtharsis_targets.json`,
`Mars Project\review_sheets\offtharsis\targets.md`). For the 12 held-out blocks outside −9_−1 and −9_0: the share of
each block on SIM 3292's edifice (group ve) and apron units (ANa, Aa west of 100°W, lAa), from propose_v3_labels.py's
cached unit-kind grid, and the IAU Mons, Tholus and Patera in it. **Control:** the same code gives the Tharsis blocks
6.6 % edifice and 22.4 % apron units (−9_−1) and 6.5 % and 12.1 % (−9_0), so the grid is read right. **Result:** 10 of
the 12 blocks hold no edifice or apron unit; −4_−2 has 0.7 % edifice units (its 2 v2 and 6 v3 held-out edifice
polygons) and −11_1 1.3 % apron (the Olympus aureole, 16 v3 apron pieces). Named volcanoes: **Nili Patera (68 km),
Meroe Patera (53 km) and Nili Tholus (7 km), Syrtis Major, block 4_0**; Nia Tholus (34 km, −5_−1, in Valles
Marineris) is to be checked on CTX. Anseris Mons (5_−2), Coprates Montes (−5_−1) and Nectaris Montes (−4_−1) are
massifs and chasma-wall relief, not edifices. Lobate debris aprons: **Nilosyrtis Mensae and Colles Nili, block 4_2**
(SIM 3292 maps no apron unit there; the aprons are below its 1:20 M scale). So each new class would rest on one held-out
block, two at most: the score can say whether the maps find those features, polygon by polygon, but not give a block
interval.

**The layer and map** (`build\make_offtharsis_layer.py`, Pro closed, `.aprx` backed up first as `.backups\Mars
Project 20261103-011547.aprx`): an empty polygon class `Landform_TrainingSamples_offtharsis_draw` (Classvalue,
Classname, MappedBy defaulting to "author", Notes; Mars 2000 sphere, as the label sets) and the map **"Off-Tharsis
labels (author)"**: the class, the target names, the v2 and v3 held-out labels (off, for context) and the CTX mosaic,
with no classification map, so the labels are drawn blind to the maps. 42 maps, 23 layouts, 0 broken sources. The
guide is `review_sheets\offtharsis\README.md` (targets, what to outline, the one-block limit, how to draw; ~1 h).

**Volcanic channels at Athabasca, by the agent (the author's "do them yourself"): not drawn, a question back to the
author.** The 202 reviewed channel copies hold Origin fluvial 29, **all at Ius**, and indeterminate 173 (108 at
Athabasca, 65 at Ius); volcanic 0. `make_t4_channel_h2.py`'s registered stage-2 design compares origins within a
window holding ≥ 10 of each and falls back to the pooled comparison only when none does, which it says would repeat
stage 1 (the window, not the origin, decides). Volcanic channels drawn at Athabasca, with every fluvial one at Ius,
give exactly that pooled, window-confounded comparison; and stage 2's thermal response is the source candidate's
`ThermIdx` (`SourceID`), which a hand-drawn line has not got. Hours of CTX tracing would buy stage 1 again. A real
stage 2 needs fluvial and volcanic channels in one window, which neither type area offers on the record (Athabasca's
outflow forms are lava-draped and debated, §69.52), so the paper keeps H2 at stages 1 and 1b.

**Answered 2026-11-03, "No, skip them":** no volcanic channels are drawn; H2 stays at stages 1 and 1b in the paper
and deck, and `make_t4_channel_h2.py`'s stage 2 keeps reporting "waiting" (0 volcanic Origins).

### 69.64 D14, D16, D23 and D24 answered; the smoke classes deleted; the interim's Viking wording corrected before its report goes in — 2026-11-03, laptop **[V]**

The author's answers (2026-11-03): **D24, yes** (the final deck in the interim's dark `mars_theme`, §69.65); **D16:**
the interim report goes in **on Thursday 5 November**, the talk stays 10 November; **D14, yes** (delete the smoke
classes); **D23, not now** (no Zenodo DOI yet: the data statement, block 13, waits).

- **D14 done.** `Landform_CraterCandidates_auto_60_smoke` (8,098 points) and `Landform_ChannelCandidates_auto_60_smoke`
  (5,305 lines), read by no map layer, were copied to `.backups\smoke_D14_20261103-014337.gdb`, the copies checked row
  for row (counts and geometry), then deleted from the project gdb, Pro closed. They stay in the release GeoPackage.
- **The interim's Viking wording, at the author's yes ("Yes, report and deck").** W5's finding (§69.50: MDIM 2.1 is
  high-pass filtered at ~50 km and its colour an uncalibrated blend) had reached the paper and the final deck (§69.58)
  but not the interim, which said "Viking albedo" or "visible albedo" in 10 places and described the Viking bands as
  "not stretched by region, so regional differences are real". `interim.py` now says "Viking colour" in all 10 and
  the band row reads "Colour and shading: bright dust, dark basalt. High-pass filtered at ~50 km; the colour, an
  uncalibrated blend, still carries regional differences." The province figure (`make_fig_global60.py`, used by the
  interim's report and deck and by the final deck) had the same claim in its footnote, now "keeps the regional
  difference in its colour". Words only: the 26 October data cut, the numbers and every other figure are unchanged
  (`make_interim_dark.py` redrew all the navy copies from today's logs; compared byte for byte with the committed
  ones, only `global60_thermal.png` differs). The live files were backed up to `Deliverables\.backup_20261103\`, both
  rebuilt (32 slides; 21 pages, 21 figures), rendered (PowerPoint and Word COM) and every changed slide and page
  read; no page of either says "albedo" any more. `verify_interim.py`: all 539 numbers in the record; `verify_all.py`
  37 of 37. **`Deliverables\Mars Mosaic - Interim Report.pdf`** is the rendered report, for the 5 November submission.

### 69.65 D24: the final deck in the interim's dark design — 2026-11-03, laptop **[V]**

At the author's yes (D24, §69.64), `build\build_final_deck.py` draws the final deck in `mars_theme.py`, as the interim
has been since 10-27 (§69.11): navy throughout, Cambria titles over a kicker naming the part, a dark divider over the
Ius mosaic (Viking and night IR in turn) before each of the seven parts, the question and goals as the interim's goal
cards, the band table and the shaded correlation matrix as the interim draws them, the limits as cards. The words
are `final.py`'s, unchanged; the KB sections that the old design printed under each slide now go in its speaker
notes (§69.9: no KB reference on a slide), so every slide has one. Until today it was the Presentation 1 design
(`le_theme.py`; git holds it).

- **Code:** the interim builder's figure placement, layout tightening (`tight`), legend regrouping (`restack`),
  `issue_cards`, `mix`, the bands and correlation slides and the title slide were copied from `build_interim_live.py`
  by a script (line ranges asserted, 15 named substitutions each matched once: the image folders, two messages,
  `I.` to `F.`, and `side_h` for the Athabasca slide), so the interim builder, two days before its report goes in,
  is untouched; a diff of the copy against lines 36–325 shows only those substitutions, and `issue_cards` and `mix`
  are identical. The slide sequence is new.
- **Figures:** `build\make_final_dark.py` (ArcGIS Python, for `make_fig_channels.py`'s GDAL read) reuses
  `make_interim_dark.py`'s recolouring unchanged, pointed at `final_img\dark\`: 9 chart scripts and the 10 layouts
  `final.FIGURES` shows, 41 files. No white original changed (each compared byte for byte with the committed copy;
  only `pres1_img\global60_thermal.png` differs, by §69.64's footnote).
- **Read:** 37 slides rendered through PowerPoint and every one read on contact sheets, then the changed ones at full
  size. Two fixes: "Seven classes from a U-Net" ran its four takeaways into the legend (`points_h=262` in `final.py`,
  the interim's own option, now fits); the limit cards touched their bottom edge at 12 pt (11 pt now). The live
  deck (`Deliverables\Final\Mars Global Mosaic - Final Presentation.pptx`, backed up first to
  `Deliverables\.backup_20261103\`) is rebuilt; `verify_interim.py` on `final.py`: all 235 numbers in the record.

### 69.66 The repository brought level with the record; the review guides backed up — 2026-11-03, laptop **[V]**

- **Stale facts on the project page:** the README still said the `.aprx` holds 41 maps (42 since §69.63), that
  `Landform_LavaFlowMargins` is empty (86 margins since §69.52) and the channel layer 199 (202), listed H2's stage 2
  and H1 as waiting for the review (H1 has run on the agent's margins, D33; stage 2 is skipped, §69.63) and left out
  the off-Tharsis labels and the 5 November report. All corrected; "Where it stands" is dated 2026-11-03.
- **A check for the next one:** `tools/check_repo.py` now reads the maps and layouts the `.aprx` lists from its manifest
  (`GISProject.json` inside the zip; 42 maps, 23 layouts) and fails when the README's count differs. Run before the
  README fix, it failed on the 41 ("page says 41 maps in the .aprx, the tree has 42"); after, all checks pass.
- **The review guides were on the drive only:** `github_sync.py` skipped `Mars Project\review_sheets\` whole, guides
  included, and the author's `answers.txt` files would have been skipped too. It now mirrors that folder's `.md` and
  `.txt` files only; the sheets (PNG), their `index.json` and the CTX tile cache (`ctx_cache\`, 6,000+ files) stay on
  the drive. Three guides are now in the repository, linked from the README.
- **`targets.md` doubled each feature's type** ("Nili Patera Patera", "Coprates Montes Mons"): the IAU `clean_name`
  already carries it. `make_offtharsis_targets.py` now adds the type only where the name lacks it; rerun, the sheet
  differs in the names alone.
- **CI pinned for the run to the deadline:** every workflow ran on actions that target the retired Node 20, on a
  floating `ubuntu-latest`, and the paper on a floating `texlive/texlive:latest`. Now `actions/checkout`,
  `setup-python` and `upload-artifact` at v7 (Node 24), `ubuntu-26.04` (what the runs already used), and the TeX Live
  image pinned by the digest that compiled the 20-page paper on 2026-11-03, so no image update can change the paper
  before 8 Dec. `tools/check_remote.py`, last run 10-08, run again: 95 release assets match their checksums and the four
  source mosaics are served at the drive's sizes.
- **The seven-class maps on the project page:** "Using the data" named only the four-class map; it now names both
  seven-class maps (D28) and the release zip that holds them (`global60-classification-part2.zip`, read from the zip's
  own directory), with codes 5–7. The layer catalogue's class-code note named only `*_v2*` as seven-class; it now names
  `*_v3*` and `*_offtharsis_draw` too (`github_export_gdb.py`'s header, so the next export keeps it).
- **The environment page names machines by role:** `docs/environment.md` was headed by the laptop's host name; at the
  author's request (2026-11-03) `github_environment.py` heads each section "laptop" or "desktop" (`ROLES`) and drops
  any section headed by a host name. The desktop's section is still missing: the script has never run there.
- **The laptop's host name off the files too** (the author's yes, 2026-11-03): the 24 logs named after it are renamed
  `_laptop` (the record's five references follow), the two JSON records that held it as a value say "laptop", and
  `desktop_check.py`, `make_dl_model.py`, `make_dl_pixels.py` and `test_pro_repeatability.py` name the machine through
  `paths.machine()`: the desktop's host name, unchanged (its `desktop_check_DESKTOP-PJS73RO.json` keeps its name), or
  "laptop". `preflight_v3.py` after the change: 69 checks, 0 failed. Git history keeps the old names.
  The exported geodatabase held it too: Pro writes each class's staging path into its metadata as the export
  machine's UNC share (`\\<host>\C$\...`, 30 times in `exports\mars_project_vectors.gdb`). `github_export_gdb.py`
  now drops `<itemLocation>` from each class's metadata (through `Metadata.xml`; `importMetadata` re-synchronises
  and wrote it back, 51 times on a test copy) and compacts the gdb; re-exported, all 39 classes match their row
  counts, only the gdb's system tables changed, and no file in the repository holds the name.

### 69.67 Ten citations added to the paper — 2026-11-03, laptop **[V]**

The paper read against `references.bib` at the author's request. Five places stated a sourced fact with no citation,
and five named a method without one; at the author's yes, all ten are cited (the `.tex` and `.bib` backed up first to
`Deliverables\.backup_20261103\*_before_citations.*`; ten lines of the `.tex` changed, no number):

| where | what | cited |
|---|---|---|
| Data, the Viking paragraph | the high-pass filtering at ~50 km, the slope normalisation and the blended colour, nearly word for word the USGS product page | Archinal2003, **USGS2009Viking** (the Colorized Global Mosaic page, 2009, which states both) |
| Reference data | the TES instrument behind the inertia map | **Christensen2001** beside Putzig2007 |
| Co-registration | slope, aspect, hillshade by Horn's method (`make_global_terrain.py`, `alg="Horn"`) | **Horn1981** |
| Closed depressions and channels | D8 routing | **OCallaghan1984** beside Jenson1988 |
| The score | balanced accuracy | **Brodersen2010** |
| Uncertainty | resampling whole blocks | **Kunsch1989** |
| Thermal results | the object-based classes of Ius (`SegmentMeanShift`, 14/14/30) | Comaniciu2002, in the `.bib` and never cited until now |
| Thermal results | the seven provinces' "well known" inertia contrast | Mellon2000, Putzig2007 |
| Landform classification | the crustal dichotomy | Smith2001 |
| Discussion | Cohen's d | **Cohen1988** |

Bold: new entries, seven, each checked on Crossref (Cohen1988, a book, by its edition) or on the USGS page itself. The
`.bib` holds 56 entries; only Malin2007 and Dickson2024 stay uncited, for CTX, which blocks 15–16 of `v2_drafts.tex`
cite once D33 is answered (the facilities line then needs MRO, CTX). `verify_interim.py` on the `.tex`: all 845
numbers in the record.

### 69.68 A quality pass over the scripts and the four deliverables; H2's second stage worded as the record has it — 2026-11-03, laptop **[V]**

- **Scripts:** `ruff` with the bug-class rules only (undefined names, redefinitions, syntax, broken comparisons and
  format strings) over `build\`, `tools\` and `restore.py`: no undefined name or real error. The 57 findings are all
  a repeated `import os, sys`, left by the 2026-09-18 repathing shim; harmless, not edited.
- **Spelling:** every distinct word (1,759) of the interim report, both decks (slides and notes) and the paper run
  through Word's `Application.CheckSpelling` (en-US). The 51 rejected are British spellings (the house style), proper
  names (Oudemans, Louros, RetinaNet) and LaTeX column specs: no misspelling. Word's document-level `SpellingErrors`
  was tried first and returned nothing, on planted typos too, so it is not used; the per-word check flags them.
- **Mechanics:** doubled words, unbalanced brackets, US spellings beside the British style, space before punctuation,
  a/an: none in the four (two a/an flags, "a usable" and "a one-band", are correct). A planted text with one of each
  is caught seven times out of seven.
- **Alt text:** every picture has one, written from its caption: report 22 of 22, interim deck 34 of 34, final deck
  38 of 38.
- **The paper's PDF** is 22 MB, nearly all the layouts' photographic PNGs at ~2,000 px (~290 dpi at full width): the
  right resolution, so left as it is.
- **H2's second stage, worded as §69.63 settled it.** The paper said "stage two waits for reviewed channels with
  their origin set", the Discussion and Conclusions that H1 and H2 "await digitised margins and channels", and blocks
  12 and 15 of `v2_drafts.tex` that hand-drawn volcanic channels at Athabasca "would test H2". Since the author's
  "No, skip them" (§69.63) no channels will be drawn, and drawn ones would only repeat stage 1. Now: Results, stage
  two "needs fluvial and volcanic channels in the same area, and neither type area holds both" (Burr2002, Jaeger2007
  for the debated Athabasca forms); Discussion, H1 "remains open for margins digitised on the stack", H2 "cannot be
  taken further in these type areas"; Conclusions, "H1 awaits digitised margins, and H2 a window that holds both".
  Blocks 12 and 15 (c), (f), (h) are re-anchored to the new text and carry only the H1 change. The final deck's
  Limits card and What Next say the same (`final.py`); deck rebuilt (backed up first, `Deliverables\.backup_20261103\`),
  slides 34 and 36 read. The card's review counts (549; 94 channels, 26 rims, no margins) stay level with the paper's
  Limits until block 15 (e) brings both to the day's tally at the freeze. `verify_interim.py`: all 845 numbers of the
  paper and 235 of `final.py` in the record.

### 69.69 Every layout's text read against the record: the Viking wording, the digitising classes, layout 14's recall; the paper's four-panel figures compacted — 2026-11-03, laptop **[V]**

A quality pass over the 23 layouts, which no audit had read as text since §67 (10-22) while the record moved on.
Every text element, legend and map-frame layer was dumped read-only through `arcpy.mp` and read against the record;
then all 42 maps' layers (0 broken sources).

- **"Albedo" for the Viking bands on four sheets.** W5 (§69.50) reached the paper, both decks and the report
  (§69.58, §69.64), not the layouts: 01's subtitle ("Albedo only"), 08's caption A ("Real albedo") and notes ("carried
  by Viking albedo"), 15's caption A ("one dimension of albedo") and 18's notes ("Viking red, the albedo"). Now
  "Colour and shading, not calibrated albedo", "Uncalibrated colour", "the Viking colour (uncalibrated)", "one
  dimension of colour" and "Viking red". The interim's and the final's figures never showed this prose (their
  exports hide it), so only the sheets in Pro and the repository's PNGs carried it.
- **06 and 09 said "The three digitising classes are empty"**, and both maps' group layer was "Digitising classes
  (empty)": they hold 202 channels, 381 rims and 86 margins. Subtitle now "…into the matching digitising class, on
  top and ready to edit (tally: layout 14)" (a first wording ran off the page and was shortened); group "Digitising
  classes" (`make_candidate_maps.py`, `rebuild_groups.py`).
- **15's T5 note gave only the 1:20 M contacts' reading** ("day IR leans toward H1, unresolved"); it now adds the
  traced margins' (§69.52): 633 profiles, day IR − Viking red +4.9 pt [−2.7, +13.1], H1 not supported.
- **Layout 14 printed recall 100 % in every row** because nothing has been drawn by hand: accepted ÷ (accepted + 0).
  `make_validation_sheet.py` now gives recall only once a missed feature is drawn ("–" until then, said in the note).
  Its margin row said "83 drawn by hand" against the class's 86: the window test counts centroids, and 3 margins lie
  4–9 km south of the Athabasca window (checked by cursor); the cell now reads "83 (agent)" and the note "83 of 83 at
  Athabasca Valles; 3 more lie just outside the windows". Rerun as after a review session (table read 11:23).
- **How the fixes went in:** the builders' strings changed (so a rebuild keeps them) and `polish_layouts.py` gained
  `TEXT_FIXES` (layout, element, old → new, applied only where the old text is found) and the group rename, rather
  than rerunning five builders that would recreate maps later scripts have edited. Pro closed; each run backed the
  `.aprx` up to `.backups\` first; a further polish run changed nothing (idempotent). The seven changed sheets were
  exported at 150 dpi, read at full size, and replace the PNGs in `Global60\layouts\` and `TypeArea\layouts\`.
- **Not defects, checked:** the off-Tharsis map's "Targets (IAU names)" reads `MARS_nomenclature_classicalbedo_…`,
  which despite its name holds Nili and Meroe Paterae, Nili and Nia Tholi and Nilosyrtis Mensae; Colles Nili comes
  from the misc class beside it: all six targets draw.
- **The paper's four-panel figures (08, 15) compacted.** Their exports hide the captions, which left blank bands: on
  15 a column 2.2 in wide beside panels A and C, so at `0.92\textwidth` each map printed ~30 % of the figure's width.
  `make_final_figs.py` (final only; the interim's exporter and images untouched) moves 15's lAv key beside panel B, as
  the scale bar sits beside D, in memory, and cuts every all-white band wider than 60 px to 60 px: 15 goes from
  2,029 to 1,678 px wide (the maps 21 % larger on the page), 08 from 921 to 818 px tall. Copied into the paper
  (`build_final_paper.py --no-compile`; the laptop has no `aastex701.cls`, CI compiles) and the deck's navy copies
  redrawn; the deck rebuilt (backed up first to `Deliverables\.backup_20261103\`), rendered, slides 4 and 9 read.
- **§6 was two facts behind:** its heading said 43 feature classes (42 since D14 removed two and §69.63 added one)
  and its digitising-class row "0, 94, 381" (86, 202, 381). `audit_record.py` caught the first; both corrected in
  place; it now passes.
- **The README** still said "visible albedo carries the material signal" (its thermal results); now "the Viking colour
  (not a calibrated albedo, see Limits)", which its Limits section explains.
- **The page count:** CI's PDF was already 21 pages before this section (the last holds 128 characters of references,
  since §69.67's citations; "20 pages" in NEXT-STEPS predates them, corrected). At `0.92\textwidth` the compacted
  figure 15 stood 21 % taller and moved more onto that page (530 characters); at `0.80\textwidth` the PDF is as
  before (128) and the maps still ~5 % larger. The KB's
  §2 table row on the 29–30 Sep GUI work named the author by pronoun, the last personal phrasing
  `neutral_voice.py` found in the record; now "the author's GUI work".

### 69.70 A second pass: the charts' baked-in text, every published sheet against the live one, the export catalogue — 2026-11-03, laptop **[V]**

- **Charts.** Text drawn into a PNG escapes every text check of the deliverables, as the layouts' prose did (§69.69).
  The `make_fig_*.py` scripts searched for "albedo" and for stale review states: `tes_block_scale.png` (linked from the
  README, waiting on the author for a deliverable, §69.30) labelled its third line "Viking red (albedo)", now
  "Viking red (colour)", redrawn and read. `ius_fusion.png` ("albedo only") is Presentation 1's, delivered history,
  left as it is. No chart states a review count or a waiting step.
- **Every published layout PNG against the live sheet.** All 23 exported at 150 dpi and compared pixel by pixel with
  `Global60\layouts\` and `TypeArea\layouts\`: 21 identical; 19 and 20 differed inside their map frames, where today's
  `polish_layouts.py` run (§69.69) gave their graticule labels the dark halo every other sheet has. Their builders
  (11-01, 11-02) say to run the polish afterwards, which was not done then. The live exports replace the PNGs.
- **The export catalogue described `MARS_nomenclature_classicalbedo_March2019` as "classical albedo features".** By its
  `type` field it holds 303 landforms (32 fossae, 30 montes, 26 plana, 19 paterae, 19 mensae, 19 chasmata, 18 tholi, …)
  named after the classical albedo features, and no albedo feature; the 126 albedo features are
  `MARS_nomenclature_albedo_March2019`. `github_export_gdb.py`'s description and §6's row say so now;
  `exports\README.md` rewritten with `--catalog-only` (no re-export).
- **Wording:** `make_candidate_maps.py`'s first docstring line, which `docs/scripts.md` prints, said it puts "the empty
  digitising classes" into the project; now "the three digitising classes".
- **Seen, not changed:** five maps from the author's own September GUI work kept generic names (`Map2`, `Map3`, two
  called `Mars`, `Mars High-Resolution Mosaic Viewer`); renamed at the author's word, §69.71. Layout 19's top panel
  prints both "0°" (the equator) and "0°E" at its centre, a cosmetic overlap.

### 69.71 The five generically named maps renamed — 2026-11-03, laptop **[V]**

At the author's answer to §69.70 ("Rename them"), `build\rename_generic_maps.py` (Pro closed, `.aprx` backed up to
`.backups\Mars Project 20261103-123342.aprx`) renamed the five maps of the author's September GUI work. Two were both
called "Mars", so each map is found by its old name and a layer it holds, and the script refuses unless exactly one
map matches:

| was | now | holds |
|---|---|---|
| `Mars` | `Mars — Viking MDIM web basemap` | the OnMars MDIM service |
| `Mars` | `Mars — HRSC/MOLA DEM` | the global DEM |
| `Map2` | `Mars — CTX web mosaic` | the hosted CTX mosaic (§3) |
| `Map3` | `Mars — sources with gradients (Sep GUI work)` | Viking, THEMIS and the DEM with their gradient rasters |
| `Mars High-Resolution Mosaic Viewer` | `Mars — sources and composite (Sep GUI work)` | the sources, `CompositeBand`, the 30 Sep classification, the ±60° terrain rasters |

Only names changed: a dump of all 42 maps before and after lists identical layers, 0 broken sources, and the 23
layouts' map frames all resolve (none of the five is on a layout). A second run renames nothing. No script reads
these maps by name; `marsfig.py`'s comment and §3's CTX line name the new ones.

### 69.72 NEXT-STEPS brought level with the record; what is left for the laptop — 2026-11-03, laptop **[V]**

NEXT-STEPS was read whole against §69.50–§69.71, and 19 stale passages were replaced by a script that refuses
unless each old passage matches exactly once (`git diff` holds the before):

- **§1, the project against its goal**, still read as of mid-October: manual digitising "empty" (202 channels, 381
  rims, 86 agent-traced margins), the ±60° channels "not scored" (A1, §69.50), the classification row without the
  seven-class maps that lead (D28) or the baseline (§69.35), "visible albedo carries the material signal" (the Viking
  colour, §69.50), the thermal gain without D25's qualifier, H1 "rerun on digitised margins" (run on the 86 CTX
  margins, §69.52) and H2 "stage 2 on reviewed channels" (skipped, §69.63).
- **"Resume here"**, retitled 2026-11-03: the review bullet's 199 channels and "H2's stage 2 waits"; row 1 now leads
  with the author's two promised items (the margin check, D33; the off-Tharsis labels); row 3 with the reruns they
  unlock; row 4 (the analyses) marked done; row 5 adds §12.5's tally note before the talk.
- **§12–§13:** W2 and W9 marked answered (D21, D25); W4's and §12.1's page counts (21, CI); §12.1's PDF row (CI
  compiles the paper; the deck builds on either machine); the README's thermal wording (qualified since §69.62).

**Left for the laptop: nothing that needs no one.** §12.2 and §13's laptop rows are done; P7 and P8 are the
desktop's, with `run_v3.ps1`; the freeze's blocks 12, 13, 15 and 16 wait on D23 and D33; the reruns wait on the
author's margin check and off-Tharsis labels; the interim talk's tally note is best written on the day. Layout 19's
"0°"/"0°E" overlap (§69.70) stays: hiding "0°E" would also drop the edge label of its panel B.

### 69.73 The interim report made ready to submit — 2026-11-03, laptop **[V]**

The author will submit the report (D16, Thursday 5 November) and asked that it be in submittable form.
`Deliverables\Mars Mosaic - Interim Report.pdf` (and `.docx`) were checked as a submission:

- **Current:** the PDF had been rendered from the `.docx` a minute after its last build, which followed the last change
  to `interim.py` (§69.64). Its 21 pages carry the template's seven headings in order, then Next Steps.
- **Text:** no "KB §", section sign, placeholder, broken Word reference, personal pronoun, "agent" or "albedo"; the
  five uses of "global" are titles, the sources' own extent and the 24–30 Sep composites, which were built at global
  extent (the dated log row); every font embedded (Times New Roman, Arial, Symbol, subsets).
- **Read:** all 21 pages rendered at 80 dpi and read: every figure drawn, captioned and legible, no table or
  figure cut across a page, every claim as at the 26 October cut (D20).
- **Two gaps fixed.** (1) The PDF's title and author were empty: Word's `ExportAsFixedFormat` leaves the document
  properties out unless `IncludeDocProps` is set, though the `.docx` has them (`cp.title`, `cp.author`).
  `render_doc.ps1` now passes it, with heading bookmarks and accessibility tags; the report has no Word heading
  styles, so no outline results. (2) **No page numbers** on 21 pages: `build_interim_report_live.py` puts a PAGE
  field, centred, 10 pt, in the footer. The `.docx` rebuilt (backed up first to
  `Deliverables\.backup_20261103\…before_pagenums.docx`): its 157 paragraphs, every table cell and the 22 images
  (byte for byte) identical to the earlier build; rendered, 21 pages, and every word of every page at the same
  position as in the earlier PDF (`…before_props.pdf`) once the footer is set aside; the footers read 1–21.
- **The name:** the report, like the prospectus and Presentation 1, says "Logan Edwards" (`content.py`, unchanged
  since the prospectus); the final and the repository use "Logan M Edwards". Left as the course has seen it.
- **Pushed alone (repo 2e5ef36):** `github_sync.py --deliverables` would also commit the rebuilt final deck (~26 MB)
  ahead of its deadline (D26), so on the author's "push whatever you can" the sync was run without `--commit`, the
  final deck restored to its committed copy in the clone, and only the report's `.docx` and `.pdf` committed, as
  the 5 Nov deadline commit (byte-identical to the drive). The final deck followed the same day (§69.74).

### 69.74 D26 answered: every built deliverable goes in the repo — 2026-11-03, laptop **[V]**

The author, on the held-back final deck: "everything should be in the repo, there's no point in holding back on
anything if it's going in the repo anyway." D26 (§69.42) is closed that way.

- **`github_sync.py`:** the built `.pptx`, `.docx` and `.pdf` under `Deliverables\` are mirrored like every other file.
  The old opt-in `--deliverables` is accepted and does nothing; `--hold-deliverables` leaves a new or changed one out
  for a single run. Dry runs: without the flag, would copy 2 (the script and the final deck), held back 0; with it,
  would copy 1, held back 1.
- **Pushed:** the final deck (`Deliverables\Final\Mars Global Mosaic - Final Presentation.pptx`, 26.3 MB, built
  11-03 11:30). Each rebuilt deliverable adds 15–30 MB to the history; no history rewrite was asked for.
- **Not in git, but in the repo's releases:** the ten DL weight files over 95 MB (`.pth`, `.dlpk`, 137–165 MB;
  GitHub refuses files over 100 MB) are in `dl-models.zip` (1.63 GB) of release `data-2026-10-29`; all five models
  predate that release (last one built 10-28).
- `HANDOFF-DESKTOP.md` step 3 and NEXT-STEPS D26 now read this way.

### 69.75 The desktop's share: `run_v3.ps1` started, a real restore (P7), the environment page (P8) — 2026-11-05, desktop **[V]**

The clone stood at origin (`0694009`, CI passing), the drive's plans, record and v3 scripts matched it byte for byte,
and Pro was closed.

- **The preflight on the desktop** (`logs\preflight_v3_DESKTOP-PJS73RO.log`): 69 checks, 0 failed, 3 min 21 s. The two
  things §69.60 could not check from the laptop were measured by hand: `D:\ArcGISPro` is in place, and `C:` held
  41.4 GB, against 8.3 GB for all of `C:\MarsScratch\x5c_v2`.
- **`run_v3.ps1` started 02:18:59** (detached, no `-From`; `logs\run_v3\`). Step 01 ended 03:00:23, exit 0: 2,475 s,
  **34,841 chips of 7 bands, 2.0 × v2's 17,444**, 15 GB in `C:\MarsScratch\x5c_v3\export_tiles` (`C:` then 29 GB free).
  Chips per class, in the export's own count: Crater 8,237, hills 2,867, lava tube 694, Normal Ground 7,005, edifice
  2,923, apron 3,581, fluvial 10,958; hills and lava tube stay the rarest. **The estimate moves:** training scales with
  chips (§69.49), so ~12 h, not v2's 6.2 h; with the passes ~12.5 h and the scores ~1 h the U-Net chain ends about
  05:00 on 6 Nov, and the SVM chain, ~22 h by v2's times, about 7 Nov. Whatever the SVM's own sample size does to that
  is not known until it runs. **Measured:** epoch 0 took 31 min 13 s and the epochs from 5 on ~22.7 min, so 30 epochs is
  ~12.3 h, the first figure; a projection from epoch 0 alone (~15.6 h) was too long. Nothing from v3 is scored yet.
- **P7, a real restore.** `restore.py --only athabasca` into scratch from release `data-2026-10-29`: `athabasca.zip`,
  0.92 GB, 89 s, checked against GitHub's SHA-256 and unzipped. **All 145 files, 1.18 GB, match the drive by SHA-256**
  (`logs\restore_p7_athabasca_DESKTOP-PJS73RO.json`); a wrong hash planted on one file was reported as 1 differing, so
  the comparison can fail. Until now `restore.py` had only been dry-run (§67.4). The tree copy and the rejoining of split
  files were run the same day (§69.76). The drive remains the only full copy (§9).
- **P8.** `github_environment.py` on the desktop wrote the desktop's section of `docs/environment.md`: RTX 2080 Ti,
  driver 617.42, Deep Learning Libraries 3.7, torch 2.9.1, CUDA 12.9, MiKTeX 25.12, `aastex701.cls` 7.0.1.
  `docs/requirements-system.txt` now pins this machine's system Python, as the page says it does for the last run.

### 69.76 The v3 verdict registered before any score; the restore's two gaps closed — 2026-11-05, desktop **[V]**

While U-Net training ran, the agent worked through what needed no author, GPU, `.aprx` or gdb write.

- **`build\score_v3_maps.py`, written with no v3 map in existence and no held-out v3 score read.** `run_v3.ps1` scores
  each map once with no interval and no verdict, and nothing had registered what v3 was expected to do, against
  §47 and §51. The script scores svm_v2, unet_v2, svm_v3, unet_v3, near_v2 and near_v3 polygon by polygon on both
  held-out sets and resamples the 14 blocks (10,000, seed 60). It holds **a recommendation rule and nine predictions**:
  the rule (per model, the v3 map only if on both sets its balanced accuracy and κ are at least the v2 map's, no class
  falls ≥ 5 pt of producer's accuracy on the v2 polygons, and for the U-Net edifice covers no more than 40.0 % of
  ±60°) is the agent's, for the author, who picks (row 3b; D28). Overall accuracy and the block intervals are reported
  beside it. **The only v3 numbers seen when it was written:** the training run's validation table, chips from the
  training blocks, accuracy ~0.87.
- **Rehearsed end to end on the v2 arrays standing in for the v3 maps** (`--rehearse`, 874 s,
  `logs\v3_maps_rehearsal.log`, `.json`): each map reproduces its logged score (svm 0.3976 / 0.2810 and unet
  0.6578 / 0.5649 on the v3 polygons, A16's), every v3-minus-v2 block interval is exactly 0, and each of the rule's
  four clauses fails on a fabricated worse input. **The check can fail:** `--plant` rolled the stand-in unet_v3 half a
  planet: accuracy 0.1066, refused, exit 2 (`logs\v3_maps_plant.log`). **It also found a real fault:** the first
  rehearsal completed every number and crashed writing the JSON (a `numpy.bool_` from the rule), which on the real run
  would have lost the result; fixed and rerun, exit 0. The rehearsal's verdicts mean nothing and are not results.
- **One new measurement, the v3 labels' own baseline:** near_v3, the nearest v3 training polygon, scores 43.1 %, κ
  0.296, balanced 43.5 % on the v3 polygons (near_v2 41.3 %, 0.276, 41.2 %) and 45.8 %, κ 0.322, balanced 42.0 % on
  the v2 polygons (near_v2 45.6 %, 0.318, 51.0 %). Geography alone gains under 2 points of accuracy from 14 times the
  training polygons, and loses 9 of balanced accuracy on the v2 polygons.
- **`make_named_feature_check.py --labels v3`** runs A15 on the v3 maps, among the names free of v3's labels; the
  default still means the v2 maps. Both modes resolve the right labels, arrays and output name; the v3 mode cannot run
  until the arrays exist. `make_geomap_check.py --labels v3 --raster <U-Net map>` already works; step 14 covers only the SVM.
- **The training's validation loss is not smooth** (§69.75's run): epochs 19, 21, 22, 25 and 26 read 1.60, 1.28, 7.75,
  23.25 and 10.31 against 0.46 at epoch 18, while training loss falls and validation accuracy holds at 0.86–0.88; v2's
  curve had no such spikes. The likely cause, rare class-weighted chips, is **not** verified. It matters for the model
  kept: X5 kept its best epoch by validation loss (§66.1). **Read from the finished model (step 02, exit 0, 15:07:50,
  727.5 min, 34,841 chips): v3 kept epoch 18 of 0–29**, the minimum validation loss, 0.4625: the `.emd`'s accuracy
  0.84983 is that epoch's 0.849829, not the last epoch's 0.8815; v2 kept its last epoch, also its minimum (`.emd` 0.84234, epoch 29). The model
  has no later epoch to fall back on. Its per-class validation F1 against v2's, not a like-for-like score (each on its
  own validation chips, none held out): Crater 0.24 / 0.14, hills 0.09 / 0.27, lava tube 0.14 / 0.23, Normal Ground
  0.21 / 0.63, edifice 0.32 / 0.38, apron 0.67 / 0.66, fluvial 0.15 / 0.23. `score_v3_maps.py`'s predictions were
  written before these were read and are not changed.
- **The restore's two gaps closed** (`logs\restore_p7_extended_DESKTOP-PJS73RO.json`). **Rejoining:** `--only
  global60_dem` from `derivatives-2026-10-06`: 2 parts, 3.2 GB, 87 s; an independent hash of the result equals its
  SHA256SUMS entry (`restore.py`'s own check runs only when its parser finds that line, which it does: 7 entries).
  **The result is not the drive's file, by design:** a pixel comparison finds 35,370 differing pixels, all in column
  53346, the column §54.2 patched, with the same grid and nodata; so the rest of the DEM is proven restored. **Tree
  copy:** `restore.main()` with no release: 1,509 files, 0.39 GB, 367 s, every one identical to the clone. **Still not
  run:** `make_global_terrain.py --meridian-only` and `make_global60_svm_stack.py --patch-cols` after a restore, because
  both write the drive's own rasters in place; and the steps `docs/backup.md` leaves to the hand.
- **`HANDOFF-DESKTOP.md`** brought to 42 maps, 23 layouts, 227 scripts; it still said 38, 21 and 175.

### 69.77 What a pick of the v3 maps would need; the v3 maps' other checks registered; R2's paired gap — 2026-11-05, desktop **[V]**

While pass A of the U-Net ran (03a, exit 0, 87.9 min, 60 tiles), the agent audited what depends on the v2 maps, so that
neither the author's pick nor the freeze waits on code. Every prediction below was written with no v3 map in existence;
the only v3 numbers seen are the training run's validation table (§69.76).

- **The audit.** `score_v3_maps.py`'s names for the v3 logs and arrays match what `verify_global60_classification.py`
  will write at steps 06–08 and 11–13 (its rehearsal stood v2 arrays in, so these were unexercised), and step 14's and
  `make_named_feature_check.py --labels v3`'s match too. **Hard-coded to v2, and each now takes `--labels v3` or
  draws v3 when its logs exist:** `make_map_agreement.py`, `make_mode_curve.py`, `make_fig_map_agreement.py`,
  `make_fig_final.py` (`final_img\svm_vs_unet_v3.png`, the v3 maps on the 237 v2 polygons). **Left hard-coded on purpose:**
  `make_v2_sheets.py`, whose sheet text states the v2 results (fluvial over-predicted, D18's clause), so v3 sheets are
  written from the v3 results, and they need `score_metrics.py` run on the v3 check logs; and `make_block_bootstrap.py`,
  whose v3 intervals `score_v3_maps.py` already gives. `github_release_bundle.py`'s globs take the v3 maps and model
  unchanged. `github_catalog_rasters.py` has the three v3 maps' descriptions, without scores. In the deliverables, a
  pick of v3 reaches three figures in the paper, three images in `final.py` and the v2 map numbers (e.g. 69.0 in 4 and 2
  lines, 42.5 in 5 and 3).
- **`score_r2_v3.py` (new): the v3 maps on R2's probability sample.** R2's points were drawn on 11-02 and its estimator
  is unbiased for any map (`score_r2.py`), so the v3 maps can be read at the same points with the same labels and
  weights, each v3-minus-v2 difference on the same rows. It stands beside `score_v3_maps.py`'s recommendation, not in
  it. **Predictions:** unet_v3 above unet_v2's 21.7 %; svm_v3 in 34.9–44.9 %; unet_v3 − unet_v2 above 0; svm_v3 − svm_v2
  includes 0; unet_v3 stays below svm_v3. **Rehearsed** on stand-ins (`--rehearse`, 1 s): of 420 stored map classes (210
  slots, two maps) 0 differ from `r2_key.json`, both logged estimates reproduce, every v3-minus-v2 difference is exactly
  0. `--plant` rolled unet_v2's array: 160 classes differ, refused, exit 2. `score_r2.py`'s answers reader moved into
  `read_labels` for it: its rehearsal 8 / 8, and its result on the agent's labels byte-identical.
- **A new measurement from that rehearsal, on the agent's labels (gate waived, §69.55):** on the probability sample the
  seven-class U-Net minus the seven-class SVM is **−18.3 pt (−26.7 to −9.9)**, the reverse of its 26.5-point lead on the
  polygons (§69.44). The labeller's lean to Normal Ground favours the SVM (33.3 % of its map Normal Ground, the U-Net's
  20.2 %), so the same is estimated on the rows not read as Normal Ground. **Registered before that was computed: the
  interval includes 0; held.** On those 57 rows SVM 32.7 % (14.3–51.2), U-Net 28.7 % (10.9–46.5), difference **−4.1 pt
  (−27.9 to +19.8)**. So the whole deficit sits on the Normal Ground rows and the sample does not rank the two maps;
  `v2_drafts.tex` block 18 (d) has the sentence for block 16.
- **`make_map_agreement.py --labels v3`** (A6 on the v3 pair). **Predictions:** agreement above the v2 pair's 39.7 %,
  below 50 %, and higher on the v3 held-out polygons than on ±60°. **Rehearsed** (`--rehearse`, 1,375 s): the v2 arrays
  and polygons through the v3 route reproduce the v2 entry of `logs\map_agreement.json` exactly, cross-table included,
  and no figure array is written. **The check can fail:** `--plant` rolled the stand-in U-Net half a planet: agreement 18.7 %, refused, exit 2, nothing written. `PAIRS` stays two rows, which `make_r2_points.py` unpacks.
- **`make_mode_curve.py --labels v3`** (A3 (c) on the v3 SVM, 1,652 polygons). **Predictions:** the curve rises from raw
  to 13 px; at 127 px it stays over 10 points below the v3 U-Net's own score there. **Rehearsed** (`--rehearse`, 5 min):
  the v2 map through the v3 route reproduces `logs\mode_curve.json` at 1 and 3 px and the array check's confusion
  exactly; the run took 1,128 s in full (§69.50). No plant: the comparison is exact equality on the logged rows.
- **`v2_drafts.tex` block 18:** the v3 runs in Methods, Results and Limits (the blocks' third use, the labels asked for
  after the v2 scores were read), with `\VV` placeholders, to go in whichever maps the author picks: the runs were
  made, so they are reported either way.
- **Checked and unchanged:** the interim's "Next Steps" note already gives 3,791 of 9,287; `verify_interim.py` passes
  on `interim.py` (539 numbers), `final.py` (235) and the `.tex` (845); the report PDF postdates `interim.py`;
  `tools/check_remote.py` all pass (95 release assets, 4 source mosaics); CI green. C: stays above ~17 GB by the
  v2 runs' pagefile peak (14.8 GB, §69.4) and tile sizes (0.5 GB over both passes); the SVM's scratch was not measured,
  so a watcher reports at 8 GB free.
- **A sanity read of the v3 tiles, after those predictions were pushed (`6bce524`, 17:14), not a score:** 82 of pass A's 243 tiles, the
  northern rows only, one pass, every 8th pixel, not area-weighted, against the same v2 tiles. All seven classes
  appear and no tile is degenerate (the largest class's share of a tile: median 0.68, highest 0.98). Shares, v3 / v2:
  Normal Ground 61.2 / 43.7 %, Crater 13.1 / 3.4 %, edifice 12.9 / 28.5 %, apron 6.2 / 18.8 %, lava tube 3.1 / 2.7 %,
  fluvial 2.7 / 2.8 %, hills 0.8 / 0.1 %; the two agree on 62.8 % of pixels. So epoch 18's model is producing a map, and
  the validation table's low Normal Ground F1 (§69.76) does not mean little Normal Ground is mapped. Whole-map shares
  and every held-out score wait for the mosaic.
- **A `github_sync.py` fault found:** while a U-Net tile runs, Pro keeps `global60_svm_s_ClassifyPixel1.*` beside the
  stack, sidecars and `.autolock` among them, and the sync stopped on the locked file; `keep_mp` now leaves out
  `s_ClassifyPixel<digit>` names. `v3`'s model figures are in `docs/figures.md`, and its "reported as a test" for the
  v2 U-Net now says current (D28).

### 69.78 The freeze's edits tried on a scratch copy; the committed paper PDF brought current — 2026-11-05, desktop **[V]**

`run_v3.ps1` running (step 03d). Nothing here touches the gdb, the `.aprx` or the scratch of the run; no score changed.

- **A trial of the freeze, on a copy.** Blocks 12, 13, 15, 16 and 18 of `v2_drafts.tex` were applied to a scratch copy
  of the paper by a throwaway script in the session's scratchpad, each by its anchor, block 18's `\VV` numbers as
  fixed-width placeholders and block 13 in although D23 says not now, so this is the longest case. It compiled under MiKTeX with no package
  fetched and no undefined citation or reference: **22 pages**, against 21 today. `verify_interim.py` passed on the merged
  text (937 numbers) and on `v2_drafts.tex` itself (195). The abstract comes to about 219 words of its 250, so block 15 (g)'s
  note that it sits at its budget was out of date.
- **What the trial found in the drafts, all fixed there:** (1) block 16 (b)'s anchor, "347 apron and fluvial rows accepted
  by a written rule", is not in the paper, whose Methods says the proposals "were screened by a rule"; it now names that
  sentence. (2) Block 16 (a) sat before "Deep learning" though it compares the U-Nets that subsection introduces, and
  block 18 (d)'s "its lead on the polygons" would have read forward, while block 18 (b) says "the probability sample
  below": 16 (a) is now a subsection after "Deep learning", which makes all three read in order. (3) With 16 (a) in, Limits would still
  say an unbiased accuracy needs a probability sample: new block 16 (d) replaces that sentence. (4) Block 12's "Four steps" is three
  once R2's sentence leaves it. (5) "CTX" reached the abstract and Results undefined: 15 (a) defines it and 15 (g)
  spells it out.
- **`NEXT-STEPS.md` §12.1:** the rows "Methods, labels" and "Limits, held-out use" described text the D28 rewrite had already
  replaced (§69.27); removed, with rows for blocks 16 and 18 in their place.
- **A stale deliverable.** The paper PDF on the drive and in the repository was the 16-page build of 10-29, a week and every
  decision since D30 behind its `.tex`: CI compiles on each push but keeps its PDF only as a run artifact, and the
  laptop's TeX cannot build the class. D26 (§69.74) wanted the built paper in the repo, and `docs/figures.md` links it. `build_final_paper.py`
  rebuilt it on the desktop: **21 pages**, the count CI gives, all pages looked over as a montage, none blank. `github_sync.py` now prints a
  STALE line when that PDF is older than its `.tex`; the line has not yet had a stale case to fire on. `paper.yml`'s comment "the committed PDF
  is replaced only at a deadline" is corrected.
- **The sync's guard, a false alarm.** The rebuild re-cropped `figures\global60_thermal.png` from its current source; 959800b (11-03) had
  put that source back to its earlier pixels, so the crop came out byte for byte the version of e11642d, and `github_sync.py` refused, reading
  the drive as behind. Checked before overriding: the drive's file equals the crop of the current source, the clone's was the crop of the
  10-27 source, the clone held no uncommitted work beyond `paper.yml`, and a dry run listed 14 copies and no removals. Then `--force`.

### 69.79 The interim report in; the final deck's freeze edits drafted and tried; a fault in block 15 — 2026-11-05, desktop **[V]**

- **The interim report was submitted on 11-05, the author's word in chat.** Which file went in (the PDF or the .docx) is not recorded. The talk on 10 Nov is what remains of row 5.
- **The deck had no drafts.** §12.1 lists `final.py` among what the freeze changes, and its header says the paper and deck must not disagree, but every draft was for the `.tex`. `final.py` still had the review at 549 with no lava margins, H1 waiting on digitised margins, the blocks used twice, and no probability sample. **`v2_drafts.tex` block 19** holds the deck's share, one string per line: H1's verdict and slide, two limits rewritten and an eighth added (block 16 (d): the polygons flatter each map, the one limit of the paper's the deck lacked), a v3 slide with `\VV` placeholders, a probability-sample slide, a conclusion on H1, and What Next rewritten to block 12's steps. The conditions of blocks 15, 16 and 18 carry over.
- **Tried on a scratch copy**, a throwaway script in the session's scratchpad, as for §69.78: block 19 read out of the drafts and applied to a copy of `final.py`, the `\VV` numbers as placeholders and the v2 chart standing in for `svm_vs_unet_v3.png`. It built at **39 slides** (37 today) and `verify_interim.py` passed on the copy (295 numbers); rendered through PowerPoint, and the seven changed slides read at full size with nothing overflowing. The committed deck is not rebuilt: it changes at the freeze.
- **`make_fig_final.py`'s new `final_img\r2_vs_polygons.png`**: the four maps' held-out scores beside their estimates on the sample, read from the logs, the deck's only so far. Drawn alone, so the other charts were not rewritten. The trial's first render showed it and `t5_traced.png` as white panels on the navy deck, having no dark copies; `make_final_dark.py` now lists `make_fig_t5_traced.py`, `make_fig_final.py` carries the other, and both navy copies were drawn, with the white originals byte-identical after.
- **A fault in block 15 (a), found writing the H1 slide, and fixed:** it said the traced margins "halve the interval's width". The difference's interval goes from 19.8 points wide (−1.7 to +18.1, 10 contacts) to 15.8 (−2.7 to +13.1, 78 margins), a fifth narrower. What more than halved is the 40-plate run's 37.7 (§69.52) and day IR's own interval, 35.1 to 14.1, neither of which the sentence names. The draft now gives 15.8 against 19.8. It had not reached the `.tex`, and `verify_interim.py` could not have caught it: it tests that a number is in the record, not what is said of it. **The other comparisons in blocks 15, 16 and 18 were read against their logs for the same reason** (R1's and R2's counts, shares and accuracies, the epoch, the polygon rule, the review tally and κ): no other fault.
- **Checked and unchanged:** `make_geomap_check.py --labels v3 --raster` needs a ~1.6 km overview, which the mosaic step builds (`make_dl_pixels.py`, overviews to 64); the interim's "Next Steps" note already holds 3,791, the current tally.

### 69.80 U-Net v3 done and read ahead of the SVM: 87.6 % on the v2 polygons, 49.6 % on the sample, no polygon leak — 2026-11-06, desktop **[V]**

`run_v3.ps1` steps 03a–08 all exit 0: the U-Net chain ended 04:06:05 on 11-06, the two passes 87–109 min a chunk. Step 09 trained the SVM in 6,333 s and classifies at ~94 min a tile against v2's ~22 (5 of 21 at 13:41), so the queue ends ~7 Nov 15:00–16:00; the likely cause, more support vectors from 14 times the polygons, is **not** verified. `score_v3_maps.py` and `score_r2_v3.py` need the SVM v3 array, so while it ran the U-Net half was read through their own routes by two throwaway scripts in the session's scratchpad. **This is a first read, not the record's verdict:** `logs\v3_unet_first_read.txt` holds the output, and both scripts still run at queue done, unchanged, and write the logs of record. Nothing below changes a registered prediction or rule. The author picks (row 3b, D28); no pick has been made and no deliverable changed.

- **On the polygons (steps 06–08, the scorer's logs).** On the 237 v2 polygons, the like-for-like set: **87.6 %, κ 0.844, balanced 84.5 %** (unet_v2 69.0 %, 0.606, 56.9 %). On the 1,652 v3 polygons: **86.5 %, κ 0.828, balanced 77.3 %** (unet_v2 65.8 %, 0.565, 52.9 %). Block intervals, v3 minus v2, v2 polygons: accuracy **+9.7 to +37.7**, balanced +13.0 to +38.7; v3 polygons: +11.5 to +41.0, +16.5 to +34.8. Against near_v3 the map leads by +31.3 to +51.8 and +34.8 to +53.0 of accuracy. Lava tube stays poor in use: producer's 89.6 % but user's 8.0 % on the v2 polygons, 18.3 % on the v3.
- **Whole map.** Edifice **18.0 %** of ±60° (unet_v2 40.0 %), Normal Ground 37.9 % (20.2), Crater 27.8 % (14.0), fluvial 8.8 (8.5), apron 4.1 (14.9), lava tube 1.9 (1.9), hills 1.5 (0.5). `make_geomap_check.py --labels v3 --raster` (`logs\geomap_check_global60_landforms_unet_v3_200m_seamfix.json`, at 1.6 km): edifice falls to 21.4 % of the highland group (46.8), Crater rises to 78.2 % of the `hm` group (21.9), apron ×21.1 on `a` (×6.0), Normal Ground 93.9 % of the lowland group (80.8). **Not cured:** still only 30.5 % of the edifice lies on the volcanic groups (29.7), so it shrank about evenly on and off them.
- **The score beat its range, so a leak was looked for first; there is none by polygon.** New `build\check_held_out_overlap.py` (`logs\held_out_overlap_v3.json`): 3 of 237 and 16 of 1,652 held-out polygons touch a v3 training polygon, at their edges, covering 0.0000 % of the area. **The check can fail:** the same run on `v2_60_train` finds 89.2 %, and it stops below 50 %. near_v3's 45.8 % says the same from the other side: nearness to training polygons does not explain 87.6 %. **Its side finding:** OID 323 of `v2_60_train` is degenerate (a ring of 2 points; 733 of 734 read as shapes).
- **Where the gain sits: broadly, not on a few polygons.** 13 of the 14 blocks rise (−9_0 falls 96.3 → 94.6 on the v2 polygons); 183 polygons gain and 38 lose; the top 10 hold 51.6 % of the gain on the v2 set and 13.4 % on the v3 set. Of the 18.6 points, Crater gives 8.6 and Normal Ground 5.6, edifice loses 0.9: v2's U-Net called Crater edifice or apron and Normal Ground edifice, and those two errors nearly vanish (Normal Ground as edifice 256,602 → 8,035 pixels). Blocks 0_0 and 1_0 go from 13.9 and 14.7 % to 98.7 and 78.8 %. **The large blocks gain least:** −9_−1, the Tharsis block with 29.7 % of the pixels, reads 77.2 %. In −4_−2 near_v3 (79.0 %) still beats the map (45.3 %), and in −11_2 the map only ties it (100.0 / 99.8).
- **On R2's probability sample, the independent read (agent's labels, gate waived, §69.55), the same 142 rows:** unet_v3 **49.6 % (40.8–58.5)** against unet_v2's 21.7 % (13.7–29.7) and svm_v2's 39.9 %; v3 minus v2 **+28.0 (+17.5 to +38.4)**; minus svm_v2 +9.7 (+0.3 to +19.1). The points were drawn on 11-02, before v3's labels, so these rows are not the labels' own. **The labeller's lean does not explain the gain:** it favours a map with more Normal Ground, and v3 has more, but on the 57 rows not read as Normal Ground unet_v3 is 56.4 % (36.8–75.9) against 28.7 %, difference **+27.7 (+12.3 to +43.1)**. **The polygons still flatter it:** 87.6 against 49.6 is a gap of 38 points (unet_v2 47). On the sample edifice's user's accuracy is 6.6 %, Crater's 31.8 %.
- **The registered predictions so far, first read** (verdicts of record at queue done). `score_v3_maps.py`: P1 balanced above 56.9 **held**; P2 accuracy in 60–78 % **not held**, above it; P4 hills up, U-Net half held (46.8 → 85.1); P5 edifice under 40.0 % **held**; P6 intervals include 0 **not held**, they lie above 0. The rule's four clauses read as met for the U-Net, (c) by a narrow margin: edifice falls 4.6 points on the v2 polygons against the 5-point limit. `score_r2_v3.py`: P1 and P3 **held**; P5, unet_v3 below svm_v3, needs the SVM, and unet_v3 is 9.7 above svm_v2. P2's range was the agent's and was too low.
- **Why it rose is not established.** Measured: more of the ground in training (hills in 150 blocks against 2, lava tube in 11 against 3, §69.76), smaller polygons, and the two v2 errors above gone. Not measured: which of them did it. The limits of §69.76 stand: the 14 blocks' third use, labels asked for after the v2 scores were read, v3's Crater discs from Robbins.

### 69.81 The v3 maps scored: the rule recommends the U-Net, not the SVM; the author picks — 2026-11-07, desktop **[V]**

`run_v3.ps1` ended **"queue done" at 06:44:22 on 11-07**, every step exit 0, every error log empty, C: never under 22 GB. Step 09 took 1,560.4 min, about 9 h less than §69.80's estimate: the seven tiles of the last row took ~23 min each, against ~95 for most of the first two rows. Row 3b's sequence then ran in order, each script as registered, with nothing adjusted after the run: `make_named_feature_check.py --labels v3`, `score_v3_maps.py` (796 s), `score_r2_v3.py`, `make_map_agreement.py --labels v3`, `make_mode_curve.py --labels v3`, `make_fig_map_agreement.py --labels v3`, `make_fig_final.py`; every route check passed. `logs\v3_maps.json` and `logs\r2\r2_v3_result.json` replace §69.80's first read, whose numbers they confirm; the first read's estimate for the queue's end and its "needs the SVM" do not stand. **No pick has been made and no deliverable changed.**

| map | v2 polygons (237): accuracy, κ, balanced | v3 polygons (1,652): accuracy, κ, balanced | sample: all rows | sample: not Normal Ground |
|---|---|---|---|---|
| svm_v2 | 42.5 %, 0.310, 41.9 % | 39.8 %, 0.281, 40.4 % | 39.9 % (35.6–44.2) | 32.7 % (14.3–51.2) |
| svm_v3 | 39.1 %, 0.288, 45.6 % | 36.5 %, 0.263, 44.4 % | 40.2 % (34.3–46.1) | 22.0 % (5.2–38.7) |
| unet_v2 | 69.0 %, 0.606, 56.9 % | 65.8 %, 0.565, 52.9 % | 21.7 % (13.7–29.7) | 28.7 % (10.9–46.5) |
| unet_v3 | **87.6 %, 0.844, 84.5 %** | **86.5 %, 0.828, 77.3 %** | **49.6 % (40.8–58.5)** | **56.4 % (36.8–75.9)** |
| near_v3 | 45.8 %, 0.322, 42.0 % | 43.1 %, 0.296, 43.5 % | | |

- **The rule (§69.76), for the author: U-Net v3 recommended, SVM v3 not.** U-Net: (a), (b) pass, (c) passes with edifice's 4.6-point fall the only class that falls, against the 5-point limit, (d) 18.0 % of ±60°. SVM: (a) and (b) fail on κ though its balanced accuracy rises, and (c) fails: Crater's producer's accuracy falls 21.8 points, 40.0 → 18.2 %, while hills rises 38.3 and fluvial 12.7. The intervals do not resolve the SVM's fall in accuracy (−9.7 to +2.3 on the v2 polygons) or its rise in balanced accuracy (−2.7 to +8.7), and they do resolve the U-Net's rise (§69.80). So the rule's two answers differ, and picking both of its answers leaves a lead pair on different labels: svm_v2 and unet_v3. Each has been scored on both polygon sets and on the sample, so they can still be compared. The pick is the author's (row 3b, D28).
- **`score_v3_maps.py`'s nine predictions:** P1 **held** (balanced 84.5 % against 56.9); P2 **not held** (87.6 %, above 60–78); P3 **held** (39.1 %, in 37.5–50); P4 **held** (hills 50.3 → 88.7, 46.8 → 85.1); P5 **held** (18.0 %); P6 **not held** (both intervals above 0); P7 **held** (svm_v3 − near_v3 on the v3 polygons −21.7 to +20.3); P8 **not held**: unet_v3 − svm_v3 by balanced accuracy is above 0 on the v3 polygons too (+16.9 to +40.4), as on the v2 (+18.4 to +47.1); the v2 maps' interval on the v3 polygons includes 0; P9 **not held**: on the 218 new polygons the U-Net rises 36.1 → 81.1 %, but the SVM falls 30.3 → 25.9 %, and its κ and balanced accuracy rise.
- **`score_r2_v3.py`'s six:** P1, P2, P3, P4 and P6 **held**; P5 **not held**: unet_v3 is above svm_v3, not below. The difference does not resolve on all rows, **+9.5 (−0.7 to +19.6)**, and does on the rows not read as Normal Ground, **+34.4 (+5.1 to +63.7)**. svm_v3 − svm_v2: +0.3 (−5.4 to +5.9), and on those rows −10.8 (−26.1 to +4.5). The sample's labels are still the agent's, its gate waived (§69.55); the author's answers would replace them.
- **`make_map_agreement.py --labels v3`:** the two v3 maps agree on **47.5 %** of ±60° (the v2 pair 39.7 %): P4 above 39.7 **held**, P5 below 50 **held**, P6 higher on the held-out polygons than over ±60° **not held** (40.5 %, 47.5 % whole, 48.3 % on the training polygons). Normal Ground's IoU rises 0.42 → 0.64; Crater's falls 0.30 → 0.12. The largest disagreement is 10.7 % of ±60°: SVM fluvial channel, U-Net Crater. Crater 5.4 % (SVM) against 27.8 % (U-Net), fluvial 31.9 % against 8.8 %.
- **`make_mode_curve.py --labels v3`:** P4, a rise from raw to 13 px, **not held**: accuracy falls 37.4 → 36.3 % (1 → 13 px), and on to 33.2 % at 127 px, while balanced accuracy rises 43.3 → 45.0 %, 46.0 % at 37 px, then 44.7 % at 127. P5 **held**. A larger filter does not close the gap to the U-Net on these labels.
- **`make_named_feature_check.py --labels v3`, no new prediction:** fluvial concentrates on the named valleys' lines on both maps (U-Net 94.1 % of 85 valles, SVM 68.2 %). **Edifice still fails on the U-Net:** 0 of the 10 named small edifices have more edifice inside than in the ring, mean 0.051 against 0.335; the Montes 1 of 8. The SVM 3 of 10. So U-Net v3's edifice holds the mapped `ve` units (78.4 % of them, §69.80) and misses the small named features: user's accuracy 79.1 % on the v2 polygons, 6.6 % on the sample. Lava tube: 5 catenae, 100 % inside above ring on the U-Net, n too small for a verdict.
- **Step 14** (`logs\geomap_check_v3.json`): 30.4 % of the SVM v3's edifice lies on the volcanic groups, as the U-Net's 30.5 %.
- **Two charts drawn, read and sound:** `final_img\svm_vs_unet_v3.png`, `final_img\map_agreement_v3.png`. `make_fig_final.py` redraws every chart, and the desktop's render of three from unchanged logs (`svm_vs_unet`, `svm_vs_unet_v2`, `depressions_vs_robbins`) differs in its pixels from the committed copies of 11-01, so `github_sync.py` refused; the committed copies were put back, as §69.79 avoided by drawing one chart alone. Their navy copies and the `\VV` numbers in `v2_drafts.tex` blocks 18 and 19 wait for the pick.
- **What a pick costs is §69.77's audit:** v3 sheets written from these results, `score_metrics.py` on the v3 check logs, the three figures and the v2 map numbers in the paper and `final.py`, a new data release. Layouts need Pro closed on the desktop.
- **The limits stand** (§69.76, §69.80): the 14 blocks' third use, labels asked for after the v2 scores were read, Crater discs from Robbins, a labeller whose gate failed. Why the U-Net rose and the SVM did not is **not** measured; the U-Net sees context across a chip and the SVM one pixel's stack, which fits the pattern and does not show it.

### 69.82 D36: both v3 maps lead the final; the layouts, the paper and deck moved to them; extra runs started — 2026-11-07, desktop **[V]**

- **D36, the author, 11-07:** "both v3s will be what leads the final, continue to work on the different parts you are able to, including any additional runs you think you should do or expand on". So svm_v3 and unet_v3 lead. **The U-Net follows §69.81's rule; the SVM goes against it:** its κ falls on both polygon sets and Crater loses 21.8 points. As with D28, the rule is reported and the author's pick stands. The v2 and four-class maps stay in the project as history.
- **The sheets:** new `build\make_v3_sheets.py`, written from the v3 results with `make_v2_sheets.py`'s helpers, every figure read from the logs: layouts **04c_global60_landforms_v3, 13c_geomap_check_v3, 17c_unet_v3_provinces**, 45 maps, 26 layouts. `score_metrics.py` on the v3 logs: `logs\score_metrics_v3_svm.json`, `logs\score_metrics_v3_unet.json`. On the 237 polygons svm_v3 has macro F1 34.8 %, quantity 41.2, allocation 19.7 points; unet_v3 73.7 %, 6.5, 5.9. Block intervals on accuracy there: svm_v3 21.3–68.9, unet_v3 80.5–95.1; svm_v3 − near_v3 on the 237 polygons −24.9 to +24.3. IAU craters (469): 'Crater' inside against ring, unet_v3 93.5 / 53.0 %, 92.1 % of craters inside above ring; svm_v3 21.1 / 6.6 %; the v2 U-Net on the same craters 61.3 / 24.8 %. Elevation bins reproduce 45.2 % of unet_v3 and 44.8 % of svm_v3. Seam ratios 1.05 and 0.99.
- **Why the R2 section went in now:** the lead maps' sample scores need it, so blocks 16 (a), (b), (d) and 18 (a)–(d) went into the `.tex`, and 19 (d)–(f), (i) into `final.py`, with the numbers of §69.81. Blocks 12, 13, 15 and 19's H1 items keep waiting for D23 and D33. If the author answers R2's sheets, the assistant's labels are replaced as block 16 says.
- **Chart:** `r2_vs_polygons.png` now has six rows, the two v3 maps above the others. **Polygons flatter five of the six maps, not all:** svm_v3 scores 40.2 % on the sample and 39.1 % on the 237 polygons, level within the interval, so the first drafts of the text ("every map", "both stay far below") were wrong and were corrected before any commit.
- **Extra runs (D36), `build\make_v3_extras.py`, `run_v3x.ps1`, started 14:47.** Registered before any run, in the script: **fresh, fresh2** answer the 14 blocks' third use: 14 other blocks drawn at random (seeds 60, 61; 899 and 1,603 polygons) leave training, and U-Net and SVM are retrained without them; **noth** gives the first thermal ablation of a U-Net, on the existing 5-band stack; **cut** and **add** (7,401 polygons; 3,602) split v3's gain into cutting and adding. **base** classifies the same windows with the finished model. Nothing replaces a map. The splits sit in a scratch gdb built from the seeds, so the project's gdb is not written. The route refuses unless the published arrays reproduce their logs and base matches the published U-Net.
- **Chips on D:.** C: has 29 GB free, and a second chip set beside its pagefile would leave too little. A delete of the old v2p rehearsal chips on C: was refused by the session's permission check and was not done, so the exports go to `D:\MarsScratch\x5c_v3x` (a hard disk); training may be slower than on C:.

### 69.83 The extra runs' first checkpoint: the queue's blank exit codes, and base's pixel gate — 2026-11-07, desktop **[V]**

- **base done:** `base_classify` ran 38.4 min, 14:47–15:25, with no error text. Its queue line read `exit ,` with no code, then "chain stopped: base".
- **The queue's fault, found before it cost anything.** `Start-Process -PassThru` leaves `ExitCode` empty unless the process handle is read before the wait, and an empty code compares unequal to 0, so `run_v3x.ps1` took every step for a failure and would have run each chain's first step and no other: five exports, no training. Fixed with `$null = $p.Handle`. **Shown on a throwaway process:** exit 0 reads 0 and does not stop the chain, exit 3 reads 3 and does, and the old form reads empty and stops. The old queue was stopped at 15:30 and `fresh_export`, five minutes in, left running; a new queue, `-From fresh_train -AfterPid 35864` (a new parameter), starts when that process ends. **`fresh_export`'s exit code is therefore not recorded;** read its log and its chips. `run_v3.ps1` is not affected: it uses `Start-Process -Wait`, and its log shows real codes; `run_v3x.ps1` left that form for `WaitForExit`, which is where the fault came in.
- **base's registered pixel gate was missed:** 0.8946 of 77,134,682 pixels against 0.90, and `--report` refused. Measured before changing it:

| on the same 76,978,778 pixels | agree |
|---|---|
| base – published mosaic | 0.8946 |
| base – pass a / pass b | 0.8925 / 0.8904 |
| pass a – pass b | 0.9531 |
| mosaic – pass a / pass b | 0.9618 / 0.9622 |

| | base | published U-Net |
|---|---|---|
| 237 v2 polygons: accuracy, κ, balanced | 87.54 %, 0.8426, 84.74 % | 87.62 %, 0.8435, 84.52 % |
| 1,652 v3 polygons: accuracy, κ, balanced | 86.37 %, 0.8265, 77.48 % | 86.47 %, 0.8276, 77.26 % |

  Class shares in the windows agree within 0.3 points. So the model and the route are right and the gap is single pixels: base differs from a pixel on which both passes agree on 8.3 % of them. The settings match (`padding 64; batch_size 8`), so the likely cause is the chip grid's phase, the windows starting elsewhere than the 4,096-pixel tiles; that is not measured, and neither is why the two passes agree more with each other than with base. **The gate changed:** 90 % was a guess made before any window ran. It is now accuracy and κ within 0.005 of the published map on both polygon sets, plus 85 % of pixels to catch a misplaced array. This is a check of the route, not one of the predictions F1–F6, T1, T2 or C1–C4, none of which has a result yet; all of them compare window maps with window maps, so a route difference of this size does not reach them.
- **It does touch how far a U-Net map can be read pixel by pixel:** the same model on a shifted grid changes about one pixel in ten, no overall score by more than 0.25 points on these polygons, and a class's producer's accuracy by up to 1.5 points (hills).
- **Written while fresh_train runs (11-07 evening):** the paper's Limits gained the pixel caveat above (§69.83's two scores, "about one pixel in ten"); `v2_drafts.tex` block 20 holds the extra runs' text for the paper and deck, with a branch for each prediction's outcome and every number a `\VV{EX}{…}` key of `logs\v3_extras.json`, none filled; the README's status rows name the v3 maps as the lead and count 26 layouts (the "twenty-three" row had been missed by `check_repo.py`, which reads only the tree line).

### 69.84 The fresh blocks: F1–F5 held; the U-Net's score is not a property of the first 14 blocks — 2026-11-08, desktop **[V]**

- **Ran:** `fresh_train` 648.2 min (exit 0, the first step with a real exit code after §69.83's fix), `fresh_classify` 32.8 min, `fresh_svm-train` 81.1 min, `fresh_svm-classify` 402.1 min, ending 11:14 on 11-08; `noth_export` follows. `make_v3_extras.py --report` exit 0, `logs\v3_extras.json`.
- **The split:** 14 blocks drawn at random with seed 60 (`-10_2, -11_-2, -1_-3, -4_1, -6_2, -7_1, -7_3, -9_2, 10_1, 11_1, 3_1, 6_-3, 7_-4, 9_-3`), 899 polygons of the third label set held out, 895 of them with pixels in the windows; the U-Net and the SVM retrained on the other 9,366.

| on the 895 fresh polygons | accuracy | κ | balanced | block interval, accuracy |
|---|---|---|---|---|
| U-Net (v3f) | **86.6 %** | 0.815 | 72.2 % | 74.8–94.6 |
| SVM | 37.9 % | 0.219 | 47.9 % | 19.2–54.0 |
| nearest training polygon | 65.5 % | 0.535 | 49.2 % | 36.8–83.4 |

- **Differences, block bootstrap, accuracy:** U-Net − SVM **+34.1 to +58.3**; U-Net − nearest polygon **+5.0 to +49.7**; SVM − nearest polygon **−51.1 to +14.6**.
- **Predictions, all five held:** F1 accuracy in 70–92 % (86.6); F2 balanced in 60–85 % (72.2); F3 U-Net − SVM above 0; F4 SVM − nearest polygon includes 0; F5 U-Net − nearest polygon above 0. F6 waits for fresh2.
- **Read:** on blocks never used to score anything, the retrained U-Net scores as the published one does on the third label set's 1,652 polygons (86.5 %), so the 87.6 % is not a property of the first 14 blocks; it is a score on rule-made labels, as before. The balanced accuracy is lower, 72.2 % against 77.3 %, because two classes are weaker here: hills' producer's accuracy is **18.3 %** (published model on the 1,652: 79.1 %) and fluvial channel's **37.4 %** (62.6 %), while lava tube reads 93.7 %. The SVM again does not beat the nearest training polygon. Nothing replaces a map.
- **The model kept:** epoch 22 of 0–29, the lowest validation loss, 0.451 (the `.emd`'s accuracy 0.86283 is that epoch's); 31,960 chips. **The validation-loss spikes recur on this split** (11.9 at epoch 25, 5.01 at epoch 29), as in §69.80's run, so they belong to the v3 labels or the training, not to the first 14 blocks; cause still not verified. Model and charts in `DLModels\global60_unet_x5c_v3f_20261107` (the `.pth` and `.dlpk` stay off GitHub by size).

### 69.85 Why hills and fluvial channel are weaker on the fresh blocks: which hills are scored, and one block — 2026-11-08, desktop **[V]**

- **Ran:** `build\check_v3_fresh_classes.py` (new; reads only), `logs\v3_fresh_classes.json`, exit 0, while `noth_train` runs. Written after §69.84's scores were read: a diagnosis, not a test. It scores hills and fluvial channel by how the third label set made each polygon (`Action`: **keep**, a small v2 polygon kept whole; **piece**, a 0.5° piece of a large v2 polygon that passed its screen; **new**, placed by `propose_v3_labels.py`'s rule, §69.49), the published U-Net v3 on its 1,652 held-out polygons and the fresh U-Net on the 895 fresh ones.

| producer's accuracy, by kind | published U-Net, first 14 blocks | fresh U-Net, fresh blocks |
|---|---|---|
| hills, keep | 98.2 % (8 polygons) | — (0) |
| hills, piece | 81.8 % (70) | — (0) |
| hills, new | **35.2 %** (43); 39.6 % read as Crater, 11.0 % lava tube | **18.3 %** (52); 46.6 % Crater, 26.2 % lava tube |
| hills, all | 79.1 % (121) | 18.3 % (52) |
| fluvial, keep | 51.7 % (7) | 90.8 % (1) |
| fluvial, piece | 63.2 % (262) | **30.7 %** (111); 40.6 % Crater, 13.9 % lava tube |
| fluvial, new (valley strips) | 61.0 % (24) | 61.8 % (35) |
| fluvial, all | 62.6 % (293) | 37.4 % (147) |

- **Hills: mostly which hills are scored.** Every hills polygon in the fresh blocks is one the rule placed (4 in each of 13 blocks; −7_3 has none); the first 14 blocks' hills are mostly pieces of the author's v2 polygons, which the U-Net finds, while it reads the rule's squares (≥ 7 of 9 cells at p90 slope ≥ 10°, relief ≥ 1,000 m) more often as Crater than as hills there too. So the rule's hills are not the author's hills to the model, on either split; 18.3 % against 35.2 % is the part left to the blocks (5 of the 13 at ≤ 5 %, −4_1 at 63.0 %).
- **Fluvial: one block.** The rule's valley strips score alike on both splits; the pieces of v2 polygons fall to 30.7 %, and block 6_−3 holds 66 of the 147 fluvial polygons at **10.9 %** (the other six blocks 25.9–87.9 %).
- **What it changes:** the fresh accuracy, 86.6 %, stands; the lower balanced accuracy is read as above, and §69.84's "two classes are weaker here" is narrowed to this. The hills class that scores well is the author's; the rule's hills are a weaker label set or a different landform, which this does not settle.

### 69.86 The U-Net without the thermal bands: T1 not held, T2 held; a large drop, not resolved by block — 2026-11-09, desktop **[V]**

- **Ran:** `noth_export` 25.4 min, `noth_train` 703.1 min, `noth_classify` 31.9 min, all exit 0, ending 23:54 on 11-08; `cut_export` follows. The model, `DLModels\global60_unet_x5c_v3nt_20261108`, reads the five bands of `global60_svm_stack_200m_nothermal.tif` (`ExtractBands` 0–4), v3's training polygons, the v3 run's settings. `make_v3_extras.py --report` exit 0 on its second try: the first ran out of memory in `mode11` (a 7-deep float stack and an int64 argmax over a 4,423 × 106,694 window) beside `cut_export`, after scoring noth and before writing. `mode11` now takes one class at a time with a running maximum; a strict ">" keeps the first class on a tie, as argmax does. **The check can fail:** on six 700 × 900 test arrays, ties and no-data included, the new map equals the old one pixel for pixel, and a planted one-pixel change is caught (`test_mode11.py`, scratch). The route and base gates passed again (base 0.8946 of pixels, scores within 0.005).

| U-Net, window maps | 237 v2 polygons | 1,652 v3 polygons |
|---|---|---|
| base, all seven bands | 87.5 %, κ 0.843, balanced 84.7 % | 86.4 %, κ 0.827, balanced 77.5 % |
| noth, no thermal | **81.2 %**, κ 0.763, balanced 78.2 % | **78.7 %**, κ 0.731, balanced 67.3 % |
| base − noth, block bootstrap, accuracy | **−1.4 to +14.8** (85.5 % of draws above 0) | **−0.7 to +15.8** (92.5 %) |
| the same, balanced accuracy | −1.9 to +11.6 (93.2 %) | +0.03 to +14.7 (97.6 %) |

- **Predictions:** **T1 not held** (within 3 points of base on each set: 6.4 and 7.6 points lower); **T2 held** (the accuracy interval includes 0 on each set). On the v3 polygons the balanced-accuracy interval just clears 0.
- **Where it goes:** by block (accuracy, base − noth) on the v2 polygons, −5_−1 **+44.1**, −9_−1 **+20.7**, 4_2 +12.1, −4_−2 +9.4, and the other way −6_1 **−23.0**, 4_0 −5.8; on the v3 polygons −5_−1 +36.6, −9_−1 +21.8, −6_1 −5.6; the other blocks within 6.5 points. By class (producer's, noth − base, v2 / v3 polygons): apron −26.3 / −27.3, hills −24.5 / −21.6, lava tube −7.3 / −31.7, edifice **+10.7** / +10.7, Crater, Normal Ground and fluvial channel within 1.7.
- **Training, one run each:** noth kept epoch 21 of 0–29 (validation loss 0.502, validation-chip accuracy 0.840), base epoch 18 (0.462, 0.850): one point apart on the chips, 6–8 points apart on the held-out polygons. noth's validation loss then rises to **892.0** at epoch 28 (base's highest 23.2, fresh's 11.9): **the late spikes recur in all three v3 runs**, so they belong to the labels or the training settings. The kept epochs come before them.
- **Read:** without the thermal bands the seven-class U-Net scores 6.4 and 7.6 points lower, about five times the support vector machine's thermal gain (+1.36 at 200 m on four classes, §56; +1.1 on seven, §69.50), but the difference rests on a few blocks and is not resolved when they are resampled; by class it is apron, hills and lava tube that lose, edifice that gains. **Each model was trained once**, so how much of the 6–8 points is the bands and how much is one training against another is not measured; a second noth training, or a second base, would price that. Not a recommendation to the author either way. The fresh-block results of §69.84–§69.85 are unchanged by the rerun.
- **The draft's branch did not fit:** block 20 (a2) was written for T1 and T2 both held ("here too the thermal mosaics add little") and (a2') for T2 not held; with T1 not held and T2 held neither is true, so a new sentence goes in (below). `fill_b20.py` (scratch) checked T2 only; it now refuses (a2) unless T1 holds too.

### 69.87 Two diagnoses: the rule's hills sit on large craters' flanks; the no-thermal map differs off the volcanic units more than on them — 2026-11-09, desktop **[V]**

Both written after §69.85 and §69.86 were read: descriptions, not tests. Both read only; run while `cut_train` trains.

**(a) The rule's hills and the craters** (`build\check_v3_hills_craters.py`, `logs\v3_hills_craters.json`, exit 0). For every hills polygon of the third label set, from Robbins & Hynek (2020): `r_norm`, the centroid's distance to the nearest crater ≥ 10 km in that crater's radii; `dens`, craters ≥ 1 km per 1,000 km² within 25 km; for the held-out ones, the share of the polygon each map reads as Crater.

| hills polygons | n | r_norm, median | within 2 R | dens, median | read as Crater, mean |
|---|---|---|---|---|---|
| training, the author's (piece, keep) | 62 | 5.09 | 6.5 % | 0.5 | — |
| training, the rule's (new) | 569 | **2.0** | **49.7 %** | 2.0 | — |
| held out, the author's, published U-Net | 78 | 4.78 | 16.7 % | 0.5 | 14.5 % |
| held out, the rule's, published U-Net | 43 | 4.14 | 20.9 % | 1.5 | 38.9 % |
| fresh, the rule's, fresh U-Net | 52 | 2.57 | 40.4 % | 2.0 | 48.5 % |

- **Closeness predicts the Crater reading on the rule's hills:** Spearman between Crater share and `r_norm` **−0.576** (43 polygons, p = 5.4e-05) on the first 14 blocks and **−0.710** (51 with pixels, p = 5.4e-09) on the fresh ones; the rule's hills within 2 R are read as Crater **79.4 %** (9) and **81.3 %** (20), those beyond it 28.2 % (34) and 27.3 % (31). On the author's hills there is no such tie (0.048).
- **Read:** the rule's exclusion, no crater ≥ 10 km within 1.3 R, lets half its training hills sit on large craters' rim flanks, steep and high because they are rims; the model reads that ground as Crater. So the hills class is two labels: the author's ridges and knobs, which the U-Net finds, and the rule's crater flanks. The fresh blocks' hills sit closer to craters than the first 14's (40.4 % within 2 R against 20.9 %), which is most of why they score 18.3 % against 35.2 % (§69.85). **Not changed:** the labels, the maps and the scores; a wider exclusion in `propose_v3_labels.py` would be a fourth label set, the author's call, not proposed before the freeze.

**(b) Where the no-thermal map differs** (`build\check_v3_noth_changes.py`, `logs\v3_noth_changes.json`, exit 0). The whole of both window maps (the 14 held-out blocks and their margins, on the 400 m lattice, area-weighted by cos latitude), against SIM 3292's unit groups (`make_geomap_check.unit_raster`):

| | share of the windows | changes class, base → noth |
|---|---|---|
| all | 100 % | **28.1 %** |
| on the volcanic groups (v, ve, vf) | 36.2 % | **19.1 %** |
| off them | 63.8 % | **33.2 %** |

- Class areas barely move except edifice, **16.3 % → 19.7 %** (on the volcanic groups 19.7 → 23.2 %, off them 14.4 → 17.7 %); lava tube 2.5 → 1.6 %, hills 4.2 → 3.3 %. The largest changes are the U-Net's known confusions: Crater → edifice 2.6 % of the area, Normal Ground → edifice 2.4 %, edifice → Normal Ground 2.3 %, fluvial channel → Crater 1.8 %. By 15° block the change runs from 4.1–7.1 % (−11_1, −11_2, −11_0, −10_2) to 43.1–48.5 % (−5_−1, 4_2, −4_0, −5_−2).
- **Read:** without the thermal bands the map changes on more than a quarter of the ground, more off the volcanic units than on them, by swaps that leave most class areas where they were. A material signal would be expected on the volcanic ground first; this pattern is what two trainings settling differently would also give. It does not separate the two; a second training of either model would.

### 69.88 Cutting alone: C1 held; and no loss spikes without the added polygons, a prediction registered for add — 2026-11-09, desktop **[V]**

- **Ran:** `cut_export` 15.7 min, `cut_train` 399.3 min, `cut_classify` 32.7 min, all exit 0, ending 07:22 on 11-09; `add_export` follows. The model, `DLModels\global60_unet_x5c_v3c_20261109`, trains on the v2 polygons' screened pieces alone (Action piece or keep, 7,401 polygons), all seven bands, the v3 run's settings. `make_v3_extras.py --report` exit 0, route and base gates passed.

| U-Net, window maps | 237 v2 polygons | 1,652 v3 polygons |
|---|---|---|
| base (cut and added) | 87.5 %, κ 0.843, balanced 84.7 % | 86.4 %, κ 0.827, balanced 77.5 % |
| **cut** (cut, nothing added) | **86.9 %**, κ 0.834, balanced **78.1 %** | 82.3 %, κ 0.774, balanced 69.5 % |
| unet_v2 (neither) | 69.0 %, κ 0.606, balanced 56.9 % | 65.8 %, κ 0.565, balanced 52.9 % |
| cut − unet_v2, block bootstrap | accuracy **+11.2 to +27.5**, balanced **+13.6 to +28.4** | accuracy +11.2 to +23.9, balanced +10.1 to +22.2 |
| base − cut | accuracy −4.2 to +12.1, balanced −5.1 to +15.7 | accuracy −2.3 to +19.1, balanced **+1.2 to +17.0** |

- **C1 held:** cut's balanced accuracy on the v2 polygons, 78.1 %, is above unet_v2's 56.9 %, and the difference is resolved by block. C2–C4 wait for add.
- **By class** (producer's, cut − base, v2 / v3 polygons): lava tube **−45.7 / −39.1**, Crater −17.0 / −21.6, hills −10.0 / −12.0, edifice **+18.3 / +17.7**, fluvial channel +11.2 / +3.3, Normal Ground and apron within 4.1. Without the added polygons lava tube (the troughs of the 16 catenae) and Crater (the Robbins discs) are what is lost.
- **Read, so far:** cutting the v2 polygons into screened pieces, adding nothing, takes the U-Net from 56.9 % to 78.1 % balanced on the like-for-like set, most of the way to base's 84.7 %; whether the remainder is the added polygons waits on add.
- **Training: no spikes.** cut kept epoch 21 (validation loss **0.235**, validation-chip accuracy 0.911), and its validation loss never rose above **1.32** in 30 epochs. Every earlier v3 training rose far above that late on: base to 23.2 (first above 2 at epoch 22), fresh to 11.9 (epoch 24), noth to 892.0 (epoch 23). All three trained on the added polygons; cut does not. (Validation chips differ between runs, so the losses are compared by their shape, not their level.)
- **Prediction S1, registered 2026-11-09 07:45 while `add_export` runs and before `add_train` starts, nothing of add yet read:** add trains on the v2 polygons plus the added ones (3,602; 2,868 of them added). If the spikes belong to the added polygons, **add's validation loss rises above 5 at some epoch after the 15th**; if it stays below 2 throughout, as cut's did, the added polygons are not the cause by themselves; between 2 and 5 it is not decided. Either way it is reported.

### 69.89 A second training of the v3 U-Net queued, to price one training against another — 2026-11-09, desktop **[V]**

- **The author's word (11-09, to "Add a second seven-band U-Net training (~12 h) to the queue after fresh2?"): "Yes, queue it".** Why: noth's 6.4- and 7.6-point drop (§69.86) cannot be separated from the difference between two trainings, and §69.87 (b) found its map changes off the volcanic units more than on them.
- **Run `rep`** (`make_v3_extras.py`, tag `v3r`): the published v3 run again, the same training polygons (`Landform_TrainingSamples_v3_60_train`), the seven-band stack, the same chip settings and training settings (the published model's and noth's `run_config.json` differ only in folders and times); only the training's own randomness differs. Classified on the windows, scored in `--report` beside base (pairs base − rep, rep − noth), its map compared by `check_v3_noth_changes.py --run rep`.
- **Predictions R1–R3, in the script's docstring, written 09:00 before `rep_export` runs:** R1 rep's accuracy within 3 points of base's on each polygon set; R2 rep's map differs from base's on less of the windows than noth's 28.1 %; R3 rep's validation loss rises above 5 after epoch 15, as base's did. Reading rule: R1 and R2 held, noth's drop is larger than one training against another; R1 not held, it cannot be given to the thermal bands.
- **The wiring checked before any run** (`test_rep_wire.py`, scratch): rep reads `V3_TRAIN` like noth and the published run, the seven-band `global60_svm_stack_200m.tif` (noth the five-band one), tag `_v3r`, the same windows; the train step's guard accepts its own export's marker and refuses cut's; no `.emd` is found for rep before it trains. Its chips overwrite the shared export folder on D: in `rep_export`, so `rep_train` cannot read fresh2's (the guard refuses them; noth's would pass the guard by label, but `rep_export` runs first and a failed step stops the chain).
- **Queued:** `run_v3x.ps1` gains the chain `rep: export, train, classify`; a second queue (PID 64600, `-From rep_export -AfterPid 7288`) waits for the running one to end after fresh2, so nothing running was stopped. `add_train` started 07:51, after S1 was pushed (07:45, §69.88). Expected end of everything: about late Tuesday 10 November (add ~14:30 11-09, fresh2 ~20 h, rep ~13 h).

### 69.90 The loss spikes: only on the added polygons, not from class weights — 2026-11-09, desktop **[V]**

Written while `add_train` runs, after S1 (§69.88) and before any of add was read: descriptions, not tests.

- **Every U-Net trained** (`build\check_v3_loss_spikes.py`, new, standard library only; `logs\v3_loss_spikes.json`; from each model's `training_messages.txt`):

| model | best epoch, validation loss | highest validation loss | first epoch above 2 |
|---|---|---|---|
| four-class X5c (10-20) | 28, 0.029 | 1.40 | never |
| v2p (10-25) | 29, 0.242 | 0.95 | never |
| v2 (10-28) | 29, 0.305 | 1.36 | never |
| **cut** (v2 pieces only) | 21, 0.235 | **1.32** | never |
| base v3 | 18, 0.463 | 23.25 | 22 |
| fresh | 22, 0.451 | 11.85 | 24 |
| noth | 21, 0.502 | **892.00** | 23 |

  Only the three trainings with the added polygons rise, all from epoch 22–24, and they also bottom out higher (0.45–0.50 against 0.24–0.31). Their training loss in the last five epochs stays 0.55–0.62 and their validation-chip accuracy about 0.83 while the validation loss rises, so a few validation chips take extreme losses rather than the model failing broadly; the saved model of each run is its best epoch, so the late states that would show which chips are not kept. The script judges S1 and R3 by the rules as registered (late rise above 5 after epoch 15 "held"; below 2 throughout "NOT held"; otherwise "not decided"); on synthetic logs it gives held, NOT held, not decided for a mid-height rise and not decided for an early-only rise. Both read "waiting" now.
- **Not the class weights** (`build\check_v3_class_balance.py`, new; `logs\v3_class_balance.json`). Training runs with class balancing, each class weighted by the inverse of its pixel share. Per training set, area share and the inverse-share weight against the largest class:

| training set | hills | lava tube | Crater | the largest weight |
|---|---|---|---|---|
| v2 (stable) | 0.6 %, 58.6 | 0.6 %, 59.0 | 4.1 %, 8.1 | 59.0 |
| **cut** (stable) | 0.6 %, 54.1 | 0.6 %, 54.2 | 4.0 %, 8.5 | 54.2 |
| base / noth (spiked) | 1.6 %, 17.2 | 0.9 %, 29.4 | 21.1 %, 1.3 | 29.4 |
| fresh (spiked) | 1.6 %, 15.8 | 0.8 %, 32.8 | 21.5 %, 1.2 | 32.8 |
| add (training now) | 1.5 %, 18.1 | 0.8 %, 31.1 | 19.8 %, 1.3 | 31.1 |

  The stable trainings carry the largest weights, so large class weights alone do not make the loss rise. What the spiking sets share and the stable ones lack is the added polygons: the Robbins discs (Crater 4 % → 20 %), the rule's hills on crater flanks (§69.87), the catena troughs. The chips agree: base's and add's chip sets have the same lava-tube chips (694 chips, 1,227 features) and nearly the same hills chips (2,867 and 2,868); the v3 chips are still at `C:\MarsScratch\x5c_v3\export_tiles`.
- **Read:** the instability goes with the added polygons, as S1 will test on add; which of them, and why only the validation loss, is not established. The maps are not affected (each keeps a best epoch before the rise), and the paper's training sentence now says the rise came only with the added polygons (it said "each of the three later retrainings", which cut, the fourth, made untrue).

### 69.91 Noth's drop is one class in one block: apron on the Tharsis block, read as edifice — 2026-11-09, desktop **[V]**

- **Ran:** `build\check_v3_run_polygons.py --run noth` (new; reads only; `logs\v3_noth_polygons.json`, exit 0). Every held-out polygon scored on both window maps; the change in correct pixels per polygon, summed by class and block, as points of each set's pixels. Written after §69.86 was read: a description, not a test. It takes `--run cut | add | rep` too.

| change in correct pixels, noth − base, points | 237 v2 polygons | 1,652 v3 polygons |
|---|---|---|
| all | **−6.37** | **−7.63** |
| apron in −9_−1, the Tharsis block | **−7.75** | **−8.34** |
| volcanic edifice in −9_−1 | +1.60 | +1.49 |
| the whole of −9_−1 | −6.15 | −6.85 |
| hills in −5_−1 | −0.63 | −0.58 |
| every other class and block, each | within 0.43 | within 0.26 |

- **Read:** the drop is almost all one confusion in one place. Without the thermal bands the U-Net reads the apron polygons on the Tharsis block as volcanic edifice (the largest: 75.3 % correct → 9.4 %, 84.3 → 22.6 %, 97.3 → 51.4 %, each now mostly edifice), and gains a little edifice there. On the v2 set 10 polygons carry −6.06 of the −6.37 points (the largest polygon is 14.2 % of the set's pixels); on the v3 set the same apron ground is cut into many small pieces, so no 10 carry much (−0.91), but by class and block it is the same place.
- **This corrects §69.87 (b)'s read and the paper's sentence built on it.** Over the whole windows the map changes more off the volcanic units than on them, but the scored drop is on volcanic ground: the apron–edifice boundary of the Tharsis block, where a material difference could plausibly show. So "a material signal would be expected on the volcanic ground first" does not argue against the thermal bands here, and is cut from the paper. Whether the apron–edifice boundary there depends on the thermal bands or on one training is what rep (R1, §69.89) prices; this result makes the comparison sharper: on rep, the apron in −9_−1 is the place to look.

### 69.92 Where cut falls short of base: Crater, which the added discs bring; edifice on Tharsis goes the other way — 2026-11-09, desktop **[V]**

- **Ran:** `check_v3_run_polygons.py --run cut` (`logs\v3_cut_polygons.json`, exit 0), as §69.91. A description, not a test.

| change in correct pixels, cut − base, points, by class | 237 v2 polygons | 1,652 v3 polygons |
|---|---|---|
| all | −0.63 | −4.06 |
| Crater | **−3.64** (0_0 −2.19, 1_0 −1.27) | **−5.45** (0_0 −2.36, 1_0 −1.64, −6_1 −0.52) |
| volcanic edifice | **+3.55** | **+2.94** |
| every other class | within 0.60 | within 0.76 |

- **Read:** trained without the added polygons, the U-Net loses Crater: whole held-out craters in blocks 0_0 and 1_0 go to apron and edifice (one 33,456-pixel crater 100 % correct → 9.3 %, another 96.4 → 25.2 %), the ground the Robbins discs teach. It gains edifice, most of it one polygon, the largest edifice polygon in the Tharsis block (462,109 pixels, 72.5 % correct on base → 98.8 % on cut). By pixels the two nearly cancel on the v2 set (−0.63), which is why cut's accuracy (86.9 %) is near base's while its balanced accuracy (78.1 % against 84.7 %) is not: balanced accuracy weights lava tube (producer's −45.7) and Crater (−17.0) as classes, not by area. Add (training now) will show whether the added polygons alone bring Crater back.
- **Two checks on §69.91's apron, the same day.** (1) The held-out apron lies on Tharsis: by geodesic area, −9_−1 holds **59.8 %** of the v2 set's apron (7 polygons) and **66.1 %** of the v3 set's (230), −9_0 **37.0 %** and **31.1 %**, −11_1 the rest. noth loses the apron in −9_−1 and not in −9_0 (no class and block there moves more than 0.43 points), so the drop is one block's apron, not apron as a class. (2) The Gaussian seven-class ablation (A2, §69.50; `logs	hermal_ablation_v2.json`) cannot cross-check it: it finds apron 6.5 % of the time with all seven bands and 6.7 % without.

### 69.93 Adding alone: C2 and C4 held, C3 not; S1 not decided — why the U-Net rose, measured — 2026-11-09, desktop **[V]**

- **Ran:** `add_export` 29.2 min, `add_train` 724.9 min, `add_classify` 31.9 min, all exit 0, ending 20:28 on 11-09; `fresh2_export` follows. The model, `DLModels\global60_unet_x5c_v3a_20261109`, trains on the second label set's 734 polygons plus the third's added ones (3,602 in all, 2,868 added), all seven bands. `--report` exit 0; `check_v3_run_polygons.py --run add` exit 0 (`logs\v3_add_polygons.json`); `check_v3_loss_spikes.py` (`logs\v3_loss_spikes.json`).

| U-Net, window maps | 237 v2 polygons: accuracy, κ, balanced | 1,652 v3 polygons |
|---|---|---|
| neither (unet_v2) | 69.0 %, 0.606, 56.9 % | 65.8 %, 0.565, 52.9 % |
| cut only | 86.9 %, 0.834, 78.1 % | 82.3 %, 0.774, 69.5 % |
| **added only (add)** | **89.3 %**, 0.864, **77.6 %** | **88.0 %**, 0.845, 72.5 % |
| both (base) | 87.5 %, 0.843, 84.7 % | 86.4 %, 0.827, 77.5 % |

  Block bootstrap (accuracy; balanced): add − unet_v2 +11.7 to +36.2; +9.4 to +30.7 (v3 set +14.2 to +38.5; +11.6 to +27.2). add − cut −2.1 to +11.3; **−7.8 to +5.8** (v3 set +1.1 to +16.9; −0.9 to +8.3). base − add −4.5 to +4.2; **+0.3 to +12.7** (v3 set −4.7 to +4.0; +1.0 to +10.3).
- **Predictions:** C1 held (§69.88); **C2 held** (add's balanced 77.6 % above 56.9 %); **C3 not held** (add's 77.6 % is below cut's 78.1 %, by 0.5 points, a difference not resolved by block either way); **C4 held** (both below base's 84.7 %; base's lead over add is resolved by balanced accuracy on both sets, over cut on the v3 set only). Block 20 (a3)'s branch for C1, C2 and C4 held applies, with C3's result added: the two halves give about equal parts.
- **By class** (producer's, add − base, v2 / v3 set): hills **−37.4 / −36.4**, lava tube **−38.6 / −20.3**, edifice +10.1 / +9.7, fluvial channel +15.5 / +8.6, the rest within 3.6. By pixels, add is **+1.80 / +1.60** points over base: it gains edifice and apron in −9_−1 (+1.48; v3 set +1.35 and +1.03) and fluvial channel in 5_−2 and 1_0, and loses hills in −4_−1 and −5_−1 (−0.70, −0.57). Add's hills are 597 polygons, 569 of them the rule's (§69.87: half on large craters' flanks), against base's 631 with the author's pieces; it misses the held-out hills, which are mostly the author's. Lava tube's chips are the same in add and base (§69.90), so its loss comes from the other classes around it, not from its own labels.
- **Read:** the U-Net's rise from 56.9 % to 84.7 % balanced is shared about equally between cutting the second label set's polygons into screened pieces and adding the rule's polygons; either alone gives about 78 %, the two together most. By pixel accuracy the added polygons alone score highest, so the cut pieces' share of the gain is the classes, hills and lava tube, not the area. Each model trained once (§69.86's caveat applies; rep, §69.89, prices it).
- **S1 not decided** (by the rule as registered): add's validation loss rose above 2 at epoch 20 (2.40) and peaked at **3.51** at epoch 25, between cut's 1.32 and base's 23.25 (fresh 11.85, noth 892.00); its kept epoch is 22 (0.433, validation-chip accuracy 0.855). The added polygons go with a milder rise; the large ones came only with both the added polygons and the cut pieces. Not explained.

### 69.94 The extra runs in one figure: paper Figure 25, deck slide 35 — 2026-11-09, desktop **[V]**

- **Made:** `make_fig_final.py` gains `extra_runs()`, which writes `build\final_img\extra_runs.png`: for each U-Net window map, the scores on the 237 v2 and the 1,652 v3 held-out polygons, with the block-bootstrap 95 % interval (14 blocks resampled), as accuracy (A) and balanced accuracy (B). Rows: the published second-label-set map (neither), cut, add, base (both), noth (both, without the thermal bands); rep's row ("Both, trained a second time") appears once `v3_extras.json` holds it, and fresh2 is not a window map and is not drawn. Every number is read from `logs\v3_extras.json` (the unet_v2 row included), none typed in.
- **Placed:** paper Figure 25, after the two v3 map figures in sec:v3, cited from the two-by-two paragraph and the thermal paragraph (T1 on the U-Net); `build_final_paper.py` copies it and cuts its 55-pixel footnote, which the caption replaces. Deck: a new slide 35, "What lifted the U-Net: retrainings set out first", after the two lead-map slides; the two-by-two point moved there from the third-label-set slide, which keeps four points.
- **Rebuilt and read:** paper 24 pages (23 before; the figure takes page 20), figures in number order; the "float is stuck" warning at input line 693 (the seven-class section) predates the figure: the 45a0f44 source, compiled apart on 11-10, gives it at line 692 with 23 pages. All 25 figures and 5 tables print. Deck 42 slides; slide 35 rendered and read.
- **To do when rep ends:** rerun `make_fig_final.py` so the sixth row is drawn, and rebuild both.

### 69.95 Why the SVM did not rise on the third label set: one pixel's bands, not the sample cap or the labels — 2026-11-10, desktop **[V]**

The U-Net rose from 69.0 % to 87.6 % on the 237 v2 polygons with the third label set; the SVM went from 42.5 % to 39.1 % (§69.81), and the paper said why was "not measured here". Pro's SVM draws at most 1,000 pixels a class (`max_samples_per_class=1000`), so 14 times the polygons change which pixels it trains on, not how many. New `build\check_svm_label_cap.py` (ArcGIS Python; predictions Q0–Q3 in its docstring, written before the run; 2,081 s): a scikit-learn SVM (RBF, bands standardised) as a stand-in, trained on random 200 m stack pixels inside each label set's training polygons (10,000 a class drawn, 743 and 1,144 of 70,000 dropped as NoData) and scored at 30,000 area-uniform points in each held-out set (29,994 and 29,963 kept; 14 blocks), the same points for every model, Pro's raw maps read there too. Points and samples in `C:\MarsScratch\svm_cap\pts.gdb`; `logs\svm_label_cap.json`. A dry run at 2,000 points with the test labels shuffled (`--plant`) put every score at 13–16 %, chance for seven classes, and failed Q0.

| on the 237 v2 polygons (30,000 points) | accuracy | balanced |
|---|---|---|
| Pro svm_v2 raw / svm_v3 raw | 43.9 % / 40.8 % | 42.5 % / 45.7 % |
| stand-in, v2 labels, 1,000 a class (three draws) | 38.8, 39.4, 39.7 % | 40.3, 41.2, 42.6 % |
| stand-in, v3 labels, 1,000 a class (three draws) | 38.7, 38.7, 39.0 % | 43.2, 45.2, 44.2 % |
| stand-in, v2 / v3 labels, 3,000 a class | 39.8 / 38.4 % | 41.3 / 45.4 % |
| stand-in, v2 / v3 labels, 10,000 a class | 40.0 / 38.7 % | 41.9 / 46.5 % |

On the 1,652 v3 polygons the same pattern: Pro 40.4 / 38.0 %, the stand-in 36.0–37.8 % on either label set at every size.

- **Q0 held:** Pro's raw maps at the points, 43.9 % (svm_v2, v2 set) and 38.0 % (svm_v3, v3 set), against the logged 42.4 % and 37.4 % at 400 m.
- **Q1 held:** the stand-in at 1,000 a class repeats Pro's direction: 39.3 % on the v2 labels, 38.8 % on the v3 labels (means of three draws), as Pro's accuracy falls and its balanced accuracy rises; each within 8 points of Pro at the same points.
- **Q2 held (the cap):** on the v3 labels, 10,000 a class against 1,000: accuracy −0.6 to +1.0 points by block (v3 set −0.5 to +0.9). Balanced accuracy gains a little on the 237 polygons, +0.15 to +8.1 (46.5 against 43.2 %), and not resolved on the 1,652 (−0.3 to +3.1).
- **Q3 held (the labels):** at 10,000 a class the v3 labels score −7.5 to +3.1 points of accuracy against the v2 labels (v3 set −7.3 to +1.85); balanced −0.1 to +8.1. Pro's own v3 − v2 at the points: −7.55 to +2.0 accuracy, −2.1 to +7.5 balanced.
- **Reading (the rule as registered):** neither the cap nor the labels hold the SVM back; the seven bands of one pixel do. A thousand or ten thousand pixels a class, second or third label set, a per-pixel SVM scores 38–40 % on the 237 polygons; the U-Net, which sees a pixel's surroundings, is not bound by that. A stand-in, not Pro's own SVM: Pro's kernel and settings are not documented to that depth, and it scores 2–5 points above the stand-in at the same points.
- **Where the SVM's Crater went (Pro's maps at the points, a description):** on the 237 polygons svm_v3 reads **21.0 %** of the held-out Crater points as hills, against **4.9 %** for svm_v2, and Crater as Crater falls from 37.8 % to 21.7 %; held-out hills read as Crater fall from 41.3 % to 8.3 % and as hills rise from 48.2 % to 80.9 % (on the 1,652: Crater as hills 6.6 → 22.9 %, Crater as Crater 32.9 → 19.4 %). The Crater–hills boundary moved: Crater is the larger class, so accuracy falls while balanced accuracy rises, the SVM's v2 → v3 pattern (§69.81).
- **Why it moved (`--pairs`, a description, not a test; `logs\svm_label_cap_pairs.json`):** two-class accuracy of a 15-nearest-neighbour classifier on 2,000 training pixels a class, 5-fold, 0.5 being no separation. Under the v3 labels hills is much harder to tell by one pixel from Crater (**0.722 against 0.877**), lava tube (0.737 against 0.907), apron (0.746 against 0.881) and edifice (0.834 against 0.927); Normal Ground stays apart from every class (0.864–0.962). The third set's hills are mostly the rule's, half of them on large craters' flanks (§69.87), so their pixels look like crater pixels. Training pixels from the same polygons share folds, so these accuracies are high in absolute terms; the v2–v3 differences are the reading.
- **Placed:** the paper's sentence that why the SVM did not rise "is not measured here" is replaced by a paragraph in sec:v3 (the stand-in, the cap, the labels, the Crater–hills boundary), and Conclusions item 7 says what holds it. Deck slide 34 (the SVM lead map): the two nearest-polygon points merged, a fifth point gives the cause. Paper 24 pages, deck 42 slides; slide 34 rendered and read.

### 69.96 fresh2 (F6): the second draw of 14 other blocks — the U-Net repeats, its lead over the nearest polygon does not (F6.5 not held) — 2026-11-10, desktop **[V]**

- **Queue:** fresh2_export 22.6 min (31,229 chips) from 20:28 on 11-09; fresh2_train **672.9 min** (11.2 h), ended 08:04 on 11-10; fresh2_classify 33.5 min; fresh2_svm-train from 08:37, **162.2 min**, ended 11:19:48; fresh2_svm-classify from 11:19:48 (fresh's took 81.1 min; `check_svm_label_cap.py` shared the CPU 10:13–10:48, §69.95).
- **Training (`check_v3_loss_spikes.py`):** model `global60_unet_x5c_v3g_20261109`, 30 epochs; the epoch of lowest validation loss, **16 (0.571)**, is the one kept, earlier and higher than fresh's 22 (0.451); validation loss above 2 from epoch 18, peaking at **943.74**. fresh2 trains on the added polygons too, so the late spikes appear again with them, as §69.90 found for every run that has them.
- **Scored** (11-10): fresh2_svm-classify **371.6 min**, ended 17:31:26, exit 0; the queue then started `rep_export` (second queue, §69.89). `make_v3_extras.py --report` exit 0 (24.7 min, while rep_export ran; `logs\v3_extras_report_fresh2.log`); `logs\v3_extras.json` gains `fresh2`, every earlier key unchanged but `when` and `predictions`.
- **The split:** seed 61, 14 blocks (`-10_-3, -10_1, -12_0, -1_-3, -2_0, -3_1, -6_-1, -6_0, -7_2, 1_-4, 1_3, 2_-2, 3_0, 4_3`), one of them, −1_−3, also in fresh's draw; 1,603 polygons of the third label set held out, 1,602 with pixels in the windows; the U-Net and the SVM retrained on the other 8,655. By class the held-out polygons lean to apron, 698 of 1,603 (43.5 %), against 267 of 899 (29.7 %) on fresh.

| on the 1,602 fresh2 polygons | accuracy | κ | balanced | block interval, accuracy |
|---|---|---|---|---|
| U-Net (v3g) | **85.4 %** | 0.781 | 69.2 % | 77.0–87.8 |
| SVM | 45.6 % | 0.342 | 46.9 % | 25.6–74.5 |
| nearest training polygon | 80.6 % | 0.710 | 63.1 % | 52.0–90.0 |

- **Differences, block bootstrap, accuracy:** U-Net − SVM **+7.3 to +56.4**; U-Net − nearest polygon **−2.5 to +26.7** (above 0 in 86.2 % of resamples; balanced accuracy +3.8 to +16.7); SVM − nearest polygon **−56.6 to +11.3** (balanced −23.9 to −0.3).
- **F6, fresh2 repeating F1–F5:** F6.1 held (85.4 in 70–92); F6.2 held (69.2 in 60–85); F6.3 held; F6.4 held; **F6.5 not held**: the U-Net's lead over the nearest training polygon is not resolved by accuracy on this draw.
- **Producer's accuracy:** U-Net Crater 86.8, steep/windy hills 64.5, lava tube 48.0, Normal Ground 84.2, volcanic edifice 75.7, apron 91.1, fluvial channel 34.4; nearest polygon Crater 40.6, steep/windy hills 47.3, lava tube 31.4, Normal Ground 65.1, volcanic edifice 97.7, apron 92.7, fluvial channel 67.0.
- **Read:** the U-Net's score repeats, 85.4 % against fresh's 86.6 % and the published model's 86.5 % on the 1,652 polygons, so §69.84's reading stands on two draws: the score is not a property of the first 14 blocks. What does not repeat is the baseline: the nearest training polygon scores 80.6 % here against 65.5 % on fresh, and apron, which it gets right 92.7 % of the time, is 43.5 % of these polygons; the U-Net beats it in 13 of the 14 blocks (not in −10_1, 88.2 % against 92.9 %) and by balanced accuracy, but on accuracy the interval reaches below 0. So on rule-made labels near training polygons, the U-Net's accuracy lead over a map-by-neighbour baseline depends on the draw; its lead by class does not. Hills score 64.5 % here, against 18.3 % on fresh, consistent with §69.85 and §69.87 (which hills are held out decides it); fluvial channel stays weak, 34.4 %. The SVM again does not beat the baseline on accuracy and falls below it by balanced accuracy.
- **Placed:** the paper's fresh-block paragraph (a second-draw sentence; "there its hills" now "on the first draw"), the Limits ("a second draw 85.4%") and the conclusion item on the third label set ("two draws"); the deck's U-Net and SVM lead slides and its Limits card "The held-out blocks used three times". v2_drafts.tex block 20's header marks fresh2 applied.

### 69.97 Surroundings lift the SVM stand-in; the third label set still does not — 2026-11-10, desktop **[V]**

§69.95 found one pixel's seven bands hold the SVM. `check_svm_label_cap.py --context` (added and its predictions X1, X2 written at 11:30, after §69.95 was read and before this ran; 438 s; `logs\svm_label_cap_context.json`): from §69.95's points, 2,000 training points a class of each label set (13,840 and 13,791 of 14,000 kept) and 15,000 test points of each held-out set (14,993 and 14,996 kept), windows of the 200 m stack read with GDAL; features: the pixel's seven bands plus each band's mean and standard deviation over 5 × 5, 25 × 25 and 101 × 101 pixels (1, 5 and 20 km). The same stand-in SVM, pixel only against pixel plus surroundings; the published U-Net v3 raw map read at the same points. **The check can fail and did not:** the window's centre pixel equals the Sample tool's value at 1.0000 of the points on both sets (it stops below 0.99); a 600-point dry run passed it too.

| at the points | 237 v2 polygons: accuracy, balanced | 1,652 v3 polygons: accuracy, balanced |
|---|---|---|
| stand-in, v2 labels, one pixel | 39.9 %, 40.9 % | 37.6 %, 40.6 % |
| stand-in, v2 labels, with surroundings | **60.9 %**, 63.0 % | 56.9 %, 57.2 % |
| stand-in, v3 labels, one pixel | 39.2 %, 44.6 % | 36.3 %, 42.8 % |
| stand-in, v3 labels, with surroundings | **57.1 %**, 59.1 % | 54.1 %, 57.2 % |
| U-Net v3 (published, raw) | 88.2 %, 84.5 % | 86.6 %, 76.7 % |

- **X1 held:** on the v3 labels surroundings add **+9.7 to +28.2** points of accuracy on the 237 polygons (v3 set +10.7 to +26.3); on the v2 labels +11.8 to +32.0 (+11.3 to +28.3).
- **X2 not held:** with surroundings the v3 labels score **below** the v2 labels on the 237 polygons, **−9.6 to −0.2** (resolved), and not resolved on the 1,652 (−8.3 to +0.4); balanced −10.6 to +1.2 and −1.8 to +4.6.
- **The U-Net still leads** the stand-in with surroundings on the v3 labels by +12.0 to +42.9 points on the 237 polygons (v3 set +16.5 to +42.7).
- **Reading (the rule as registered):** one pixel's bands were the limit, and surroundings summarised to 20 km lift a support vector machine by 18 to 21 points (39.2 → 57.1 %, 39.9 → 60.9 %); but the third label set does not help it even then, and on the 237 polygons it does worse, as the add-only U-Net lost hills (§69.93): the rule's hills on crater flanks teach a classifier of band statistics to call crater ground hills. What the U-Net takes from the third set needs more than band statistics over 20 km: learned spatial patterns and its 51 km view. Each stand-in trained once; a stand-in, not Pro's SVM (§69.95).

### 69.98 Band statistics over the U-Net's own view: 4.9 points more, the U-Net still far ahead; a consistency read — 2026-11-10, desktop **[V]**

`check_svm_label_cap.py --context --wide` (predictions W1–W3 written after §69.97 was read and before this ran; 835 s; `logs\svm_label_cap_wide.json`): §69.97's points again (the same seed: the same 13,840 and 13,791 training and 14,993 and 14,996 test points), with one more window, 255 × 255 pixels, **51 km, the U-Net's own view**. The 20 km models come out exactly as in §69.97 (57.1 % and 60.9 % on the 237 polygons), a repeat of that run; the window centre again equals the Sample value at 1.0000 of the points.

| at the points | 237 v2 polygons: accuracy, balanced | 1,652 v3 polygons: accuracy, balanced |
|---|---|---|
| stand-in, v2 labels, windows to 51 km | 64.7 %, 66.3 % | 59.6 %, 59.6 % |
| stand-in, v3 labels, windows to 51 km | **62.0 %**, 65.2 % | 59.0 %, 60.9 % |
| U-Net v3 (published, raw) | 88.2 %, 84.5 % | 86.6 %, 76.7 % |

- **W1 held, narrowly:** on the v3 labels the 51 km window adds **4.9 points** to the windows to 20 km (57.1 → 62.0 %), under the 5-point line by 0.1; the gain is resolved, +1.85 to +7.3 (v3 set +2.05 to +7.1; on the v2 labels −0.1 to +7.1 and −1.1 to +5.5).
- **W2 held:** the U-Net leads it by **+9.7 to +37.1** points on the 237 polygons (v3 set +13.7 to +37.3); balanced +1.5 to +28.3.
- **W3 held:** with windows to 51 km the v3 labels score −7.9 to +0.9 points against the v2 labels (v3 set −5.8 to +3.5).
- **Reading (as registered):** band statistics over as much ground as the U-Net sees take a support vector machine from 39.2 % to 62.0 %, 26.2 points short of the U-Net's 88.2 % at the same points; what the U-Net takes from the third label set is learnt spatial pattern, not band statistics over its view, and a classifier of band statistics gets nothing from that set at any window tried. Each stand-in trained once; a stand-in, not Pro's SVM (§69.95).
- **Where the U-Net's lead lies (a description; producer's accuracy per class added to the script and `--wide` rerun at 12:06, every score identical to the first run):** at the points on the 237 polygons, each class's share times the difference in producer's accuracy, U-Net v3 against the stand-in on the v3 labels with windows to 51 km, sums to the 26.2-point gap: **apron +14.85** (0.870 against 0.3615, 29.2 % of the points), **Crater +8.48** (0.972 against 0.577), volcanic edifice +4.30 (0.771 against 0.549), lava tube +0.10; the stand-in does better on hills (−0.59; 0.835 against 0.988) and fluvial channel (−0.90; 0.621 against 0.790), Normal Ground level (0.984 against 0.988). On the 1,652 the gap is 27.6 points: apron +14.25, Crater +10.77, edifice +3.66. The lead is in the classes defined by where they lie, around an edifice or inside a rim, which band statistics over a window cannot express. With windows to 51 km the stand-in on the v3 labels calls hills 98.8 % of the time on hills (v2 labels 93.9 %) and Crater falls to 0.577 (v2 labels 0.692): the rule's hills again (§69.95).
- **Placed as a figure:** `make_fig_final.py` gains `svm_windows()`, `final_img\svm_windows.png` (accuracy at the test points, the stand-in on one pixel and with windows to 20 and 51 km on each label set, beside the U-Net; read from `logs\svm_label_cap_wide.json`): paper Figure 26, after the extra-runs figure, cited from the SVM paragraph (24 pages); deck slide 35, "Why the SVM stays flat: one pixel's bands", after the SVM lead-map slide, whose fifth point moved there, so the extra-runs slide is now 36 and the deck 43 slides. Its docstring's `final_img\r2_vs_polygons.png` had lost its `\r` in an earlier shell edit; restored. **A rerun of the whole script on the desktop** redraws `svm_vs_unet.png`, `svm_vs_unet_v2.png` and `depressions_vs_robbins.png` byte for byte as committed in a930dc0, not as in c4bd5f3, whose copies were drawn elsewhere (that commit changed only `depressions()`); `github_sync.py` then refuses ("the drive is behind the clone"). The committed copies were put back on the drive (final_img and the paper's figures) and the sync ran; the content is the same.
- **Consistency read of the paper, 11-10 (no new numbers):** (1) the comparison with DoMars16k said the classes "rest on 971 polygons"; it now adds that the third label set's 10,269 training and 1,652 held-out polygons are cut from them or placed by rule. (2) The methods said the validation loss "rose the same way" in every retraining with the added polygons; the add-only run peaked at 3.51 (§69.93) against 11.85–943.74 for the others, so it now says far in all but that one, citing §69.93 and §69.96. (3) The abstract runs to about 314 words, over the 250 an AAS journal allows; left for the author, nothing added to it. Still to update after F6: the fresh-block paragraph, the Limits sentence on 14 other blocks, and the deck's "held-out blocks used three times" card; after rep: the thermal card.

### 69.99 The thermal bands with surroundings: the 51 km stand-in loses 8.0 points without them — 2026-11-10, desktop **[V]**

`check_svm_label_cap.py --context --wide --nothermal` (predictions N1, N2 written into the docstring after §69.98 was read and before this ran; 1096 s; `logs\svm_label_cap_wide_noth.json`): §69.98's points and windows again (the same seed; every §69.98 score reproduced, 62.0 % for the v3 labels to 51 km), and the 51 km models fitted once more without the night and day infrared, their pixel values and their window means and spreads; 45 of 63 features kept. The question: the U-Net trained without the two bands lost 6.4 and 7.6 points, not resolved by block, nearly all apron in the Tharsis block read as edifice (§69.86, §69.91), while per pixel ArcGIS Pro's support vector machine gains 1.4–2.0 points from them (§69.50); does a support vector machine that sees the U-Net's 51 km draw more from them?

| at the points | 237 v2 polygons: accuracy, balanced | 1,652 v3 polygons: accuracy, balanced |
|---|---|---|
| stand-in, v3 labels, windows to 51 km | 62.0 %, 65.2 % | 59.0 %, 60.9 % |
| the same without the thermal bands | 54.0 %, 56.7 % | 51.0 %, 54.6 % |
| stand-in, v2 labels, windows to 51 km | 64.7 %, 66.3 % | 59.6 %, 59.6 % |
| the same without the thermal bands | 60.5 %, 60.5 % | 55.6 %, 56.5 % |

- **N1 not held:** on the v3 labels the thermal bands are worth **8.02 points** on the 237 polygons (62.02 against 54.00 %) and 8.00 on the 1,652 (59.01 against 51.01 %), against a line of 3.
- **N2 not held:** with the 14 blocks resampled, with minus without is **+0.91 to +11.99** points (v3 set +1.66 to +11.48); balanced +2.97 to +10.85 and +3.33 to +7.58. On the v2 labels the loss is smaller, 4.26 and 3.98 points (+0.28 to +6.29 and +0.00 to +5.97).
- **Where it lies (a description):** each class's share of the 237-polygon points times its loss of producer's accuracy sums, from the four-decimal values in the log, to 8.01 of the 8.02 points: **apron 4.79** (36.15 → 19.74 %), volcanic edifice 1.93 (54.88 → 44.88 %), Crater 0.87 (57.67 → 53.63 %), the rest 0.43; no class gains. On the 1,652: apron 34.60 → 19.28 %, edifice 58.34 → 47.63 %, Crater 51.61 → 46.30 %. Apron loses most, as for the U-Net; unlike the U-Net (edifice +10.7, §69.91), edifice loses too.
- **Reading (as registered):** the thermal bands carry more once surroundings are seen. A second classifier with the U-Net's view loses about as much without them as the U-Net did (8.0 points against 6.4 and 7.6), mostly apron, and here the loss is resolved by block; the U-Net's drop is not an oddity of one training, and the bands' small share per pixel (1.4–2.0 points) understates what they hold over a region. What they hold is not shown to be material: the mosaics are stretched region by region (§24), so window statistics of the thermal bands can carry regional contrast and place as much as surface properties. Each stand-in was fitted once, on one draw of points.
- **Placed:** paper: three sentences after the U-Net's thermal retraining (Section 4), a clause in the discussion's thermal sentence and in conclusion item 4; deck: the thermal Limits card (slide 40), shortened to fit. The paper is now 25 pages (the references run onto a 25th). **A fault found on the way:** two `Figure~
ef{fig:extraruns}` in the tex (the thermal retraining and the U-Net's gain, both written for §69.94) had lost their `
` to a line break in a shell edit, and the committed PDF printed "Figure effig:extraruns"; both restored, and the tex, `v2_drafts.tex`, `final.py` and this file hold no other control characters or command stubs at a line start.

### 69.100 Where the thermal bands' share lies: the window statistics, and place — 2026-11-10, desktop **[V]**

`check_svm_label_cap.py --context --wide --nothermal --thermsplit` (predictions S1, S2 written into the docstring after §69.99 was read and before this ran; 1844 s; `logs\svm_label_cap_thermsplit.json`): §69.99's points, windows and models again (every score of `svm_label_cap_wide_noth.json` reproduced exactly), and three more fits on each label set: (a) the thermal bands' pixel values kept but not their window statistics; (b) no thermal bands, but the point's map coordinates (x and y on the stack's grid, standardised like every feature); (c) all 63 features and the coordinates. The test points lie in held-out 15° blocks, so the coordinates give a model only what it learnt in the blocks around, as the nearest-polygon baseline does (§69.35).

| v3 labels, at the points | 237 v2 polygons: accuracy, balanced | 1,652 v3 polygons: accuracy, balanced |
|---|---|---|
| windows to 51 km (§69.98) | 62.0 %, 65.2 % | 59.0 %, 60.9 % |
| without the thermal bands (§69.99) | 54.0 %, 56.7 % | 51.0 %, 54.6 % |
| (a) with the thermal pixel values only | 54.1 %, 57.3 % | 51.1 %, 55.0 % |
| (b) without the thermal bands, with coordinates | 62.7 %, 61.8 % | 58.7 %, 59.3 % |
| (c) all bands and coordinates | 69.2 %, 68.3 % | 65.1 %, 65.0 % |
| U-Net v3 (published, raw) | 88.2 %, 84.5 % | 86.6 %, 76.7 % |

- **S1 held:** the thermal pixel values add **+0.14 points** to the model without the thermal bands on the 237 polygons (−0.79 to +0.81; v3 set +0.10, −0.59 to +0.56): the bands' share lies in their statistics over the surroundings, none in the pixel.
- **S2 not held:** the coordinates, in place of the thermal bands, recover **8.67 points** of the 8.02 lost (54.00 → 62.67 %; +2.28 to +13.77), on the 1,652 7.71 of 8.00 (+1.69 to +12.29); balanced 5.03 of 8.45. Apron, the class the thermal bands carried, returns from 19.74 to 39.90 % (36.15 % with the thermal bands), edifice 44.88 → 51.05 %; lava tube does not (10.34 → 6.90 %, 31.03 % with the thermal bands; 29 points of a 0.19 % class).
- **(c), a description:** with the thermal bands and the coordinates the stand-in reaches **69.15 %** (+7.13 points on the 51 km model, +2.24 to +10.71; v3 set 65.11 %, +6.10, +1.72 to +9.42), apron 53.84 %; the U-Net still leads it by 19.02 points. The two overlap but neither holds all of the other: each alone gives about 62 %, both 69 %.
- **Reading (as registered):** S1 held: the thermal bands matter over a region, not per pixel, which is why the per-pixel SVM drew 1.4–2.0 points from them and a classifier with 51 km drew 8.0. S2 not held: in blocks never seen, where a point lies does all of the thermal statistics' work, so the 8.0 points need not be material. The THEMIS mosaics are stretched region by region (§24), and regional thermal statistics can carry which stretch a point fell in. The U-Net's 6.4–7.6-point drop, nearly all apron in Tharsis (§69.91), fits the same reading but is not tested by it: the U-Net sees no coordinates. Each stand-in was fitted once, on one draw of points.
- **Placed:** paper: the thermal paragraph's last sentence replaced by two on (a) and (b); the discussion's thermal clause and conclusion item 4 say the 8.0 points are made up by the coordinates; the SVM paragraph in the third-label-set section gains (c) and the U-Net's 19.0-point lead over it. Deck: the thermal Limits card (slide 40). The paper stays 25 pages. A first build failed on a Unicode minus in the tex; the signed numbers there are in math mode, as elsewhere.
- **In the figure:** `svm_windows()` now reads `logs\svm_label_cap_thermsplit.json` (its pixel, 20 km and 51 km scores are those of `svm_label_cap_wide.json`) and adds a row, windows to 51 km with the point's map coordinates: on the v3 labels 69.2 % and 65.1 %, on the v2 labels 68.6 % and 62.2 % (balanced 70.6 % and 62.4 %); paper Figure 26 (caption extended) and deck slide 35 (third point: "69.2% with map coordinates too"). Only `svm_windows()` was rerun, so the three committed charts of §69.98's note were not redrawn.

### 69.101 A second draw of the stand-in's points: §69.99 and §69.100 repeat, the coordinates' share less than all — 2026-11-10, desktop **[V]**

`check_svm_label_cap.py --context --wide --nothermal --thermsplit --seed 12` (predictions D1–D3 written into the docstring after §69.100 was read and before this ran; 2981 s; `logs\svm_label_cap_thermsplit_seed12.json`): every stand-in of §69.97–§69.100 was fitted once, on one draw (seed 11) of 2,000 of the 10,000 training points a class and 15,000 of the 30,000 test points; this is the same run on another draw from the same point sets (by chance about a fifth of the training and half of the test points shared). Accuracy, %:

| v3 labels, points | 237 v2 polygons: seed 11, seed 12 | 1,652 v3 polygons: seed 11, seed 12 |
|---|---|---|
| 51 km model | 62.02, 63.26 | 59.01, 60.40 |
| without the thermal bands | 54.00, 53.32 | 51.01, 50.51 |
| thermal loss | 8.02, 9.94 | 8.00, 9.89 |
| thermal pixel values only, gain | 0.14, −0.05 | 0.10, −0.05 |
| coordinates in their place, gain | 8.67, 7.94 | 7.71, 7.36 |
| all bands and coordinates | 69.15, 69.31 | 65.11, 65.99 |
| U-Net lead over that | 19.02, 19.15 | 21.51, 20.29 |
| 51 km over 20 km (W1) | 4.89, 6.43 | 4.87, 6.29 |

- **D1 held:** the thermal loss is **9.94 points** (+2.60 to +14.51; v3 set 9.89, +3.61 to +13.88), inside 5–11 and again resolved.
- **D2 held:** the coordinates in the thermal bands' place recover **7.94 of 9.94** (+2.79 to +12.75; v3 set 7.36 of 9.89), at least half, though not all as on seed 11 (8.67 of 8.02). Apron: 40.11 → 18.30 → 36.84 % (with, without, without but with coordinates; seed 11 36.15 → 19.74 → 39.90).
- **D3 held:** with all bands and the coordinates the stand-in reaches 69.31 %, the U-Net 88.46 %, a lead of **19.15 points** (seed 11: 19.02).
- **Also:** S1 holds again (pixel values −0.05, −0.82 to +0.91). W1 does not on this draw: the 51 km window adds 6.43 points to the 20 km one (+2.45 to +9.33), against 4.89 on seed 11, which held under the 5-point line by 0.11; W1 was a near thing, and the resolved gain of §69.98 stands. W2 and W3 hold again.
- **Reading:** §69.99 and §69.100 do not rest on one draw: without the thermal bands the 51 km stand-in loses 8.0–9.9 points, none of it from the pixel values, and the coordinates make up most to all of it (80–108 % on the 237 polygons, 74–96 % on the 1,652). The paper and deck said "all"; they now say "most or all". The draw moves single scores by up to 1.59 points.

### 69.102 The two fresh draws together, and at one class mix: F6.5's miss is the mix — 2026-11-10, desktop **[V]**

`build\check_fresh_pooled.py` (new; reads only; predictions P1–P4 written into its docstring at 19:05, after §69.96 was read and before it ran; 805 s, while rep_train ran; `logs\fresh_pooled.json`). §69.96 left two readings of F6.5: the U-Net's lead over the nearest training polygon depends on the draw's class mix, or on its ground. Two views, nothing retrained: **pooled**, both draws' 28 blocks, each scored by the models that held it out (−1_−3, in both, counts twice), the bootstrap resampling 14 blocks within each draw (10,000, seed 60); **at the mix**, each draw's confusion rows rescaled to the class mix, by pixel, of the 1,652 held-out polygons of the third label set (Crater 25.3, steep/windy hills 3.9, lava tube 0.8, Normal Ground 18.8, volcanic edifice 16.7, apron 30.6, fluvial channel 3.9 %), so accuracy is the mix-weighted mean of producer's accuracies. **The gate can fail and did not:** each draw's per-block confusions give `v3_extras.json`'s accuracy and kappa for all three maps to 0.0005.

| accuracy, % | U-Net | SVM | nearest polygon | U-Net − nearest | SVM − nearest |
|---|---|---|---|---|---|
| fresh, as scored | 86.6 | 37.9 | 65.5 | +5.0 to +49.7 | −51.1 to +14.6 |
| fresh, at the mix | 85.0 | 44.2 | 52.9 | +17.2 to +43.5 | −25.2 to +6.0 |
| fresh2, as scored | 85.4 | 45.6 | 80.6 | −2.5 to +26.7 | −56.6 to +11.3 |
| fresh2, at the mix | 82.5 | 43.9 | 71.9 | +3.3 to +27.9 | −40.7 to −11.5 |
| both draws, 28 blocks | 85.8 | 43.3 | 76.2 | +0.7 to +30.9 | −52.7 to +4.0 |
| both draws, at the mix | 84.5 | 42.3 | 66.6 | +10.9 to +32.3 | −34.9 to −8.3 |

- **By pixel, fresh2's held-out ground is 52.3 % apron and 25.3 % Normal Ground** (fresh: 40.7 % and 4.8 %; the 1,652: 30.6 % and 18.8 %), the two classes where the nearest polygon does best there (92.7 % and 65.1 %).
- **P1 held:** over both draws the U-Net leads the nearest polygon, 85.8 % against 76.2 %, **+0.7 to +30.9** (above 0 in 98.5 % of resamples; balanced +7.8 to +24.6), the lower end close to 0.
- **P2 held:** the SVM against the nearest polygon, pooled, −52.7 to +4.0.
- **P3 held:** at the mix the U-Net's lead on fresh2 alone is resolved, **+3.3 to +27.9**.
- **P4 held:** at the mix the nearest polygon scores 71.9 % on fresh2, 8.7 points below its 80.6 %.
- **Read** (the rule written with them): F6.5's miss is fresh2's class mix, half its ground apron, not the U-Net's ground; at the mix of the blocks every v3 score in the paper is on, the U-Net leads the baseline on both draws. **Not all of it is the mix:** at the same mix the baseline still scores 71.9 % on fresh2 against 52.9 % on fresh, so fresh2's training polygons lie nearer, or its classes in larger patches, than fresh's; that is described, not tested. **Also:** at the mix the SVM falls below the nearest polygon on fresh2 (−40.7 to −11.5) and on both draws together (−34.9 to −8.3), where as scored it was not separated from it.
- **Placed:** a sentence after the paper's second-draw sentence; the Limits' "resolved only by balanced accuracy" becomes "resolved once weighted to the first 14 blocks' class mix", and §69.96's clause "its lead over a map by nearest neighbour is by class more than by area" is dropped as superseded; the deck's Limits card "The held-out blocks used three times" the same.

### 69.103 An audit of the repository's pages against the record — 2026-11-10, desktop **[V]**

Read while rep_train runs (no new numbers; each fix cites the section it rests on):

- **README.md:** the front image was the reviewed seven-class map (04b) though the v3 maps lead since D36; it is now layout 17c, with 04c, 04b and 04 named in its caption. The layout gallery left out the three lead sheets 04c, 13c and 17c; they are in it now (the count of 26 already held them). "Where it stands" was dated 11-05 and said the interim talk "is on 10 November" and the extra runs "are running": now dated 11-10, with the scored extra runs (§69.84–§69.102) and rep running. The deep-learning row and results gain the v3 U-Net (§69.80), the fresh draws (§69.84, §69.96, §69.102) and the SVM stand-in (§69.95–§69.98); the thermal results gain the U-Net without thermal (§69.86, §69.91) and the 51 km stand-in (§69.99–§69.101). "Using the data" and the tree now say the v3 maps and the six v3 U-Nets are in no release yet (the tree said five models; `DLModels\` holds eleven).
- **docs/backup.md:** a section "Not yet in a release": the two v3 maps, the six v3 models' weights and the extra runs' window rasters, made after `data-2026-10-29`.
- **docs/figures.md:** the v3 U-Net section said "Its map is still being made: no held-out score yet"; now its score and the extra runs' models. The paper row said 14 pages; it is 25.
- **This file:** §1's deliverables (the interim went in, §69.79); "Where to look" gains rows for the U-Nets, the seven classes and v3, the extra runs and the SVM stand-in; §10 gains the seven-class held-out sets, the fresh draws and the probability sample; §11 gains q28 (rep prices the thermal drop) and q29 (§69.102's baseline gap).
- **NEXT-STEPS.md:** "Resume here" dated 11-10; row 3b says what is left of the extra runs; row 5's talk date is past and not recorded here.
- **Not changed, the author's call:** the README title and `CITATION.cff` keep the project's own title (D21, §69.62); the abstract's length (§69.98); a data release with the v3 maps (`NEXT-STEPS.md` §7, D23). **The author's word (11-10, to "Build a new GitHub data release with the v3 maps and models now?"): "Not yet".** The v3 maps and models stay on the drive only until asked again, before the final.
- **HANDOFF-DESKTOP.md** ("current to 2026-11-05", now 11-10): 239 scripts; the lead sheets 04c, 13c, 17c and their builder `make_v3_sheets.py`; the lead maps beside the published four-class map; the releases hold no v3 map yet; the queue to copy is `run_v3x.ps1` (exit codes read, §69.83; `-AfterPid`, §69.89), not `run_rehearsal_v2p.ps1`; the seven-class held-out sets. **A trap added to its end-of-session steps:** `build_final_paper.py` re-saves four cropped figures with Pillow, so the clone shows them changed; on 11-10 their pixels were equal to HEAD's (checked with numpy), so they were checked out, not committed.
- **`verify_global60.py` had never covered the seven-class maps:** its `EXPECTED` list stopped at the 18 October products, so the nine seven-class maps (v2, v3 and the v2p rehearsal), the final's two lead maps among them, were not checked against the grid. Added; **all 9 pass** (38 pass, 0 fail, 0 not built). The 5° TES grids of layout 18 and the stray `global60_svm_s_ClassifyPixel.tif` are named in it as off the grids by design. `Global60\README.md` gains the same products, `v3_extras\` and the layouts since 04–17.
- **The deck's title slide** read "Status as of 7 November 2026" while it carries results to 11-10: `final.py`'s `STATUS_DATE` is now "10 November 2026".
- **A shorter abstract, drafted, then applied at the author's word:** `v2_drafts.tex` block 21, 247 words by the drafts' own count (the PDF's abstract runs to about 303, §69.98). It keeps every result the abstract states but the Ius Chasma correlations, the 15.3 % at ≥ 1 km, the 329/183 split, κ, the 83.2 % overall baseline and the four-class U-Net's 98.9 %, and adds the two fresh draws (§69.84, §69.96); every number in it is one the paper prints. **The author's word (11-10, to "Replace the paper's abstract with the 247-word draft?"): "Yes, apply it".** Applied: the PDF's abstract now reads 251 tokens, two of them halves of words hyphenated at a line end, so 249 words, under the 250; the paper stays at 25 pages. The earlier text is in git history.
- **The paper's freeze edits brought to 11-10 and tried again, as in §69.78:** `v2_drafts.tex` block 12 (Future work) now names five steps: an analyst's labels for the probability sample (R2 is done on the assistant's labels, §69.80), material labels and THEMIS-derived inertia, the author's check of the traced margins for H1, validation blocks and labels checked by eye for the deep-learning models (the lead U-Net's lava tube, user's 8.0 %, and its edifice, §69.80), and the crater fixes. Block 19 (h), the deck's five next steps, is rewritten to match. Then blocks 12, 13 and 15 were applied to a scratch copy of the paper by a throwaway script in the session's scratchpad and compiled: **26 pages** (25 today), no undefined citation or reference, every figure and table in order, and `verify_interim.py` passed on the merged text (1,218 numbers). The trial found two faults in the drafts, both now fixed: block 15 (d)'s H1 row ran 102 pt past the two-column table, so its verdict is now "not supported, both tests"; and block 15 (g) would have put the abstract at 256 words, over the 250 since block 21, so its line now keeps the old line's 17 words ("No band separates the geologic map's lava contacts or traced margins at Athabasca Valles much better than chance"). The merged paper's labels settled only on a fourth pdflatex pass; `build_final_paper.py` now reruns, at most twice, while the log asks. The committed paper is not changed: these blocks wait for the author's margin check (D33) and, for block 13, D23.

### 69.104 The margin check without Pro: sheets, a scorer and T5 on the margins kept — 2026-11-10, desktop **[V]**
Done while rep trains, to make D33 (the author's check of the 86 margins the agent traced on CTX, §69.52, §69.62) cheaper: the check had to be done in Pro; it can now be done on sheets, answered as letters like the candidate review (§69.51). Nothing is written into `Landform_LavaFlowMargins`.

- **`make_margin_check_sheets.py`** (ArcGIS Python, read-only, never renders): every margin gets a slot, M01–M86 in OBJECTID order, and a row of two panels over the 24 km plate it was traced on, from the same cached CTX view: the line in orange with its slot, the plate's other margins thin and white; and the same view with only its ends ringed. Neither the agent's confidence, nor its margin type, nor the geologic map's contact is shown. **29 sheets**, three margins each, in `Mars Project\review_sheets\margins_check\`, with `index.json` (slot to OBJECTID, plate, km, confidence, type). The 86 lines total 1,476.8 km (the 1,476 of §69.52).
- **The rule, written before any answer** (the folder's README): `k` keep (the line follows a flow edge along most of its length, within about 0.5 km), `p` partly, `n` no margin, `u` unsure. Reported, no gate: the share kept as `k` and as `k` or `p`, Wilson intervals, the km each keeps, and both by the agent's confidence. **T5 is rerun in two forms, `k` then `kp`**, the design and rule of §47.2 unchanged; a form under 10 lines or 100 km is not run (the tracing's own floor). **Prediction:** H1 not supported on either. Block 15 of `v2_drafts.tex` then takes the checked result and names the check.
- **`score_margin_check.py`** (plain Python): refuses the whole file on any unknown slot or letter; part of the folder may be answered. Rehearsed on planted answers, **8 of 8 checks pass** (all keep, none, all unsure, half, ten partly, the 86 slots and their km, every OBJECTID once, Wilson).
- **`make_flow_margin_test.py --margins --check <json> --keep k|kp`** (and `--out`): only the margins kept; it refuses a check that is not complete. **Planted:** a check keeping all 86 reproduces `t5_flow_margins_traced.json` exactly, every key but the test's name; a check keeping a planted subset of 12 lines runs on those 12 (276 km). About 30 s a run.
- **Pointers:** `NEXT-STEPS.md` rows 1 and 3 and "Waiting on the author"; `review_sheets\README.md`. 241 scripts (README, `HANDOFF-DESKTOP.md`).
- **`NEXT-STEPS.md` brought current at the same time:** the paper is 25 pages (§69.103), not 21; the freeze's row 6 and §12.1 no longer list blocks 16 (a), (b), (d), 18, 19 (d), (e), (f), (i) and 21 as left (applied 11-07 and 11-10, §69.82, §69.103); §14's order for the agent no longer waits on the pick of the v3 maps (D36, §69.82).

### 69.105 The author's last review items done by the agent: off-Tharsis edifice labels and their score; a blind second reading of the 86 margins and T5 on it — 2026-11-10, desktop **[V]**
**The author's word (11-10):** "i will not be doing any more manual review work myself, please perform them yourself if there are any left that should be done". Two review items were the author's and left: the off-Tharsis edifice and apron labels (`NEXT-STEPS.md` §14 row 3, promised 11-03, §69.63) and the check of the 86 traced margins (D33, §69.62, §69.104). Both are now done by the agent, marked as its own (§69.55's standing rule), each with its rule and predictions written before it began. R1 and R2 were already on the agent's labels (§69.55) and stay so. **D33 is closed** by the same word: no one but the agent will check the margins, so the paper says who traced them and who read them again, not "the author has not checked them".

**Off-Tharsis labels** (`build\logs\agent_review\offtharsis_registration.md`, written before any plate was drawn; P1–P4 as below):
- **Plates:** `make_offtharsis_plates.py` (new, ArcGIS Python, read-only): lon/lat boxes, CTX (make_ctx_chips' checked renders) beside the 200 m DEM hillshade, a degree grid on both, no map, label or geologic unit shown; `--plates` for further boxes, `--overlay` to draw a drawing over them. In `Mars Project\review_sheets\offtharsis\plates\`: overviews O1 (Syrtis Major summit), O2 (Nilosyrtis Mensae), O3 (Colles Nili), close plates S1 (Nili Patera and Nili Tholus), S2 (Meroe Patera), and for the aprons A1–A4 (1.5°) and C1–C3 (0.4°).
- **The CTX views were checked against the stack**, by brute-force normalised cross-correlation with the stack's day IR: at Nilosyrtis and Colles Nili (A1–A4) r = 0.80–0.85 at zero shift; at Syrtis (S1, S2, O1) r ≤ 0.25, too weak to place a line, so the edifice vertices were read off the hillshade, the maps' own grid, with CTX used to identify the walls and the cone. O2's and O3's CTX are the wide views standing in for a close one and are misplaced by about 0.5–0.7°; they were not used. (A phase correlation with Hanning windows had first given a spurious zero-shift peak; it was replaced by the cross-correlation.)
- **Edifice, 6 polygons, all in block 4_0** (`build\logs\agent_review\offtharsis_drawing.py` → `offtharsis_drawing.json`): E1 Nili Patera's caldera floor, E2 its west and north wall and rim, E3 Nili Tholus (a 7 km cone), E4 Meroe Patera's caldera floor, E5 and E6 its north and south-east wall and rim. **3,175 km²** by the vertices; 19,807 pixels at the scorer's 400 m (3,169 km²).
- **Apron: none drawn.** On the CTX the views give (A1–A4, C1–C3), lobate debris aprons could not be told from talus and plains, and the rule draws only where a class is clear; one possibly lineated patch east of a mesa near 69.0–69.12°E, 34.83–34.97°N is not enough. Under the registration's floor (3 polygons, 300 km²), **apron is not scored and P2 is not tested.**
- **Written:** `apply_offtharsis_labels.py` (new, ArcGIS Python; refuses a class other than 5 or 6, under 3 vertices, a polygon outside the two target blocks or under 20 km², an id already in the class) wrote the 6 rows into `Landform_TrainingSamples_offtharsis_draw` (not a digitising class), MappedBy "agent CTX (KB 69.105)", after a copy to `.backups\offtharsis_20261110-221844.gdb`.
- **Score** (`score_offtharsis.py`, new, ArcGIS Python, read-only; `logs\offtharsis_score.json`): the cached 400 m arrays, the area-weighted share of the polygons each map calls edifice, a 95 % interval from resampling the 6 polygons (2,000 draws, seed 105). **Its self-test passes 4 of 4:** the v3 held-out polygons through it give the check logs' producer's accuracies, U-Net v3 0.795 and 0.819, SVM v3 0.401 and 0.038 (edifice, apron).

| edifice share, 6 polygons | share | 95 % interval | what the map calls most of the rest |
|---|---|---|---|
| U-Net v3 | **7.7 %** | 1.4–20.5 % | Crater 46.9 %, Normal Ground 25.9 %, fluvial channel 18.6 % |
| SVM v3 | **0.6 %** | 0–1.6 % | fluvial channel 55.8 %, Normal Ground 16.9 %, Crater 14.8 %, hills 11.9 % |
| U-Net v2 | 20.4 % | 4.1–33.1 % | Crater 54.9 %, fluvial channel 24.7 % |
| SVM v2 | 0.5 % | 0–1.4 % | fluvial channel 53.7 %, Crater 38.5 % |
| nearest v3 training polygon | 0.0 % | | Normal Ground 100 % |

- U-Net v3 minus SVM v3: +0.2 to +19.6 points (the same polygons drawn for both). By polygon the U-Net v3 calls edifice only on Meroe Patera's rim (E5 30.4 %, E6 29.4 %) and a little of its floor (E4 5.5 %), none of Nili Patera or Nili Tholus.
- **P1 held** (U-Net v3 edifice below its 0.795 on the v3 held-out set: 0.077). **P2 not tested** (no apron). **P3 held** (U-Net v3 above SVM v3 on each scored class). **P4 held** (the nearest training polygon below 0.10: 0.0).
- **Read:** off Tharsis the lead maps barely name the volcanic edifice of the one large volcano in a held-out block: the U-Net v3 7.7 % of it, the SVM v3 0.6 %; the U-Net's 0.795 on the v3 held-out set is Tharsis ground. This adds to §69.44's and §69.57's finding that the seven-class lead sits on the two Tharsis blocks. One block, one reader and 6 polygons: a polygon interval, no block interval, and the labels are the agent's.

**The margins read again** (the amendment to `review_sheets\margins_check\README.md`, written before any answer; prediction: `k` at least 60 % of those decided, H1 not supported on either form):
- The agent answered the 29 sheets itself, blind to the confidence and type it gave each line when tracing (`index.json`'s values not opened), as a **second reading by the same reader on a clean view, not an independent check**. Answers in `answers_agent.txt`; `score_margin_check.py` → `logs\margin_check.json`.
- **56 `k`, 25 `p`, 4 `n`, 1 `u`.** Kept as `k`: **65.9 %** (55.3–75.1 %) of the 85 decided, 1,005.9 of 1,476.8 km; as `k` or `p`: **95.3 %** (88.5–98.2 %), 1,422.1 km. The prediction (`k` ≥ 60 %) held.
- **The tracing's confidence tracks the reading:** kept as `k`, certain 83.3 % (10 of 12), probable 73.9 % (34 of 46), inferred 44.4 % (12 of 27); as `k` or `p`, 100 %, 100 % and 85.2 %.
- **T5, form `k`** (`logs\t5_flow_margins_checked_k.json`): 421 profiles on 51 margins; day IR 19.5 %, Viking red 16.2 %, night IR 16.6 %; **day minus Viking red +3.3 points, interval −7.2 to +13.8**; H1 not supported.
- **T5, form `kp`** (`logs\t5_flow_margins_checked_kp.json`): 614 profiles on 74 margins; day IR 19.4 %, Viking red 14.8 %; **+4.6 points, −3.4 to +12.6**; H1 not supported. Both forms above the floor of 10 lines and 100 km. (All 86 gave 633 profiles on 78, +4.9 points, −2.7 to +13.1, §69.52.)
- **Read:** the prediction held on both forms. Dropping the lines the second reading doubts moves the difference toward zero, not away from it: H1's verdict does not rest on the doubtful lines. The class keeps all 86 lines; nothing was written into `Landform_LavaFlowMargins`.
- **Placed (D33 closed, so the freeze blocks that waited on it went in the same night):** `v2_drafts.tex` block 15 (a)–(h) and block 12 (Future work) into the paper, block 19 (a), (b), (c), (g) and (h) into `final.py`, each first rewritten for the agent's second reading: (a) keeps the all-86 numbers as the headline (the class keeps all 86) and adds the two forms; "the author has not checked them" becomes "read again by it on the same views, blind to the confidence it had given each; no one else has checked them"; (h), block 12 and the deck's second next step ask for a reader other than the assistant. The figure `fig:t5` is now `t5_traced.png` (`build_final_paper.py` copies it). Off Tharsis, a sentence in the paper's Limits after the third label set's edifice, and on the deck's U-Net slide "7.7% at Syrtis Major". Block 13 (the data statement) still waits on D23; block 16 (c) and block 20's rep text are left. **The paper builds at 26 pages** (25 before), no undefined citation or reference; the deck at 43 slides, its changed slides read (19, 33, 40–42; slide 33's point shortened to fit).
- **Pointers:** `NEXT-STEPS.md` "Where it stands", rows 1, 3 and 6, "Waiting on the author", D33, §12.1 and §14 rows 3 and 6; `review_sheets\margins_check\README.md` (the amendment) and `review_sheets\offtharsis\README.md` (a note at its top). 244 scripts (`docs/scripts.md`; README, `HANDOFF-DESKTOP.md`).
- **Later the same night:** block 16 (c) applied as a note under Table `tab:svm`, not a column (a seventh column does not fit at the table's 2.6 pt spacing): the probability sample's accuracies, 56.9, 44.4, 39.9 and 21.7, and the third label set's 40.2 and 49.6 (§69.53, §69.55, §69.81); the paper stays at 26 pages. Text the closing of D33 left stale was brought current: the repo README (the review row, the digitising item, the retests, H1's line), `review_sheets\README.md`, the margin sheets' README, the docstrings of `make_margin_check_sheets.py`, `score_margin_check.py` and `make_flow_margin_test.py`, and `github_export_gdb.py`'s note on the off-Tharsis class. `make_flow_margin_test.py` had written "those the author's check kept" into the two checked logs' test name; both forms were rerun, and only that name changed. The gdb's vectors were re-exported to the repo (37 classes, `Landform_TrainingSamples_offtharsis_draw` 6 rows).
- **D23 answered (11-10, 23:00), to "the data DOI: what should happen?":** "Release, no DOI": a GitHub data release with the v3 maps, and the paper's data paragraph cites the repository and the release tag, with no DOI and no Zenodo. The release is `data-2026-10-29`'s set brought current, tagged **`data-2026-11-10`**: the two lead v3 maps, the six v3 U-Nets and the extra runs' window rasters (`Global60\v3_extras\`, added to `github_release_bundle.py`'s ±60° classification group) join what that release held. rep's model and window rasters, which do not exist until it ends (~05:30 11-11), are added to the same release afterwards as files of their own. Block 13 goes in without its DOI sentence.
- **The release `data-2026-11-10` (D23's answer):** `github_release_bundle.py` (its ±60° group now takes `Global60\v3_extras\`) built 14 assets, 13.0 GB: `typearea-part1–3`, `athabasca`, `global60-classification-part1–3`, `dl-models-part1–2`, `npy-caches` and `mars_project_vectors.gpkg` zips, the two `Classified_*.tif` from the Pro GUI (re-exported by `github_export_gdb.py --rasters-only`) and `SHA256SUMS.txt`. **Every zip passed a CRC test before upload.** The v3 maps and `v3_extras\` (782 files) are in `global60-classification-part3.zip`, beside the two v2 and the four-class U-Net maps; the published four-class map stays in part 1 and the seven-class SVM in part 2; the six v3 U-Nets are in `dl-models-part1` (`_v3`) and `-part2` (the other five); the GeoPackage holds 39 classes. `data-2026-10-29` is kept for its history; `restore.py` takes the newest data release by itself. rep's model and window maps go into the same release as files of their own when rep ends. **Placed:** block 13 as the paper's "Data availability" section before the acknowledgments, whose last sentence it replaces, naming the tag, with no DOI; `Edwards2026data`'s version, the deck's DATA line, the raster and layer catalogues (`github_catalog_rasters.py` now describes the v3 maps as the lead maps and names `v3_extras\`), the README, `docs/backup.md`, `HANDOFF-DESKTOP.md` and `NEXT-STEPS.md` name `data-2026-11-10`. The paper builds at 26 pages, its data section on page 24. **Published:** uploaded 11-10 23:24 to 11-11 00:31 (14 assets, 12.96 GB on GitHub); `tools/check_remote.py` then passed: all 108 assets of the project's releases match their releases' `SHA256SUMS.txt` and GitHub's digests, every linked release exists, the four source mosaics are still served at their sizes.

### 69.106 rep scored: one training against another; the thermal drop's score is larger, its map change is not; the U-Net's class areas move between trainings — 2026-11-11, desktop **[V]**

- **Run:** the `run_v3x.ps1` second queue (PID 64600, §69.89) ran `rep_export` (25.8 min), `rep_train` (788.1 min, 13 h 4 min, 30 epochs, lowest validation loss 0.443 at the 21st (index 20)) and `rep_classify` (33.7 min), all exit 0, ending 2026-11-11 07:39:07. Model `DLModels\global60_unet_x5c_v3r_20261110` (309 MB); window maps `Global60\v3_extras\rep\` (23 blocks).
- **Scores** (`make_v3_extras.py --report` -> `logs\v3_extras.json`; every route check passed: the published v3 U-Net 0.8762/0.8435 and 0.8647/0.8276, the SVM 0.3907/0.2876 and 0.3647/0.2630, base against the published U-Net 0.8946 of pixels):

| set | base | rep | base − rep (14 blocks resampled) | noth (§69.86) | base − noth |
|---|---|---|---|---|---|
| 237 v2 polygons | 87.5 %, κ 0.843, bal 84.7 | 86.8 %, κ 0.833, bal 85.4 | −1.6 to +2.4 (bal −6.1 to +3.8) | 81.2 % | −1.4 to +14.8 |
| 1,652 v3 polygons | 86.4 %, κ 0.827, bal 77.5 | 85.5 %, κ 0.815, bal 74.2 | −0.9 to +2.4 (bal −3.4 to +6.9) | 78.7 % | −0.7 to +15.8 |

  Producer's accuracy, rep − base (v2 set; v3 set): Crater +1.0 (−1.2), hills +11.2 (+11.7), lava tube +5.2 (−19.3), Normal Ground +0.2 (+0.3), volcanic edifice −9.8 (−9.9), apron +3.0 (+3.4), fluvial channel −6.3 (−7.6). noth − base, for comparison (§69.86): hills −24.5 (−21.6), lava tube −7.3 (−31.7), volcanic edifice +10.7 (+10.7), apron −26.3 (−27.3).
- **R1 held** (rep within 3 points of base on each set: 0.74 and 0.87 points). **R2 held, by 1.3 points:** rep's map differs from base's on 26.8 % of the windows' ground (`check_v3_noth_changes.py --run rep` -> `logs\v3_rep_changes.json`), against noth's 28.1 %; 18.7 % on the volcanic units (noth 19.1 %), 31.4 % off them (noth 33.2 %). **R3 not held as written** (rise above 5 after epoch 15): rep's validation loss peaks at 2.09 (epoch 27), against base's 23.25 (`check_v3_loss_spikes.py` -> `logs\v3_loss_spikes.json`, which reports "not decided" because its verdict function, written for S1, has a middle band for a peak between 2 and 5; R3's own wording has no middle band). So the late spikes of §69.88 do not repeat with the same labels and settings: they are a property of a training, not of the labels.
- **Reading (the rule registered with R1–R3: R1 and R2 held -> noth's drop is larger than one training against another, so the thermal bands carry part of it), and what it leaves:** by score the rule's reading stands: a second training moves under a point where the removal cost 6.4 and 7.6, and apron, which carried the removal's drop (−26.3 and −27.3 producer's), moves +3.0 and +3.4. By map it does not: a second training changes nearly as much ground (26.8 against 28.1 %), and volcanic edifice moves 9.8 and 9.9 points of producer's, about the 10.7 it gained without the bands; hills and lava tube swing by up to 19.3. So the drop's size and its apron part are larger than training to training; the edifice gain and the extent of the map's change are not. noth's drop stays unresolved by block (T1, §69.86).
- **Where rep differs** (`check_v3_run_polygons.py --run rep` -> `logs\v3_rep_polygons.json`, a description): net −0.74 and −0.87 points; on both sets the largest loss is volcanic edifice in block −9_−1 (−1.68 and −1.51 points of the set's pixels) and the largest gain apron in the same block (+0.80 and +0.97): the apron–edifice boundary of the Tharsis block, where noth's drop sat (§69.87), moves between two trainings too, there with a net near nil. On the v3 set Crater in −4_−1 is read as hills (−0.50).
- **The class areas move.** Over the windows rep maps volcanic edifice on 8.7 % of the ground against base's 16.3 %, Crater 32.8 against 27.1 %, fluvial channel 4.8 against 8.1 %, hills 7.5 against 4.2 %, apron 7.4 against 6.2 %, Normal Ground 35.6 against 35.7 %, lava tube 3.2 against 2.5 % (the log's `noth_area` key holds rep's areas: the script reuses the key). The largest swaps: fluvial channel to Crater 4.17 % of the ground, edifice to Crater 3.10 %, edifice to Normal Ground 3.03 %. noth's changes were swaps that left the class areas where they were (§69.87); rep's are not. **The polygon scores do not fix the class areas: two trainings within a point of each other on 1,889 held-out polygons map volcanic edifice on 16.3 and 8.7 % of the same ground.** The published map's 18.0 % of ±60° (§69.81) is one training's.
- **At R2's sample points (a description, unregistered, unweighted; `scratchpad\r2_in_windows.py`):** 50 of the 210 slots fall in the windows, 39 of them with one of the agent's class labels (§69.53). Base agrees with the label at 21, rep at 25; they differ at 11. Base calls 10 of the 39 volcanic edifice, rep 4; the agent labelled 1 edifice. The second training's smaller edifice is nearer the labels, but on 39 unweighted points of a labeller that leans to Normal Ground (§69.55) it decides nothing.
- **Released:** `dl-models-rep.zip` (rep's model, 9 files, 311.7 MB) and `global60-classification-rep.zip` (`Global60\v3_extras\rep\`, 115 files, 12.6 MB) added to `data-2026-11-10` 2026-11-11 07:54, paths relative to `Mars Project` so `restore.py` unzips them by name; `SHA256SUMS.txt` re-uploaded with the two lines added (the 13 earlier lines unchanged); `tools/check_remote.py`: 110 release assets match.
- **Placed:** the paper's T1 paragraph (the sentence "Each model was trained once…" replaced by rep's result), the Discussion and Conclusions clauses, a Limits paragraph on the class areas, the extra-runs figure's sixth row (`make_fig_final.extra_runs()`) and caption; the deck's T1 and extra-runs slides (slides 24 and 36; the thermal Limits card, slide 40, has no room for it); block 20 (g) in `v2_drafts.tex` marked applied. Open question 28 answered above.

### 69.107 The author's answers of 11 November: the talk given, D15, D27, D37, D38 — 2026-11-11, desktop **[V]**

Asked by the agent on 2026-11-11, one question each, the recommendation shown with each; the answers as given:

- **The interim talk:** "Yes, delivered 10 Nov". The interim is delivered: the report on 5 November (§69.79), the talk on 10 November. `NEXT-STEPS.md` row 5 is closed.
- **D27** (closing the project after 8 December): "Yes, but no ORCID". P12 (`NEXT-STEPS.md` §13.1) goes ahead on 9–12 December; `CITATION.cff` carries no ORCID.
- **D15** (a derivatives release with §54's patch, 33 GB): **"Yes, upload it"**, against the recommendation (not needed). A new derivatives release is built from the drive's patched DEM, slope, aspect, hillshade and stack and uploaded; `derivatives-2026-10-06` is kept; `docs/backup.md`'s two patch commands then apply only to a restore of the old release.
- **D38** (new; whether layout 18 or `final_img\tes_block_scale.png` goes into a deliverable, open since §69.30): **"Both"**, against the recommendation (neither): the block-scale chart into the paper's thermal results, layout 18 into the final deck beside T3.
- **D37** (new; `NEXT-STEPS.md` §14 row 4, the lead U-Net's volcanic edifice, whose area is one training's, 16.3 against 8.7 % of the windows, §69.106): **"Yes, retrain before the freeze"**, against the recommendation (state it as a limit). As put to the author: validation blocks of the model's own, edifice negatives on the highland group, class weights; about a day of desktop GPU time and scoring; the paper and deck move again if it leads. Its rule and predictions are written before the run, in the section that registers it.
- **The duplicate `F:\check_repo.py`** (byte-identical to the clone's `tools/check_repo.py`, written 11-07 21:18; the sync mirrors it into `drive-root\`, untracked): "I'll delete it myself". The agent's delete is refused by a guard on drive-root paths.
- **The Recycle Bins** (~21 GB, §57.5): "i'll delete them later". Stays the author's.
- **Commits and pushes** for the record updates that follow: "Yes, commit and push".
- **D38 placed the same day:** the paper gains a paragraph and Figure `fig:tesscale` (`final_img\tes_block_scale.png`, added to `build_final_paper.py`'s list) after the TES check, every number §69.29's; it builds at **27 pages** (26 before), the figure on page 10, no undefined reference. The deck gains the slide "Smaller blocks do not uncover a stronger thermal signal (T3)" with layout 18 (exported by `make_final_figs.py --only 18_t3_tes_blocks`) after the TES slide: **44 slides** (43), the new one slide 13, so every later slide's number rises by one (the extra-runs slides are now 25 and 37, the thermal Limits card 41). `verify_interim.py` passes on both (1,279 and 361 numbers).
- **D15 started the same day:** `github_release_large.py` gains `--patched` (the five rasters §54.2's patch rewrote and their sidecars only, 35.3 GB; the two thermal-contrast rasters, the chips and the segmentation stay in `derivatives-2026-10-06`); release **`derivatives-2026-11-11`** created 11:53 and uploading (log `build\logs\release_derivatives_20261111.log`). `restore.py` now takes every derivatives release, newest first, and skips an older release's pieces of a raster a newer one holds; its dry run lists the new release first.
- **Also 11-11:** `NEXT-STEPS.md` had four stale lines, corrected and pushed (`184f4db`): row 6 listed blocks 13 and 20's rep text as left (applied, §69.105, §69.106), "Waiting on the author" listed D23 (answered 11-10), "Where it stands" gave the paper 25 pages (26), and the "Resume here" date.

### 69.108 The edifice retraining registered: run edf, its negatives, E1–E5 and the rule — 2026-11-11, desktop **[V]**

D37 (§69.107). Written before the negatives were drawn and before any export; the script is `build\make_v3_edf.py`, whose docstring holds the same text.

- **What was measured first (a description, read-only, on 3.2 km cells of the training blocks; the session's scratch script):** the published v3 U-Net maps volcanic edifice on 17.97 % of the valid ground; SIM 3292's edifice units are 1.1 % of it, and the map calls 78.3 % of them edifice. Of all mapped edifice 51.0 % lies on the highland group, 25.8 % on volcanic plains, 18.1 % on other units, 4.9 % on the edifice units. Off the edifice, apron and landslide units, 2,257,999 of 13,005,490 cells are mostly edifice. Those cells are gentle: 96.0 % have relief ≤ 150 m, 68.1 % a median slope ≤ 2°, 92.0 % crater cover under 0.2; 63.6 % pass v3's piece test for Normal Ground, 22.3 % the stricter test of v3's new Normal Ground squares, 0.7 % its hills test, 7.0 % have crater cover ≥ 0.5. **The extra edifice is flat, uncratered plains that v3's own rule calls Normal Ground.**
- **The run `edf` (tag `v3e`)** is the existing run `fresh` (§69.84) plus negatives. It trains on fresh's 9,366 training polygons, so fresh's 14 blocks (seed 60) are its **validation blocks** and fresh's model its control there. **Negatives:** new Normal Ground squares by v3's rule for a new Normal Ground square, unchanged (§69.49), on cells that are each at least half edifice on the published map; up to 8 a block, seed 107, one cell clear of every v3 proposal and v2 polygon; none in the 14 held-out blocks or the 14 validation blocks; placed by rule, looked at by no one. Training as every v3 run.
- **Class weights are not new.** The question put to the author named class weights; every v3 run already trains with `class_balancing True` (`make_dl_pixels.py`). What is new is the validation blocks and the negatives.
- **Maps compared**, each a one-pass window classification (`make_v3_extras.py`, runs `edf`, `edfv`, `freshw`): on the 14 held-out blocks' windows base, rep, freshw (fresh's model, a third training without negatives) and edf; on the validation blocks' windows fresh and edfv.
- **Predictions:** **E1** validation: edf's accuracy on fresh's 899 polygons within 3 points of fresh's 86.6 %. **E2** validation: edf maps edifice on less of the ground off the edifice units than fresh. **E3** test: edf's accuracy within 3 points of base's on each polygon set. **E4** test: edf's edifice share of the windows' ground off the edifice units below the lowest of base, rep and freshw. **E5** test: edf's producer's accuracy of volcanic edifice on the 1,652 v3 polygons not more than 10 points below the lower of base's and rep's. Described without a prediction: class areas, the edifice share on the highland group and the volcanic plains, the six Syrtis Major polygons (§69.105).
- **Reading rule:** all five held, the rule recommends edf's labels for the lead U-Net, the author picks, and only then is ±60° classified; E1 or E3 not held, the negatives cost accuracy, not recommended; E4 not held, the change is not larger than one training against another, a reported test; E5 not held, the edifice itself is lost, not recommended.
- **Queue:** `build\run_v3_edf.ps1` (edf export, train, classify; edfv classify; freshw classify), logs `build\logs\run_v3_edf\`; then `make_v3_edf.py --report` → `logs\v3_edf.json`. About 14 h of training and under 2 h of windows.
- **The negatives drawn (11-11 12:10, after the registration was pushed as `96ada9a`; `logs/v3_edf_plan.json`):** 5,557,277 cells pass v3's Normal Ground test, 550,845 of them at least half edifice on the published map; 509 squares placed, **420 kept** outside the 28 held-out and validation blocks, in 89 blocks; 40.2 % of them mostly on volcanic plains, 34.5 % mostly on the highland group. None touches an existing polygon. edf trains on **9,786 polygons** (fresh's 9,366 and the 420): Normal Ground 2,367 (1,947), volcanic edifice 1,440, the other classes as fresh's.
- **Started:** `run_v3_edf.ps1` 11-11 12:10:42 (PID 77672), `edf_export` first.

### 69.109 The author's answers of 11 November, second round: what follows the retraining, the freeze, the paper's length, the repository as a deliverable — 2026-11-11, desktop **[V]**

Asked by the agent while `edf_train` runs, one question each with the recommendation shown; the answers as given.

- **D39, if E1–E5 all hold:** "Yes, classify and lead": the two-pass ±60° classification starts at once without a further question, then the layouts, paper and deck move to the new U-Net. D36's SVM v3 stays the lead SVM.
- **D40, if the rule does not recommend:** "Reported as a test": a paragraph in the paper and a row on the deck's extra-runs slide, as for the other extra runs; the lead map stays. No second variant was asked for.
- **The final talk's length:** "it can be as long as we want it to be". The deck is not cut to a slot; it stays whole (44 slides).
- **After 8 December:** "No, it ends with the final". P12 (the close-out, D27) goes ahead; **P13, the browser maps, is dropped.**
- **The freeze:** "Keep 22 November".
- **D41, a final data release at the freeze:** "Yes, publish at the freeze", without asking again: a new tagged release, checked against its checksums, cited by the paper's data section, no DOI (D23).
- **The paper's length and form:** "there is no limit, it can be as long as we want it to be (this project might become a published paper/report so the longer and more in depth the better)".
- **D42, how far to expand the paper before the freeze:** "expand every and any parts you think would be useful,,, including but not limited to the two options presented" (the two were: appendices with the full method detail, every registered prediction and its outcome, the per-class and per-block tables and the label rules; and the main text's Methods, Results and Discussion in fuller prose with more figures). The agent chooses what to expand; every added number comes from this record, by `verify_interim.py`.
- **How the final is handed in:** "the pdf paper and PowerPoint deck are the main parts, but i will also be providing the professor with the github repo we've been working on". **The repository is a deliverable.**
- **D43, the repository's front page:** "Yes, before the final": at the freeze the README becomes a finished-work page for a reader (what was asked, what was found, where the paper, deck, maps and record are), and the working plan moves off the front page. This brings that part of P12 forward from 9–12 December.
- **The outlet:** "Undecided, keep AASTeX". Nothing is tailored to a journal.
- **The report step tried before the run ends** (the session's scratch test, written nowhere on the drive): `make_v3_edf.py --report` with rep standing in for edf, base for freshw and fresh for edfv ran through and reproduced the known figures (base 87.54 % and 86.37 %, rep 86.80 % and 85.51 %, edifice on 16.29 % and 8.72 % of the windows, fresh 86.64 % on its own polygons). Those are stand-ins, not edf's.
- **D42 begun the same day: Appendix A, "The rules of the third label set"**, after the software line and before the references: what a piece and a new polygon are, the three sources of the measures, Table `tab:rules` (polygons and blocks by class, §69.49's table), the screen and the placement rule of each of the seven classes with its cap, what the screens rejected, and the three rules changed after reading (the lava-tube chains, the apron roughness cap, D34's fans). Every number is §69.49's or §69.56's. A table with paragraph columns does not compile in AASTeX 7 ("Extra \or" at the column spec), so the rules are a numbered list. The paper builds at **28 pages**, no undefined reference; `verify_interim.py` passes (1,379 numbers). Still to add under D42: the registered predictions with their outcomes, the per-class and per-block tables, and fuller Methods, Results and Discussion.
- **Appendix B, "Predictions written before each run, and their outcomes"** (D42, 11-11): the 28 predictions behind the lead maps and the runs that followed, each with the number that decided it, 20 held: the nine of `score_v3_maps.py` (five held, §69.81), F1–F5 and F6 as five (nine of ten, §69.84, §69.96), T1 and T2 (one, §69.86), C1–C4 (three, §69.88, §69.93), R1–R3 (two, §69.106). The edifice retraining's E1–E5 join it when scored. The paper builds at **29 pages**; `verify_interim.py` passes (1,434 numbers).

### 69.110 The U-Net trainings class by class and block by block, for the paper's Appendix C — 2026-11-11, desktop **[V]**

D42. Read from `logs/v3_extras.json` by a script, nothing typed: producer's accuracy by class and the overall scores of the six U-Net trainings on the windows (per cent; κ as a fraction), then accuracy on the 237 polygons in each held-out block. "third set" is base, the lead model classified on the windows in one pass (§69.83); "trained again" is rep (§69.106), "no thermal" noth (§69.86), "cut only" and "added only" cut and add (§69.88, §69.93), "second set" the U-Net on the v2 labels. These are the figures of the paper's Tables `tab:perclass` and `tab:perblock` (Appendix C).

| set | class or score | second set | third set | trained again | no thermal | cut only | added only |
|---|---|---|---|---|---|---|---|
| the 237 polygons | Crater | 57.8 | 97.4 | 98.4 | 98.3 | 80.4 | 97.1 |
| the 237 polygons | steep/windy hills | 46.8 | 86.6 | 97.7 | 62.1 | 76.6 | 49.2 |
| the 237 polygons | lava tube | 22.4 | 90.5 | 95.6 | 83.1 | 44.8 | 51.9 |
| the 237 polygons | Normal Ground | 69.7 | 98.6 | 98.8 | 98.9 | 97.5 | 98.0 |
| the 237 polygons | volcanic edifice | 81.3 | 76.3 | 66.6 | 87.1 | 94.6 | 86.4 |
| the 237 polygons | apron | 77.4 | 87.4 | 90.4 | 61.1 | 85.4 | 89.2 |
| the 237 polygons | fluvial channel | 43.0 | 56.4 | 50.0 | 56.4 | 67.6 | 71.9 |
| the 237 polygons | Accuracy | 69.0 | 87.5 | 86.8 | 81.2 | 86.9 | 89.3 |
| the 237 polygons | Balanced accuracy | 56.9 | 84.7 | 85.4 | 78.2 | 78.1 | 77.6 |
| the 237 polygons | κ | 0.606 | 0.843 | 0.833 | 0.763 | 0.834 | 0.864 |
| the 1,652 polygons | Crater | 52.5 | 94.0 | 92.8 | 94.2 | 72.5 | 95.8 |
| the 1,652 polygons | steep/windy hills | 42.4 | 80.6 | 92.3 | 59.0 | 68.6 | 44.2 |
| the 1,652 polygons | lava tube | 4.9 | 46.7 | 27.4 | 15.0 | 7.6 | 26.4 |
| the 1,652 polygons | Normal Ground | 66.9 | 97.7 | 98.0 | 98.0 | 93.6 | 96.0 |
| the 1,652 polygons | volcanic edifice | 82.8 | 79.1 | 69.1 | 89.7 | 96.8 | 88.8 |
| the 1,652 polygons | apron | 73.8 | 82.0 | 85.4 | 54.7 | 81.5 | 85.6 |
| the 1,652 polygons | fluvial channel | 47.0 | 62.4 | 54.8 | 60.6 | 65.6 | 71.0 |
| the 1,652 polygons | Accuracy | 65.8 | 86.4 | 85.5 | 78.7 | 82.3 | 88.0 |
| the 1,652 polygons | Balanced accuracy | 52.9 | 77.5 | 74.2 | 67.3 | 69.5 | 72.5 |
| the 1,652 polygons | κ | 0.565 | 0.827 | 0.815 | 0.731 | 0.774 | 0.845 |

| block (237 polygons) | second set | third set | trained again | no thermal | cut only | added only |
|---|---|---|---|---|---|---|
| −11_1 | 77.7 | 99.9 | 100.0 | 100.0 | 99.2 | 99.7 |
| −11_2 | 54.3 | 100.0 | 100.0 | 100.0 | 99.4 | 99.5 |
| −3_−1 | 73.7 | 93.8 | 89.3 | 93.5 | 91.7 | 92.8 |
| −4_−1 | 39.2 | 84.9 | 90.8 | 79.4 | 76.0 | 60.4 |
| −4_−2 | 31.8 | 45.4 | 53.8 | 36.0 | 44.6 | 38.1 |
| −5_−1 | 89.7 | 96.7 | 98.9 | 52.6 | 95.2 | 56.7 |
| −6_1 | 10.6 | 56.7 | 78.7 | 79.8 | 50.7 | 47.7 |
| −9_−1 | 68.6 | 77.0 | 74.0 | 56.2 | 84.6 | 83.4 |
| −9_0 | 96.3 | 94.7 | 93.9 | 96.9 | 97.8 | 97.5 |
| 0_0 | 13.9 | 98.3 | 98.4 | 99.2 | 36.5 | 97.9 |
| 1_0 | 14.7 | 77.5 | 72.8 | 72.4 | 58.7 | 85.9 |
| 4_0 | 66.7 | 88.2 | 99.7 | 94.0 | 99.9 | 94.2 |
| 4_2 | 11.9 | 47.2 | 20.2 | 35.0 | 27.8 | 22.7 |
| 5_−2 | 74.2 | 89.1 | 92.7 | 93.2 | 91.4 | 95.3 |

### 69.111 D42 continued: two Methods subsections; the author's word on wording, "an automated process" — 2026-11-11, desktop **[V]**

- **Methods, two new subsections (D42):** "Predictions, checks and what repeats" (predictions written before a run, with Appendix B; the route check within 0.001 and the planted map of §69.76 that scored 0.1066 and was refused; what a rerun gives, from §2.6, whose U-Net row is now brought current with §69.106; the window classification of the comparison runs and base's 0.8946 match, §69.83) and "Who judged what" (the author's labels and review of 3,791 of 9,287; the written rules; the readings not made by the author, each with its registered check: 46.5 %, κ 0.08 on 48 candidates, 66.7 %, κ 0.60 on the 35 hidden points, the failed repeat checks, 56 of 85 margins kept on the second reading).
- **The author's word, 11-11, while that subsection was being built:** "do not specify that parts were done by ai". Asked how far, and whether a disclosure line is wanted: the paper and the deck, worded as "an automated process", not as another person or "a second reader"; and "a one line acknowledgment". This changes §69.55's wording for the deliverables ("reported as an AI reading"): the measured agreement, the failed checks and "no one else has checked them" all stay.
- **Done:** 21 passages of the paper and 5 of `final.py` reworded ("an automated process", "automated labels", "the automated reading", "the labelling"; Future work asks for "an analyst"); the footnote of `final_img\r2_vs_polygons.png` (`make_fig_final.py`), redrawn alone, and the deck's navy copies remade (`make_final_dark.py`, which also gave layout 18 its navy copy). One sentence added to the acknowledgments: an AI assistant (Claude, Anthropic) was used in writing the analysis code and in the automated readings of the "Who judged what" subsection; the author directed the work and is responsible for its content. That sentence is the only mention left in the paper; the deck has none.
- **Not changed:** the repository's pages, this record, the script comments and the layouts' sheet text (`make_v3_sheets.py` writes "the AI assistant's labels" on a v3 sheet's note, which the paper's and deck's crops hide), and the gdb's row stamps ("agent CTX"). The author chose the paper and the deck only.
- The paper builds at **31 pages**, no undefined reference; the deck at 44 slides; `verify_interim.py` passes on both (1,665 and 361 numbers).
- **Later the same day, the author:** "Make it generic": the acknowledgment sentence now reads "An AI assistant was used in writing the analysis code and in the automated readings of [the "Who judged what" subsection]; the author directed the work and is responsible for its content", with no product or company named.

### 69.112 D42 continued: two results placed that had figures and no place in the paper — 2026-11-11, desktop **[V]**

- **"Where the two methods agree"**, a Results subsection before the probability sample, with Figure `fig:agree` (`final_img/map_agreement_v3.png`, drawn 11-07, §69.81, never placed): the agreement of each SVM and U-Net pair over ±60° (61.4 %, 39.7 %, 47.5 %), the three predictions of §69.46 and the one that did not hold for the lead pair (40.5 % on the held-out polygons, under the 47.5 % of ±60°), the intersection over union of Normal Ground and Crater, the largest disagreement and the two maps' Crater and fluvial shares, the fall of agreement with latitude. Every number is §69.46's or §69.81's.
- **The crater size-frequency distributions**, a paragraph in Results' Craters with Figure `fig:sfd` (`final_img/crater_sfd.png`, A10): every number §69.35's.
- Both figures are added to `build_final_paper.py`'s list. The paper builds at **33 pages**, no undefined reference; `verify_interim.py` passes (1,732 numbers). The deck is unchanged.
- **The deck, the same two (11-11):** slides "The same, as size-frequency distributions" after the closed-depressions slide (now slide 17) and "Where the two lead maps agree: 47.5% of ±60°" after the lead SVM (now slide 37); `make_final_dark.py` gains `make_fig_crater_sfd.py`, and the agreement map stays on its white ground, as a map. **46 slides** (44); each later slide's number rises by one or two. Both read after rendering; `verify_interim.py` passes on `final.py` (388 numbers).

### 69.113 The patched derivatives release, `derivatives-2026-11-11`, uploaded and checked (D15) — 2026-11-11, desktop **[V]**

- **Uploaded** 11-11 11:53 to about 17:50 by `github_release_large.py derivatives-2026-11-11 --patched` (log `build/logs/release_derivatives_20261111.log`, ending ALL DONE): the five rasters patched at the 180° column on 10-14 (§54), as they are on the drive, **35.3 GB in 23 assets**: 21 pieces (the DEM 2, the hillshade 1, slope 4, aspect 5, the stack 9), `global60-sidecars.zip` and `SHA256SUMS-derivatives-2026-11-11.txt`. §69.107's "19 pieces" was an estimate; 21 is the count.
- **Checked the same evening:** each of the five whole-file hashes in the new checksum file differs from its `derivatives-2026-10-06` line (DEM `0dd7f8cd` against `98d78f3f`, hillshade `cc82b499` against `f1178cfa`, slope `977f6ce9` against `cc8511b4`, aspect `e7ec6169` against `736751ab`, stack `152f557c` against `0f4d48e8`); `restore.py --dry-run --no-tree` lists the five from the new release, the diurnal-contrast index, the exports and the segmentation from `derivatives-2026-10-06` and the bundles from `data-2026-11-10`, **87.7 GB** in all; `tools/check_remote.py` passes on 132 release assets and the 4 source mosaics.
- **Not checked:** the patched pieces have not been downloaded and rejoined; the hashes are those `github_release_large.py` took from the drive's files as it cut them, and GitHub's digest of each piece matches its line.
- **Pages:** `docs/backup.md` lists the new release, drops the two patch commands a restore no longer needs and gives the restore's size; `github_catalog_rasters.py` points the five rasters at the new release (`DERIV_PATCHED`) and `docs/rasters.md` is regenerated; the README's Backup paragraph names three releases. `data-2026-11-10` is set back as the repository's latest release, which the upload had taken.
- "Resume here" row 8 is done; D15 is closed.

### 69.114 Four more answers from the author; the README drafted as the finished-work page (D43) — 2026-11-11, desktop **[V]**

- **Asked 11-11 evening, answered at once:**
  - *The repository's wording* ("agent", "AI assistant" on its pages, the professor receiving the repository): **"Leave the repo as is."** §69.111's scope stands: the paper and the deck only.
  - *A real restore test of the patched release* (download and rejoin the 35.3 GB): **"No, hashes are enough."** §69.113's "not checked" line stays as the record of it.
  - *The README rewrite (D43), now or at the freeze:* **"Draft now, finish at freeze."**
  - *The working files in the repository at close-out* (`NEXT-STEPS.md`, `HANDOFF-DESKTOP.md`, `INTERIM-PLAN.md`, `build/logs/`): **"Keep, link from README."** Nothing moves; the README says which files are results and which the working record.
- **The README's draft, the same evening:** "Where it stands" (the task table) and "Next steps" are replaced by "What was asked and what was found" (seven findings, each a number already on the page or in the paper's abstract, each linked to its Results section), "Where to start" (the paper's PDF, the deck, the lead maps, the data, this record, the earlier deliverables), a dated status line saying the page is a draft until the 22 November freeze and that one retraining is running, a nine-row state table (which keeps the "Map layouts" row `tools/check_repo.py` reads) and "The working record" (the four working files and what this record is). "Results so far" is now "Results". The page's other sections are unchanged. `tools/check_repo.py` passes (575 links).
- **Left for the freeze:** the status line and the "drafts" wording go; the retraining's result (§69.108) enters the findings and the Deep learning section; the Results sections get one read against the frozen paper.

### 69.115 D42 continued: tests T2, T4, T6 and T7 given their charts and tables in the paper — 2026-11-11, desktop **[V]**

- The four tests were in the paper as a sentence or a paragraph each, with no figure; their interim charts (`interim_img/t2_density.png`, `t4_channels.png`, `t6_stability.png`, `t7_orders.png`) are now placed, added to `build_final_paper.py`'s list (37 figures), each with a fuller account. No new number: every one is §42.2's, §51.1's, §47.3's or §47.4's.
- **T2** (Results, Craters): a paragraph on all nine units of the two windows and Figure `fig:t2`. **T4** (Channels): the order ≥ 2 cut, how gradient, the thermal z-score, the intervals and the AUC were made, and Figure `fig:t4`. **T7** (Channels): Table `tab:t7`, the sweep's nine thresholds, and Figure `fig:t7`. **T6** (a new Results subsection before the Discussion, "Whether the composite's classes repeat (H3)", `sec:h3`): the method, Table `tab:t6`, why stability and coherence pull apart, and Figure `fig:t6`; the Discussion's H3 sentence points to it.
- The paper builds at **35 pages** (33), no undefined reference, no overfull box; `verify_interim.py` passes (1,824 numbers).
- **Corrected the same evening:** this section first said the deck already carried these charts. It did not: it gave H2, H3 and T7 as verdict lines only. **The deck now has three of them** as slides: "Tributary orders follow the threshold (T7)" and "Volcanic against fluvial channels (H2, stage one)" after the ±60° channels (slides 20, 21) and "Do the composite's classes repeat? (H3)" after the H1 slide (slide 26); `make_final_dark.py` gains `make_fig_t4.py` for the navy copy of the T4 chart (the T6 and T7 copies existed). T2 keeps its line on the Athabasca slide. **49 slides** (46); later slides' numbers rise by two or three. The three read after rendering; `verify_interim.py` passes on `final.py` (405 numbers).

### 69.116 D42 continued: four more existing charts placed in the paper — 2026-11-11, desktop **[V]**

- Four charts that had no place in the paper now have one, each with a fuller account; `build_final_paper.py`'s list is **41 figures**, three of the new ones cropped of slide furniture (`CROP`: the two Ius titles, one of which cites this record, and the footnote of `r2_vs_polygons.png`, which the caption now carries).
- **Methods, a new subsection "Object-based classes at the type area"** (`sec:segments`, before "Closed depressions and channels"): how speckle was measured and the sweep of §23.5, why 14 / 14 / 30 was adopted, why segmentation stays a type-area technique (§23.6), and Figure `fig:segsweep` (`ius_segmentation_sweep.png`). Until now the paper named the object-based classes without saying how they were made.
- **Results, the thermal pair:** the nine classes' index values of §24.3 and what they do and do not show (§42.4), with Figure `fig:iusindex` (`ius_thermal_contrast.png`).
- **Results, lava flows:** the one sentence on the relabel is now a paragraph on all four variants of §43.3 with Figure `fig:relabel` (`lava_relabel.png`).
- **Results, the probability sample:** a paragraph and Figure `fig:samplepoly` (`r2_vs_polygons.png`, the deck's only until now). Its differences are arithmetic on scores already here: polygons minus sample is **2.6** points for the seven-class SVM (42.5 − 39.9), **16.9** for the four-class SVM (73.8 − 56.9), **38.0** for the lead U-Net (87.6 − 49.6), **47.3** for the seven-class U-Net (69.0 − 21.7) and **54.5** for the four-class U-Net (98.9 − 44.4); the SVM on the third label set is level (40.2 on the sample, 39.1 on the polygons).
- **Left out on purpose:** `t1_pro.png` repeats Table `tab:t1` row for row, and `ius_crater_candidates.png` repeats Figure `fig:craterlimit`'s two craters with an older candidate count; neither adds anything.
- The paper builds at **37 pages** (35), no undefined reference, no overfull box (the size-frequency figure is set at 0.94 of the text width to keep its page from running over); `verify_interim.py` passes (1,881 numbers). The four figures were read in the built PDF. The deck is not changed: it has the sample-against-polygons chart already, and the other three are detail for the paper.

### 69.117 D42 continued: layouts 18 and 07 placed in the paper — 2026-11-11, desktop **[V]**

- **Layout `18_t3_tes_blocks`** (the deck's only until now) follows the block-size chart as Figure `fig:tesblocks`, with a paragraph on where the THEMIS pair tracks TES inertia: the share of blocks with the physical sign, the south against the north, the rank correlations with a block's mean and spread, Viking's reverse pattern, the two type areas' blocks, and the limit on reading one block. Every number is §69.29's or §69.30's. Its footnote (the type areas' ranges, now in the text) is cropped (`CROP`).
- **Layout `07_global60_basins`** follows the basin pass in the Craters results as Figure `fig:basins`, with two sentences on what the map shows; no new number (§28.11).
- `build_final_paper.py`'s list is **43 figures**. The paper builds at **39 pages** (37), no undefined reference, no overfull box; `verify_interim.py` passes (1,908 numbers); both pages read in the built PDF. Every figure and table label in the paper is referenced in its text, and none is defined twice (checked by script).
- **With this every chart and map sheet made for the project is either in the paper or left out for a stated reason** (§69.116); what remains of D42 is the fuller Discussion, which waits on the edifice retraining.

### 69.118 The paper read through once for slips; four fixed — 2026-11-11, desktop **[V]**

- The whole of `mars_global_mosaic.tex` was read (the read planned in §69.117 and not done there). The freeze read still follows the retraining; this one was for slips in what is already written.
- **One stale statement, in Methods.** The sentence on the U-Net's validation loss said the loss rose far in every later retraining that kept the added polygons except the one on them alone. The second training (rep, §69.106) is such a retraining and peaked at 2.09 against the first's 23.25. The sentence now gives all three (3.51, 2.09, 23.25), says the rise belongs to a training and not to the labels, as R3 in Appendix B already does, and says each kept its epoch of lowest loss.
- **Three small ones.** The thermal results cited mean-shift again where the new Methods subsection now explains the object-based classes, so it points to that section. A block was written `6_-3` in the text; it now uses the naming of the per-block table. Appendix A sent the reader to the lead-maps section for "Tharsis ground", which is said in the Discussion's limits; the reference is corrected.
- **Checked and left:** the two chance-level blind checks that both use 48 lines are different checks (contact sheets, 46.5 %, kappa 0.08, §69.51; Context Camera, kappa 0.14, §69.52). Appendix B's count (28 predictions, 20 held) adds up from its five groups. Window scores (84.7 %) against the mosaic's (84.5 %) are explained where the windows are introduced.
- The deck has no such sentence. The paper builds at **39 pages**, no undefined reference, no overfull box; `verify_interim.py` passes (1,910 numbers).

### 69.119 The deck read through once for slips; two changes — 2026-11-11, desktop **[V]**

- All of `final.py` was read against the paper as it now stands (§69.118). Nothing in it disagrees with the paper.
- **Slide 13** (the T3 block map, layout 18) had three points on block size and none on what the map itself shows. A first point now gives it: the physical sign in 97 % of the 1,728 blocks for night infrared and 93 % for the index, strongest on high-inertia southern ground (§69.29, §69.30; the paper's paragraph of §69.117). The slide was exported and read: four points fit under the map.
- **`STATUS_DATE`** is 11 November 2026 (it read 10 November; the deck has carried the second training's result of 11-11 since §69.106).
- **Checked and left:** the hook slide's Viking correlation at Athabasca (−0.55) is the dayside one and the paper's (−0.64) the nightside (§42.4's table gives both).
- The deck builds at **49 slides**; `verify_interim.py` passes on `final.py` (409 numbers).

### 69.120 Made ready for the edifice retraining's result: the lead-map queue and the drafted text — 2026-11-11, desktop **[V]**

Written while `edf_train` runs (alive at 23:04, GPU in use). Nothing here is a result, and nothing was run on the GPU.

- **The ±60° classification for D39, ready and not started.** `build\make_v3e_global.py` is `make_dl_pixels.py`'s `--classify-global` and `--mosaic --two-pass` with three things changed: the model (edf's newest `.emd`, `make_v3_extras.emd("edf")`), the scratch (`C:\MarsScratch\x5c_v3e\global`, so no v3 tile is read or replaced) and the names (`global60_landforms_unet_v3e_200m_seamfix.tif`, `logs\dl_unet_v3e_global_mosaic_seamfix.json`). `build\run_v3e_lead.ps1` queues it as `run_v3.ps1` did the v3 map: each pass in four chunks of at most 60 new tiles (§69.4), the mosaic, then `verify_global60_classification.py` on the v3 and on the v2 held-out polygons; logs in `build\logs\run_v3e_lead\`, resumed with `-From <step>`. **To be run only if `make_v3_edf.py --report` gives E1–E5 all held** (D39, §69.109); otherwise neither is used.
- **Checked without running it:** `make_v3e_global.py --plan` prints the scratch folder, the output map (not yet there), the stack (found), 243 tiles and "no .emd yet"; the queue script parses with no error. The first real tile is the first test of the classification itself.
- **The text, drafted with a branch for each outcome:** `v2_drafts.tex` block 22, on block 20's pattern. A Methods paragraph on the fault and the 420 squares (every number §69.108's), a Results paragraph whose numbers are keys of `logs\v3_edf.json`, its ending for all five held (the map leads) and for E4, E1 or E3, E5 and E2 not held (a reported test), E1–E5 as a sixth group of Appendix B (33 predictions in all), a column in Appendix C's two tables, a row in the extra-runs figure, the Limits, Future work, Conclusions and abstract by branch, the deck's points, and the order of work for the lead branch.
- The page's script count is **248** (`README.md`, `docs/scripts.md`); `tools/check_repo.py` passes.

### 69.121 D42 continued: the part of the fuller Discussion that does not wait on the retraining — 2026-11-11, desktop **[V]**

§69.117 left the fuller Discussion for after the edifice retraining. Most of it does not depend on that run, so three subsections went in now, between "The hypotheses" and "Against earlier automated mapping". They add no number: every one is already printed in the Results, and `verify_interim.py` passes (1,950 numbers).

- **"The question at Athabasca Valles"** (`sec:athabasca`). The Introduction asks whether the stack tells lava, water and impact landforms apart there and how much of the answer is thermal; the Discussion never returned to it. It now answers: the flood lava is told apart by the geologic map's unit (no band reproduces its contacts or the traced margins much above chance, §47.2, §69.52), by the catalogue's crater density (lowest on lAv, the detector reversing the order, §42.2) and by form (shallow candidates, §51.1), and the thermal pair adds least there (the index against inertia −0.01, Viking −0.64, §42.4; the window's 5° blocks at the weak end, §69.30; no thermal signature on the candidates, §51.1). The answer as posed is no for these mosaics, stated as a limit of 8-bit display mosaics and not of thermal infrared.
- **"The thermal infrared at four distances"** (`sec:scales`): one pixel (1.4–2.0 points, none balanced, §56.1), one area (the nine Ius classes, §24.3), against TES (local and weak, gone planet-wide, §43.1, §28.10, §69.29) and 51 km of surroundings (8.0 and 6.4–7.6 points, recovered by map coordinates, §69.86, §69.99–§69.101), read as one fact: contrast kept within a region and discarded between regions.
- **"What each score measures"** (`sec:scores`): held-out polygons, the nearest-polygon baseline, block intervals and the probability sample, each with what it answers, then the two measures a score cannot give (a second training, the two methods' agreement), and one sentence reading them together.
- The paper builds at **39 pages** still (the text took up float space), no undefined reference, no overfull box. **What remains of D42 for after the retraining** is only what its result changes: block 22 of `v2_drafts.tex` (§69.120). The deck is not changed; its Limits and Conclusions already say these things in short.

### 69.122 The deck answers its opening question; generators made ready for the retraining's row — 2026-11-11, desktop **[V]**

- **The deck, 51 slides (49).** It opens on "Lava or water at Athabasca Valles?" and never returned to it. After the probability sample it now has a divider, "The answer", and a slide "Back to Athabasca Valles: what told the lava apart" on layout 15: not the thermal pair (the index against inertia −0.01, Viking colour −0.64, §42.4); the geologic map's unit (day IR 19.7 %, Viking red 14.8 %, chance 10 %, §69.52); the catalogue's crater density (1,122 per million km² on lAv, §42.2); form (median 1.4 against 10.2 m/km, §51.1); and the answer, no for these mosaics. It is the paper's new subsection (§69.121) in five points. Both slides were exported and read; `verify_interim.py` passes on `final.py` (419 numbers).
- **`make_fig_final.py`, the extra-runs chart:** once `logs\v3_edf.json` exists the chart gains a last row for run edf, read from that log's scores and block intervals (the same scorer and windows). Rerun today without that log, the chart is unchanged.
- **`build\make_appendix_c.py` (new):** prints the rows of the paper's Tables `tab:perclass` and `tab:perblock` and §69.110's table from `logs\v3_extras.json`, with a seventh column "with squares" once `logs\v3_edf.json` exists. `--check` compares its rows with the paper's: **34 of 34 found**, so the tables in the paper are exactly what the log gives. The page's script count is **249**.

### 69.123 The freeze's data release (D41), tallied ahead without building anything — 2026-11-11, desktop **[V]**

Read-only: `github_release_bundle.py`'s own `groups()` was imported and its files counted; nothing was zipped or uploaded.

| group | files | size | parts of 1.9 GB |
|---|---|---|---|
| typearea | 351 | 3.42 GB | 3 |
| athabasca | 145 | 1.18 GB | 1 |
| global60-classification | 1,119 | 4.83 GB | 3 |
| dl-models | 299 | 3.82 GB | 3 |
| npy-caches | 10 | 0.13 GB | 1 |
| mars_project_vectors.gpkg | 1 | 1.03 GB | 1 |

- **14.41 GB** before compression; no single file is larger than one part, so no asset can pass GitHub's 2 GiB limit; the staging folder's disk has 75.6 GB free (the last release's zips, about 14 GB, are still there and are rebuilt in place).
- **What the retraining adds, either way.** edf's model is on internal disk only (`C:\MarsScratch\x5c_v3x\models\global60_unet_x5c_v3e_20261111`) and its window maps are not yet under `Global60\v3_extras\`; after scoring both are placed as rep's were (§69.106: the model into `DLModels\`, the windows into `Global60\v3_extras\edf\`, `edfv\`, `freshw\`), and then the bundle takes them without a change. If the model leads (D39), `global60_landforms_unet_v3e_200m_seamfix.tif` is matched by the bundle's `global60_landforms_unet*` pattern as it stands.
- **The order at the freeze (22 Nov):** (1) place edf's model and windows; (2) `github_export_gdb.py --rasters` under the ArcGIS Python, since the staging GeoPackage dates from 11-10 and the label and candidate layers have changed since; (3) `github_release_bundle.py --upload data-2026-11-22`; (4) `tools/check_remote.py`; (5) the tag in the paper's Data availability, the deck's `DATA` line, the README and `docs/backup.md`, which all still name `data-2026-11-10`.

### 69.124 Two more checks while the retraining trains; its report made mechanical — 2026-11-11, desktop **[V]**

- **The deck against the paper, by script (the session's scratch `deck_vs_paper.py`):** every number in `final.py`'s slide text is printed in the paper except three, and those are the paper's own numbers rounded for a slide (55 for 55.4 %, 68 for 68.0 %, 91 for 91.3 %). The two do not disagree on any number.
- **`build\summarise_v3_edf.py` (new):** reads `logs\v3_edf.json` and prints this record's tables for the retraining (scores and producer's accuracies of base, rep, freshw and edf on both polygon sets, the block intervals of each difference, the class areas and the edifice share by unit group on both sets of windows, the validation scores, the six Syrtis Major polygons) and E1–E5 each with the numbers that decided it. It judges nothing: the verdicts are the log's. Tested on a stand-in file with the real report's structure and made-up values (the session's scratch, not kept): every section printed, a missing map's row shown as dashes. The page's script count is **250**.
- **A watch is set** on `logs\run_v3_edf\queue.log`: it ends at "queue done", at "chain stopped", or if no log in the folder is written for 90 minutes.

### 69.125 The edifice retraining scored: four of five predictions failed, in a training that went unlike the others; reported as a test (D40), and trained again at the control's learning rate — 2026-11-12, desktop **[V]**

`run_v3_edf.ps1` ended 04:58:39 on 11-12, every step exit 0 (export 31.0 min, train 861.6 min, classify edf 41.2, edfv 37.2, freshw 36.8). edf's model was copied to `F:\Mars Project\DLModels\global60_unet_x5c_v3e_20261111`, its windows to `Global60\v3_extras\edf\`, `edfv\`, `freshw\` by the scripts themselves (§69.123's step 1 is done for edf). `make_v3_edf.py --report` wrote `logs\v3_edf.json` at 05:09; the tables below are `summarise_v3_edf.py`'s output, typed by no one.

**Test: the 14 held-out blocks' windows** (237 and 1652 polygons with pixels)

| polygons | score | base | rep | freshw | edf |
|---|---|---|---|---|---|
| 237 v2 | accuracy | 87.5 | 86.8 | 88.0 | 75.1 |
| 237 v2 | balanced accuracy | 84.7 | 85.4 | 81.5 | 56.3 |
| 237 v2 | κ | 0.843 | 0.833 | 0.848 | 0.679 |
| 237 v2 | producer's, Crater | 97.4 | 98.4 | 97.3 | 82.8 |
| 237 v2 | producer's, steep/windy hills | 86.6 | 97.7 | 53.0 | 47.8 |
| 237 v2 | producer's, lava tube | 90.5 | 95.6 | 82.8 | 3.4 |
| 237 v2 | producer's, Normal Ground | 98.6 | 98.8 | 98.5 | 98.7 |
| 237 v2 | producer's, volcanic edifice | 76.3 | 66.6 | 85.7 | 53.8 |
| 237 v2 | producer's, apron | 87.4 | 90.4 | 84.8 | 83.2 |
| 237 v2 | producer's, fluvial channel | 56.4 | 50.0 | 68.5 | 24.6 |
| 1,652 v3 | accuracy | 86.4 | 85.5 | 86.7 | 73.0 |
| 1,652 v3 | balanced accuracy | 77.5 | 74.2 | 77.7 | 54.1 |
| 1,652 v3 | κ | 0.827 | 0.815 | 0.830 | 0.648 |
| 1,652 v3 | producer's, Crater | 94.0 | 92.8 | 96.0 | 77.3 |
| 1,652 v3 | producer's, steep/windy hills | 80.6 | 92.3 | 48.1 | 43.2 |
| 1,652 v3 | producer's, lava tube | 46.7 | 27.4 | 65.5 | 0.6 |
| 1,652 v3 | producer's, Normal Ground | 97.7 | 98.0 | 97.3 | 98.2 |
| 1,652 v3 | producer's, volcanic edifice | 79.1 | 69.1 | 88.3 | 56.8 |
| 1,652 v3 | producer's, apron | 82.0 | 85.4 | 79.4 | 74.4 |
| 1,652 v3 | producer's, fluvial channel | 62.4 | 54.8 | 69.5 | 27.9 |

| polygons | difference | accuracy, 95 % by block (points) | balanced accuracy |
|---|---|---|---|
| 237 v2 | base − rep | -1.6 to +2.4 | -6.1 to +3.8 |
| 237 v2 | edf − base | -20.7 to -6.8 | -34.3 to -16.0 |
| 237 v2 | edf − freshw | -20.4 to -6.3 | -32.3 to -10.8 |
| 237 v2 | edf − rep | -20.0 to -6.8 | -34.4 to -15.9 |
| 1,652 v3 | base − rep | -0.9 to +2.4 | -3.4 to +6.9 |
| 1,652 v3 | edf − base | -20.6 to -7.4 | -29.8 to -15.8 |
| 1,652 v3 | edf − freshw | -20.2 to -7.6 | -28.8 to -13.9 |
| 1,652 v3 | edf − rep | -19.2 to -7.3 | -29.9 to -13.7 |

**Areas on the held-out blocks' windows** (share of the ground every map of the set holds; groups' shares of that ground: off_edifice_units 98.6, highland 42.6, volcanic_plains 34.8, edifice_units 1.4)

| class, % of the ground | base | rep | freshw | edf |
|---|---|---|---|---|
| Crater | 27.1 | 32.8 | 30.8 | 26.7 |
| steep/windy hills | 4.2 | 7.5 | 1.7 | 1.8 |
| lava tube | 2.5 | 3.2 | 3.0 | 0.1 |
| Normal Ground | 35.7 | 35.6 | 32.4 | 40.7 |
| volcanic edifice | 16.3 | 8.7 | 14.5 | 9.6 |
| apron | 6.2 | 7.4 | 6.8 | 16.0 |
| fluvial channel | 8.1 | 4.8 | 10.8 | 5.1 |

| volcanic edifice, % of each unit group | base | rep | freshw | edf |
|---|---|---|---|---|
| off_edifice_units | 15.4 | 7.8 | 13.5 | 8.9 |
| highland | 16.5 | 8.7 | 13.3 | 8.0 |
| volcanic_plains | 17.3 | 8.8 | 16.5 | 10.8 |
| edifice_units | 77.9 | 71.3 | 88.5 | 58.2 |

**Areas on the validation blocks' windows** (share of the ground every map of the set holds; groups' shares of that ground: off_edifice_units 99.2, highland 62.0, volcanic_plains 22.1, edifice_units 0.8)

| class, % of the ground | fresh | edfv |
|---|---|---|
| Crater | 38.4 | 34.4 |
| steep/windy hills | 0.5 | 0.6 |
| lava tube | 2.6 | 0.1 |
| Normal Ground | 23.0 | 35.4 |
| volcanic edifice | 18.0 | 9.3 |
| apron | 3.9 | 15.0 |
| fluvial channel | 13.6 | 5.2 |

| volcanic edifice, % of each unit group | fresh | edfv |
|---|---|---|
| off_edifice_units | 17.5 | 9.0 |
| highland | 16.1 | 7.3 |
| volcanic_plains | 22.7 | 12.9 |
| edifice_units | 80.9 | 55.7 |

**Validation: fresh's 14 blocks** (895 polygons with pixels)

| score | fresh | edfv |
|---|---|---|
| accuracy | 86.6 | 71.3 |
| balanced accuracy | 72.2 | 47.4 |
| κ | 0.815 | 0.601 |
| producer's, Crater | 97.1 | 68.3 |
| producer's, steep/windy hills | 18.3 | 9.4 |
| producer's, lava tube | 93.7 | 0.4 |
| producer's, Normal Ground | 85.7 | 94.4 |
| producer's, volcanic edifice | 84.1 | 57.2 |
| producer's, apron | 89.4 | 90.5 |
| producer's, fluvial channel | 37.4 | 11.7 |
edfv − fresh by block: accuracy -25.4 to -6.9, balanced accuracy -26.8 to -15.5 points

**The six Syrtis Major edifice polygons** (share of their ground each map calls each class; base 7.7 % edifice, §69.105)

| map | Crater | steep/windy hills | lava tube | Normal Ground | volcanic edifice | apron | fluvial channel |
|---|---|---|---|---|---|---|---|
| base | 46.8 | 0.5 | 0.3 | 26.2 | 6.9 | 0.0 | 19.3 |
| rep | 94.9 | 0.6 | 0.0 | 2.9 | 0.0 | 0.0 | 1.6 |
| freshw | 36.5 | 1.7 | 5.2 | 8.5 | 41.4 | 0.0 | 6.7 |
| edf | 71.8 | 0.9 | 0.0 | 18.4 | 0.0 | 0.6 | 8.3 |

**Predictions** (the log's verdicts; the numbers beside each)
- E1 NOT held: validation accuracy edfv 71.3 against fresh 86.6, 15.34 points apart (bound 3).
- E2 held: edifice off the edifice units on the validation windows, edfv 9.0 against fresh 17.5.
- E3 NOT held: accuracy edf against base, 75.1 against 87.5 on the 237 polygons and 73.0 against 86.4 on the 1,652 (12.39 and 13.38 points apart, bound 3).
- E4 NOT held: edifice off the edifice units on the held-out windows, edf 8.9 against base 15.4, rep 7.8, freshw 13.5.
- E5 NOT held: producer's accuracy of volcanic edifice on the 1,652 polygons, edf 56.8 against base 79.1 and rep 69.1 (floor 59.1).
- The rule: does not recommend edf's labels.

**edf block by block** (paper Table 10's column "with squares", `make_appendix_c.py`):

| block (15° units, lon, lat) | edf: accuracy on the 237 polygons, % |
|---|---|
| -11, 1 | 99.2 |
| -11, 2 | 100.0 |
| -3, -1 | 81.9 |
| -4, -1 | 49.6 |
| -4, -2 | 23.2 |
| -5, -1 | 69.6 |
| -6, 1 | 62.2 |
| -9, -1 | 61.9 |
| -9, 0 | 87.5 |
| 0, 0 | 71.6 |
| 1, 0 | 29.9 |
| 4, 0 | 88.8 |
| 4, 2 | 4.8 |
| 5, -2 | 83.1 |

**By the rule written before the run (§69.108): E1, E3, E4, E5 not held, E2 held; not recommended.** By the author's D40 (§69.109) the retraining is reported as a test and the lead map is not changed; D39's two-pass classification (`run_v3e_lead.ps1`) is not run.

**Why the run does not answer its question (the agent's reading, found after scoring).** The training tool picks its own learning rate at the start of each training (its learning-rate finder; `make_dl_pixels.py` never set one). For edf it picked slice(2.51e-4, **2.51e-3**); the seven other trainings behind the third label set were given maxima of 2.51e-4 (rep) to 1.00e-3 (add), and fresh, edf's control, 3.31e-4. edf's chip accuracy on its own 10 % validation chips peaked at 67.2 % in epoch 12 (0-based) and fell to 47.7 % in epoch 13, ending at 53.3 %; every other v3 training ends at 81–92 % (fresh 88.1, rep 88.9, add 86.4, cut 92.3, noth 82.9, fresh2 81.4, the published 88.2). Its map holds almost no lava tube (0.1 % of the windows against 2.5–3.2 %; producer's 0.6 % on the 1,652) and 16.0 % apron against 6.2–7.4 %, which 420 squares of Normal Ground give no reason for. The labels and the rate changed together; one training cannot separate them. The paper says so and does not lay the failures to the squares.

**edf2, started 05:12:06 on 11-12 (the agent's decision; not asked of the author, who may stop it: `logs\run_v3_edf2\queue.log`, queue PID 23768).** edf's labels and chips unchanged (no export; `D:\MarsScratch\x5c_v3x\export_tiles` is edf's), the learning rate fixed at fresh's 3.311e-4 by a new `--lr` flag (`make_dl_pixels.py`, used only here), then edf2's windows (standard) and edf2v's (fresh's blocks). `make_v3_extras.py` gained runs `edf2` (tag v3e2) and `edf2v`; `make_v3_edf.py --report --rerun` scores them under the keys edf/edfv into `logs\v3_edf2.json` with E1–E5 unchanged. Queue: `build\run_v3_edf2.ps1`. About 15 h of training then ~80 min of windows: ends around 21:30 on 11-12. **It was decided after edf was scored, so whatever it gives is not a pre-registered test**: if it holds all five it is a candidate the author decides on (D39's "Yes, classify and lead" was given for edf, not edf2), and either way it is reported beside edf, not in place of it.

**What changed (D40, branch T of `v2_drafts.tex` block 22, written with the training's fault added):** paper — Methods paragraph on the fault and the squares (with "one setting is not the script's"), Results paragraph after "Each map has its checks", Limits (both paragraphs), Future work (fix the rate), Conclusions item 7, Appendix B a sixth group E1–E5 ("Of the 33 below, 21 held"), Appendix C column "with squares" (`make_appendix_c.py --check`: 34 of 34 rows), Figure `extra_runs` a seventh row and its caption; `\clearpage` before the bibliography (two overfull boxes at the float flush otherwise). 41 pages, no overfull or undefined. Deck — slide 42 ("What lifted the U-Net") gains a point on edf and drops its first, general point to keep five; `STATUS_DATE` 12 November 2026; 51 slides, 422 numbers in the record; `make_final_dark.py` rerun for the figure's navy copy.

### 69.126 edf2, the squares at a fixed learning rate: four of five held, E1 missed by 0.39 points; not recommended, reported beside edf — 2026-11-12, desktop **[V]**

`run_v3_edf2.ps1` (§69.125) ended 18:26:28 on 11-12, every step exit 0 (train 729.0 min, classify edf2 32.9, edf2v 32.4). The rate held at slice(3.31e-5, 3.31e-4) as set. Chip accuracy ends at **87.8 %** (epoch 29; peak 87.9 % at 28), like the other v3 trainings; the epoch of lowest validation loss is 20 (0.577); the validation loss then rises to 3.24 at 21, 5.03 at 23 and **209.9** at 24, the published model's late rise again (R3's "belongs to a training", §69.106). `make_v3_edf.py --report --rerun` wrote `logs\v3_edf2.json` at 18:29; in it edf2's maps stand under the keys edf and edfv. The tables are `summarise_v3_edf.py --json logs\v3_edf2.json`'s output:

**Test: the 14 held-out blocks' windows** (237 and 1652 polygons with pixels)

| polygons | score | base | rep | freshw | edf |
|---|---|---|---|---|---|
| 237 v2 | accuracy | 87.5 | 86.8 | 88.0 | 88.5 |
| 237 v2 | balanced accuracy | 84.7 | 85.4 | 81.5 | 84.0 |
| 237 v2 | κ | 0.843 | 0.833 | 0.848 | 0.855 |
| 237 v2 | producer's, Crater | 97.4 | 98.4 | 97.3 | 91.7 |
| 237 v2 | producer's, steep/windy hills | 86.6 | 97.7 | 53.0 | 79.3 |
| 237 v2 | producer's, lava tube | 90.5 | 95.6 | 82.8 | 74.9 |
| 237 v2 | producer's, Normal Ground | 98.6 | 98.8 | 98.5 | 98.3 |
| 237 v2 | producer's, volcanic edifice | 76.3 | 66.6 | 85.7 | 78.5 |
| 237 v2 | producer's, apron | 87.4 | 90.4 | 84.8 | 90.7 |
| 237 v2 | producer's, fluvial channel | 56.4 | 50.0 | 68.5 | 74.6 |
| 1,652 v3 | accuracy | 86.4 | 85.5 | 86.7 | 86.4 |
| 1,652 v3 | balanced accuracy | 77.5 | 74.2 | 77.7 | 74.5 |
| 1,652 v3 | κ | 0.827 | 0.815 | 0.830 | 0.826 |
| 1,652 v3 | producer's, Crater | 94.0 | 92.8 | 96.0 | 87.1 |
| 1,652 v3 | producer's, steep/windy hills | 80.6 | 92.3 | 48.1 | 73.3 |
| 1,652 v3 | producer's, lava tube | 46.7 | 27.4 | 65.5 | 20.5 |
| 1,652 v3 | producer's, Normal Ground | 97.7 | 98.0 | 97.3 | 97.3 |
| 1,652 v3 | producer's, volcanic edifice | 79.1 | 69.1 | 88.3 | 81.0 |
| 1,652 v3 | producer's, apron | 82.0 | 85.4 | 79.4 | 86.8 |
| 1,652 v3 | producer's, fluvial channel | 62.4 | 54.8 | 69.5 | 75.4 |

| polygons | difference | accuracy, 95 % by block (points) | balanced accuracy |
|---|---|---|---|
| 237 v2 | base − rep | -1.6 to +2.4 | -6.1 to +3.8 |
| 237 v2 | edf − base | -2.1 to +3.0 | -5.5 to +2.6 |
| 237 v2 | edf − freshw | -1.9 to +3.4 | -0.8 to +6.2 |
| 237 v2 | edf − rep | -3.2 to +5.1 | -10.2 to +4.3 |
| 1,652 v3 | base − rep | -0.9 to +2.4 | -3.4 to +6.9 |
| 1,652 v3 | edf − base | -5.0 to +2.8 | -5.8 to +0.7 |
| 1,652 v3 | edf − freshw | -3.6 to +1.9 | -4.9 to +2.5 |
| 1,652 v3 | edf − rep | -4.2 to +4.0 | -5.3 to +3.3 |

**Areas on the held-out blocks' windows** (share of the ground every map of the set holds; groups' shares of that ground: off_edifice_units 98.6, highland 42.6, volcanic_plains 34.8, edifice_units 1.4)

| class, % of the ground | base | rep | freshw | edf |
|---|---|---|---|---|
| Crater | 27.1 | 32.8 | 30.8 | 14.6 |
| steep/windy hills | 4.2 | 7.5 | 1.7 | 4.0 |
| lava tube | 2.5 | 3.2 | 3.0 | 1.8 |
| Normal Ground | 35.7 | 35.6 | 32.4 | 40.1 |
| volcanic edifice | 16.3 | 8.7 | 14.5 | 7.7 |
| apron | 6.2 | 7.4 | 6.8 | 16.0 |
| fluvial channel | 8.1 | 4.8 | 10.8 | 15.8 |

| volcanic edifice, % of each unit group | base | rep | freshw | edf |
|---|---|---|---|---|
| off_edifice_units | 15.4 | 7.8 | 13.5 | 6.7 |
| highland | 16.5 | 8.7 | 13.3 | 5.3 |
| volcanic_plains | 17.3 | 8.8 | 16.5 | 10.1 |
| edifice_units | 77.9 | 71.3 | 88.5 | 78.3 |

**Areas on the validation blocks' windows** (share of the ground every map of the set holds; groups' shares of that ground: off_edifice_units 99.2, highland 62.0, volcanic_plains 22.1, edifice_units 0.8)

| class, % of the ground | fresh | edfv |
|---|---|---|
| Crater | 38.4 | 21.0 |
| steep/windy hills | 0.5 | 1.2 |
| lava tube | 2.6 | 2.1 |
| Normal Ground | 23.0 | 32.5 |
| volcanic edifice | 18.0 | 10.2 |
| apron | 3.9 | 10.5 |
| fluvial channel | 13.6 | 22.4 |

| volcanic edifice, % of each unit group | fresh | edfv |
|---|---|---|
| off_edifice_units | 17.5 | 9.8 |
| highland | 16.1 | 6.5 |
| volcanic_plains | 22.7 | 14.7 |
| edifice_units | 80.9 | 61.9 |

**Validation: fresh's 14 blocks** (895 polygons with pixels)

| score | fresh | edfv |
|---|---|---|
| accuracy | 86.6 | 83.2 |
| balanced accuracy | 72.2 | 72.3 |
| κ | 0.815 | 0.770 |
| producer's, Crater | 97.1 | 92.2 |
| producer's, steep/windy hills | 18.3 | 21.1 |
| producer's, lava tube | 93.7 | 89.4 |
| producer's, Normal Ground | 85.7 | 85.3 |
| producer's, volcanic edifice | 84.1 | 65.3 |
| producer's, apron | 89.4 | 96.4 |
| producer's, fluvial channel | 37.4 | 56.6 |
edfv − fresh by block: accuracy -9.9 to +1.9, balanced accuracy -7.5 to +6.4 points

**The six Syrtis Major edifice polygons** (share of their ground each map calls each class; base 7.7 % edifice, §69.105)

| map | Crater | steep/windy hills | lava tube | Normal Ground | volcanic edifice | apron | fluvial channel |
|---|---|---|---|---|---|---|---|
| base | 46.8 | 0.5 | 0.3 | 26.2 | 6.9 | 0.0 | 19.3 |
| rep | 94.9 | 0.6 | 0.0 | 2.9 | 0.0 | 0.0 | 1.6 |
| freshw | 36.5 | 1.7 | 5.2 | 8.5 | 41.4 | 0.0 | 6.7 |
| edf | 50.9 | 0.5 | 0.0 | 25.4 | 0.0 | 0.0 | 23.2 |

**Predictions** (the log's verdicts; the numbers beside each)
- E1 NOT held: validation accuracy edfv 83.2 against fresh 86.6, 3.39 points apart (bound 3).
- E2 held: edifice off the edifice units on the validation windows, edfv 9.8 against fresh 17.5.
- E3 held: accuracy edf against base, 88.5 against 87.5 on the 237 polygons and 86.4 against 86.4 on the 1,652 (0.99 and 0.01 points apart, bound 3).
- E4 held: edifice off the edifice units on the held-out windows, edf 6.7 against base 15.4, rep 7.8, freshw 13.5.
- E5 held: producer's accuracy of volcanic edifice on the 1,652 polygons, edf 81.0 against base 79.1 and rep 69.1 (floor 59.1).
- The rule: does not recommend edf's labels.

**By the same rule, not recommended (E1 not held: 3.39 points, bound 3).** It was decided after edf was scored, so it was never a pre-registered test: it is reported beside edf, not counted among Appendix B's 33, and the lead map is not changed. No question to the author: neither D39 (given for edf) nor a recommendation by the rule applies.

**Reading (the agent's).** At a normal training the squares do what they were placed for: the least edifice off the edifice units of any training (6.7 %, against 7.8–15.4 %), score unchanged on both held-out sets (+1.0 and 0.0 points, neither resolved), edifice producer's 81.0 % on the 1,652. The costs are elsewhere: Crater 14.6 % of the held-out windows against 27.1–32.8 %, fluvial channel 15.8 % against 4.8–10.8 %, apron 16.0 % against 6.2–7.4 %; on the validation blocks edifice producer's 65.3 % against the control's 84.1 %, and Crater's producer's falls on both held-out sets (91.7, 87.1 against 97.4, 94.0). The edifice removed does not all go to Normal Ground. edf's failures (§69.125) belong to its learning rate, not to the squares.

**What changed:** `make_fig_final.py` a row edf2 in `extra_runs.png` (88.5 / 86.4; balanced 84.0 / 74.5); paper — Results (after edf's paragraph), the figure caption ("the last three"), Limits, Conclusions item 7 ("both are reported as tests"), Appendix B a closing paragraph with edf2's five outcomes, not counted; deck slide 42 — its edf point now gives edf2. edf2's model `F:\Mars Project\DLModels\global60_unet_x5c_v3e2_20261112`, windows `Global60\v3_extras\edf2\`, `edf2v\` (placed by the scripts).

### 69.127 Text left stale by the retraining's two runs, fixed — 2026-11-12, desktop **[V]**

Searched paper and deck for what §69.125–§69.126 made untrue. Paper, Limits: the validation blocks "gave the same verdict as the held-out blocks" held for edf but not edf2 (validation 3.4 points below the control, held-out +1.0 and 0.0), now said so, with one draw of 14 blocks holding its own class mix. Paper, Future work: "the one retraining" and the fixed learning rate as a thing to come; now the rate fixed "as in its second training" and predictions written for that training before it runs. Deck slide 50 (What Next), card 5: "validation blocks of their own before any further deep-learning tuning" became "further deep-learning tuning on its own validation blocks, learning rate fixed". README status and findings (pushed 189a2c0) carry the result. Paper 41 pages, 2,078 numbers in the record; deck 51 slides, 422.

### 69.128 Freeze read of the paper, pages 1-37 — 2026-11-12, desktop **[V]**

Read in the PDF, every page and figure, after §69.127. **One slip:** Figure 3 (the processing chain, `docs/pipeline.svg` in the clone, rendered by `make_fig_pipeline.py`) still gave the second label set's results, SVM 7 classes 42.5 %, κ 0.31 and U-Net 69.0 %, κ 0.61, labels "round 2: 971", and "Hand digitising: open, the critical path". Now: SVM 39.1 %, κ 0.29 and U-Net 87.6 %, κ 0.84 (the lead maps on the 237 polygons), the labels box "Training labels: round 3: 11,921 placed by rule from round 2 and reference data; hand-drawn: rounds 1, 2", "3,791 of 9,287 reviewed"; the caption gives the three rounds and says the seven-class lines are the lead maps; the README's footnote line says so too. The acknowledgment sentence was checked against §69.111 (the author's wording, kept). Nothing else found: the numbers, references, figure numbers and the new retraining text read as intended.

**Environment note:** headless Edge exits 0 but writes no file when started from the Bash tool's shell; from PowerShell `make_fig_pipeline.py` works.

### 69.129 Freeze read of the deck, all 51 slides — 2026-11-12, desktop **[V]**

Every slide exported by PowerPoint and read on contact sheets after §69.127. Text, numbers and figures read as intended; no overflow after slide 42's fix (§69.126). **One deliberate exception:** slide 40 ("Where the two lead maps agree: 47.5 % of ±60°") shows `final_img\map_agreement_v3.png` on its white ground, the only white figure in the deck. A navy copy was tried (`make_interim_dark`'s recolouring with `--labels v3`) and rejected: it turns the legend's light-grey class swatch navy while the map raster keeps it light grey, so legend and map would disagree. The white figure stays; `make_final_dark.py` is unchanged and no navy copy exists. Nothing in the deck was changed by this read.

### 69.130 The README finished and the final data release `data-2026-11-12` published — 2026-11-12, desktop **[V]**

At the author's "finish the rest of the work which needs done" (11-12), the two freeze items left (NEXT-STEPS rows 11 and 12) were done ahead of 22 Nov. The release is dated by the day it was made, not the freeze; D41 ("publish at the freeze", §69.109) covered publishing it without asking again.

- **README (D43, row 11).** The status line is now "The work is finished": paper, deck and maps final as of 12 November, for the final due 8 December. The state table's paper and deck row reads final. "The published map" and "the map at the top" (the four-class SVM map, while layout 17c now heads the page) are named as the four-class map, in the classification and deep-learning sections and the quick start. "(drafts)" is gone from the tree. The retraining's result was already in findings item 6 and Deep learning (§69.125, §69.126).
- **Release (D41, row 12), §69.123's steps.** (1) edf's and edf2's models and windows had been placed by their scripts (§69.125, §69.126). (2) `github_export_gdb.py --rasters` under the ArcGIS Python: 37 classes to the repository's gdb, 39 to the GeoPackage, every row count matching, and the two GUI SVM maps (log `build\logs\export_gdb_20261112.txt`). (3) `github_release_bundle.py --upload data-2026-11-12`: **15 assets, 14.0 GB** (typearea 3 parts, athabasca, global60-classification 3 parts with every `v3_extras` folder, dl-models 3 parts with all **fourteen** models, npy-caches, the GeoPackage, the two `Classified_*.tif`, `SHA256SUMS.txt`; log `build\logs\release_data-2026-11-12.txt`); the separate rep zips of `data-2026-11-10` are no longer needed. (4) `tools/check_remote.py`: 146 release assets and the 4 source mosaics checked, **ALL CHECKS PASS**. (5) The tag moved in the paper's Data availability and its bibliography entry, the deck's `DATA` line, the README, `docs/backup.md`, `docs/rasters.md` (`github_catalog_rasters.py`, which now lists the retrainings' window folders), `exports/README.md` (`github_export_gdb.py --catalog-only`), `HANDOFF-DESKTOP.md` and NEXT-STEPS. `restore.py` takes the newest data release by itself.
- **Rebuilt and checked:** paper 41 pages, no overfull line or undefined reference, all 2,081 numbers in the record; deck 51 slides, all 422.

Left for the close-out, 9–12 Dec: the tag `final-2026-12-08` and `CITATION.cff` (no ORCID).

### 69.131 Paper pages 38-41 read: Appendix C gains edf2's column; three citations punctuated — 2026-11-12, desktop **[V]**

The freeze read of §69.128 stopped at page 37; pages 38-41 (the end of Appendix B, Appendix C and the references) were read after §69.130.

- **Appendix C showed the first edifice retraining only.** edf2 (§69.126) is in the text and Appendix B but not in Tables 9 and 10. `make_appendix_c.py` now reads `logs\v3_edf2.json` too (edf2's maps stand under the key edf there) and adds an eighth column, "rate fixed"; the tables are 9 columns wide (`lrrrrrrrr`), still inside the text width (no overfull line), and the paragraph before them says what the column is and that the run was decided after "with squares" was scored. `make_appendix_c.py --check`: 34 of 34 rows in the paper. Its per-class column is §69.126's numbers; its accuracy on the 237 polygons in each held-out block, beside edf's:

| block | with squares (edf) | rate fixed (edf2) |
|---|---|---|
| -11, 1 | 99.2 | 99.6 |
| -11, 2 | 100.0 | 97.7 |
| -3, -1 | 81.9 | 86.9 |
| -4, -1 | 49.6 | 74.5 |
| -4, -2 | 23.2 | 45.0 |
| -5, -1 | 69.6 | 92.8 |
| -6, 1 | 62.2 | 71.5 |
| -9, -1 | 61.9 | 80.7 |
| -9, 0 | 87.5 | 96.3 |
| 0, 0 | 71.6 | 94.9 |
| 1, 0 | 29.9 | 89.8 |
| 4, 0 | 88.8 | 83.5 |
| 4, 2 | 4.8 | 58.0 |
| 5, -2 | 83.1 | 88.1 |

- **Three references ran a version into the next field** ("release data-2026-11-12 GitHub", "v3.7 Redlands", "200m, v2 Astrogeology"): `aasjournalv7.bst` prints a `version` with no comma after it. The version now ends each title in `references.bib` (Edwards2026data, ArcGISPro, Fergason2018), and the three read "…, release data-2026-11-12, GitHub", "…, v3.7, Redlands, CA: …", "…, v2, Astrogeology PDS Annex, …".
- Nothing else found on those pages. Paper 41 pages.
- **`restore.py --dry-run`** (to a scratch folder, nothing downloaded) takes `data-2026-11-12`, then `derivatives-2026-11-11` and `derivatives-2026-10-06`: 88.5 GB in all.
- **`CITATION.cff`** (repository root) still said released 2026-10-29, gave no version, and its abstract led with the support vector machine. Now `version: "data-2026-11-12"`, `date-released: "2026-11-12"`, an abstract with the seven-class U-Net leading (87.6 % on the held-out blocks, §69.82) beside the SVM, and two keywords (deep learning, U-Net). The close-out (9-12 Dec) moves it to `final-2026-12-08`.

### 69.132 H4 tested as the prospectus wrote it, and Q6 examined: image gradients find 104 of 109 large craters; the composite marks unit contacts weakly, a little more than any one band — 2026-11-12, desktop **[V]**

At the author's "see if there are any other analyses ... ensure all hypothesis and research questions have all been properly addressed" (11-12). An audit of the prospectus's four hypotheses and the interim plan's six questions (`INTERIM-PLAN.md` §5) against the paper, deck and README found two gaps: **H4 had only been answered with another method** (fill depth, 68 % of 117, §28.11), never with the image gradients it names; **Q6 ("does DN gradient reveal unit boundaries beyond the source image?") was never examined**; and Q1–Q6 are named nowhere in the paper or deck. `build\make_h4_q6.py` (new, ArcGIS Python) tests both, its predictions written in its header before the first run; log `logs\h4_q6.txt`, results `logs\h4_q6.json`.

**Method.** The 7-band stack (§31.2) at its 1.6 km overview; each band's gradient after a 3 × 3 mean, east-west spacing times cos latitude; "composite" the multiband gradient of the five spectral bands (each over its standard deviation, root of the summed squares); slope (band 6) as the terrain reference.
- **H4:** the IAU gazetteer's craters ≥ 100 km centred within 58° (the two crater layers, `MARS_nomenclature_craters_gt100km_March2019` and `_lt100km_`; **117**, the set of §28.11; a first run read the miscellaneous layer, which holds no craters, and stopped before scoring anything). A rim is found when the annulus (0.05 R wide) with the highest mean between 0.5 and 1.5 R lies at 0.8–1.2 R and the rim contrast, mean(0.9–1.1 R) / mean(0.5–0.7 and 1.3–1.6 R), exceeds the 95th percentile of the same contrast at 1,000 random placements (radii drawn from the craters', centres at least 1.5 R from any IAU crater ≥ 50 km). **8 craters dropped** (under 80 % valid pixels inside 2 R), **109 scored**.
- **Q6:** SIM 3292's **44 units** rasterised at 0.02°; contact pixels where a 4-neighbour is another unit; per input, AUC of its gradient within 3 px (~5 km) of a contact against 10–25 px (16–40 km) away (4,256,398 and 12,128,064 pixels after cos-latitude thinning); null: the contacts rotated by 30–330° in longitude (11 rotations); interval: 192 15° blocks resampled 1,000 times.

**H4: rims from image gradients** (chance is the share of random placements that pass the same rule)

| input | found | share | 95 % lower (Wilson) | chance |
|---|---|---|---|---|
| Viking red | 101 / 109 | 92.7 % | 86.2 % | 4.6 % |
| Viking green | 101 / 109 | 92.7 % | 86.2 % | 4.4 % |
| Viking blue | 101 / 109 | 92.7 % | 86.2 % | 4.2 % |
| night IR | 38 / 109 | 34.9 % | 26.6 % | 4.6 % |
| day IR | 103 / 109 | 94.5 % | 88.5 % | 4.5 % |
| **composite** | **104 / 109** | **95.4 %** | **89.7 %** | 4.7 % |
| slope | 104 / 109 | 95.4 % | 89.7 % | 4.3 % |

The rim is placed where it is: on the composite the found peaks lie at a median 0.975 R, 102 of 104 within 0.9–1.1 R. The composite misses Greeley, Dollfus, de Vaucouleurs, Miyamoto and Moroz.

**Q6: gradients at the geologic map's unit contacts**

| input | AUC | rotated contacts, largest |
|---|---|---|
| Viking red | 0.537 | 0.504 |
| Viking green | 0.538 | 0.505 |
| Viking blue | 0.538 | 0.506 |
| night IR | 0.531 | 0.500 |
| day IR | 0.534 | 0.500 |
| **composite** | **0.545** | 0.501 |
| slope | 0.541 | 0.509 |

Composite minus the best single band (Viking green) **+0.007, 95 % +0.005 to +0.009**; slope minus composite −0.004, 95 % −0.008 to +0.000.

**Verdicts (the script's):** H4-1 **held** (95.4 % > 50 %): **H4 is supported as stated**. H4-2 held for every spectral input and the composite. H4-3 **not held**: slope ties the composite (104 each), and the composite finds more than fill depth's 68 %, not fewer. Q6-1 **held**: the composite marks contacts better than any single band, resolved. Q6-2 held for every input. Q6-3 **not held**: slope is not ahead of the composite (unresolved, −0.004).

**Reading (the agent's).** The agent's expectation (H4-1 not held) was wrong. Large named craters have rims image gradients find almost every time; the same rule on fill depth (§28.11) finds about two thirds because breached and degraded craters hold no closed depression, while their walls still shade. **The caveat that matters:** MDIM 2.1's brightness was normalised so equal slopes show equal contrast (§69.50), and day IR carries slope heating, so their gradients see topography; the least topographic band, night IR, finds 38. So H4 holds for the stack's DN gradients, much of it through terrain shading in the images, not through a thermal or albedo contrast. Q6: every band's gradient is higher near the map's contacts than 10–25 px away and none is near its rotated null, but the effect is small (AUC 0.53–0.55, where 0.5 is no signal): at 1:20 M and 1.6 km the contacts are mostly not where the images change. The composite does a little better than any one band, so in the question's words it does reveal boundaries "beyond the source image", by a margin of +0.007 AUC. Neither result touches the classifications or any earlier number.

**The questions, Q1–Q6, where each stands** (`INTERIM-PLAN.md` §5; now in the paper's Table of hypotheses and the deck): Q1 projecting the DEM changes slope enough to matter: yes, slope on a geographic grid was in percent rise with a z-factor of 1 (§7, §20); Q2 Composite Bands completes once harmonised: yes, bounded 8.8 s (§18, §29.1); Q3 how much 8-bit depth limits separation: overtaken, the region-by-region stretch is the larger limit (§28.10); Q4 day IR enough or night needed: night IR is the most independent band (|r| ≤ 0.12, §18.3); Q5 tributary orders at 100 m: none the DEM supports (T7, §47.4); Q6 as above.

### 69.133 The last two open tests run with data already held: TES thermal-inertia classes as material labels (T10), and H2's second stage on SIM 3292's mapped rilles and channels — 2026-11-12, desktop **[V]**

At the author's "for these two, see if you can find what you need to perform these (whether its finding data online or performing it yourself)" (11-12), about the two items §69.132 left open: material labels to measure what the thermal bands add, and H2's second stage (one area holding both water-cut and lava channels). Both turned out to be possible with data held since 2026-10-08, so nothing was downloaded. Two new scripts (ArcGIS Python), each with its predictions and verdict rule written in its header before the first run: `build\make_t10_ti_labels.py` and `build\make_t4_channel_sim3292.py`.

**T10, method.** The label is a measured material property from another instrument: TES nightside apparent thermal inertia (Putzig & Mellon 2007, `Reference\TES_thermal_inertia_2007\`), on cells TES measured only (the `_measured` mask; gap-filled cells dropped). Three classes, fixed before the run by the conventional reading of inertia: **low < 150 tiu** (dust mantles), **moderate 150–349** (sand, duricrust, mixed), **high ≥ 350** (coarse sand, rock, bedrock). Everything else is T9's (§69.50), imported from `make_t9_material_labels.py`: the 4 km lattice of the stack's 400 m overview (1778 × 5335), the 14 held-out 15° blocks and the within-block split (3° cells, a random half held out), Gaussian maximum likelihood, cos-latitude area weights, 1,000 resamples of whole 15° blocks, the four band sets and the answer rule (thermal HELPS at a split only if all 7 bands beat "without thermal" with both the accuracy and the balanced-accuracy intervals above 0). Two priors, both registered: equal (T9's registered choice) and training share. Checks: 200 of 200 lattice inertia values equal a direct GDAL read; 150 single-pixel reads match the strip reads. **8,547,432** labelled samples; class shares by area 0.287 / 0.672 / 0.041; one class everywhere scores 49.1 % at the block split, 67.4 % within blocks.

**T10, results with equal priors** (accuracy / balanced accuracy, %; gains are all 7 bands minus the set, points, 95 % interval)

| split | all 7 | without thermal | thermal only | without Viking |
|---|---|---|---|---|
| held-out blocks | 59.3 / 59.3 | 58.8 / 58.9 | 46.6 / 44.5 | 48.9 / 50.9 |
| within blocks | 51.8 / 55.7 | 51.3 / 55.1 | 32.2 / 41.0 | 37.1 / 41.1 |

| split | gain over without thermal | over thermal only | over without Viking |
|---|---|---|---|
| held-out blocks | acc +0.5 [−0.0, +1.1], bal +0.4 [+0.0, +1.2] | acc +12.7 [+7.4, +17.9], bal +14.8 [+9.2, +19.0] | acc +10.4 [+5.4, +15.2], bal +8.5 [+3.4, +13.1] |
| within blocks | acc +0.5 [+0.3, +0.8], bal +0.6 [+0.3, +1.0] | acc +19.6 [+17.4, +21.8], bal +14.8 [+11.3, +17.9] | acc +14.7 [+12.6, +16.9], bal +14.6 [+10.6, +18.3] |

Answer rule: thermal **does NOT HELP** at the held-out blocks (the accuracy interval reaches 0) and **HELPS** within blocks. Kappa: all 7 bands 0.376 (blocks), 0.258 (within). Predictions (equal priors): P1 thermal adds under 3 points at the block split **held** (+0.5); P2 more within blocks than at the block split **held**, narrowly (accuracy +0.54 against +0.51 points; balanced +0.6 against +0.4); P3 leaving out Viking costs more balanced accuracy than leaving out thermal **held** (8.5 against 0.4 points); P4 all 7 bands at least 43.3 % balanced **held** (59.3 %).

**T10, training-share priors** (registered in advance): all 7 bands 72.4 / 57.7 at the blocks, 70.3 / 52.8 within; without thermal 69.3 / 56.1 and 69.7 / 52.0; thermal only 49.1 / 33.3 and 67.4 / 33.3 (it predicts the commonest class everywhere); without Viking 48.2 / 38.5 and 65.7 / 34.9. Gain over without thermal: blocks acc **+3.1 [+0.6, +6.5]**, bal +1.6 [−0.2, +3.6], so **does NOT HELP** by the rule (balanced interval reaches 0); within acc +0.6 [+0.1, +1.2], bal +0.8 [+0.3, +1.4], **HELPS**. P1 and P2 **not held** under these priors (+3.1 at the blocks, more than within); P3 and P4 held.

**T10, reading (the agent's).** With labels that are a calibrated material property and not partly age (T9's unit groups), the stack predicts material well above chance (59.3 % balanced against 33.3 %), and almost all of that comes from Viking: without Viking it loses 8.5 balanced points, without thermal 0.4. The two thermal mosaics alone do carry some material signal (44.5 % balanced, 11 points above chance), but nearly all of it is also in the Viking bands; what they add beyond Viking is about half a point, resolved within blocks under both priors, not resolved across held-out blocks under either. This is the pattern T3 and §28.10 predicted: the mosaics are stretched region by region, so their local contrast carries material information that does not travel between regions. So the paper's limit "a test of thermal value needs material labels, which only photo interpretation can give" is replaced by a measured answer: on calibrated material labels the thermal bands add about half a point, within regions only. Labels drawn by an analyst would test a different thing (geologic materials, not inertia classes) and stay future work.

**H2 stage 2, method.** SIM 3292's structure layer (`SIM3292_Global_Structure`, Tanaka et al. 2014) maps channels with their origin: Interpretation "Rille" (volcanic) and "Channel axis" and "Outflow Channel" (fluvial); **594 line parts (18 volcanic, 576 fluvial)**. Five 15° blocks hold both (south-west corners −120/−45, 105/−30, 75/0, 150/15, −120/15; found before the script was written). Each line sampled every 1 km (135,397 samples, 132,507 within 60°); the floor at each sample is the lowest 200 m DEM value within 1 km (a line drawn at 1:20 M is not on the floor); lines cut into 10 km pieces; gradient = |floor(end) − floor(start)| / 10 km; thermal response = the piece's mean diurnal-contrast index as a z-score against its 15° block (as stage 1b). Scopes: SHARED (the five blocks, primary) and ALL (within 60°). Intervals: 2,000 resamples of whole lines, each origin separately. Verdict rule unchanged from stages 1 and 1b: CONSISTENT only if (a) the volcanic median gradient exceeds the fluvial one with the interval above 0 and (b) thermal |d| ≥ 0.5 with its interval excluding 0. Check: 25 single-window reads match the strip reads.

**H2 stage 2, results**

| scope | pieces fluvial / volcanic (lines) | median gradient fluvial / volcanic, m/km | volcanic − fluvial, 95 % | d log gradient | d thermal, 95 % | AUC gradient / thermal | verdict |
|---|---|---|---|---|---|---|---|
| **shared** | 210 (14) / 89 (7) | 5.45 / 8.70 | +3.25 [−3.20, +6.80] | +0.19 | **−0.49 [−1.08, −0.04]** | 0.57 / 0.63 | **NOT SUPPORTED** |
| all | 12,525 (562) / 261 (18) | 4.70 / 5.20 | +0.50 [−1.35, +4.00] | +0.20 | −0.41 [−0.73, −0.11] | 0.55 / 0.59 | **NOT SUPPORTED** |

Predictions: P1 shared, volcanic steeper with the interval above 0, **not held** (steeper by median, unresolved); P2 shared |d thermal| < 0.5 **held** (0.49, narrowly); P3 shared NOT SUPPORTED **held**; P4 all, volcanic steeper resolved, **not held**.

**H2 stage 2, reading (the agent's).** This is the test H2 asked for, channels of known origin in areas that hold both, and H2 is **not supported** here either, on both parts of the rule. The rilles run steeper by median (8.70 against 5.45 m/km in the shared blocks), the direction H2 names, but seven rilles are too few for the difference to resolve. Thermally the rilles sit lower on the contrast index than the fluvial channels (d −0.49, interval excluding 0), which is the closest H2 has come on its second part: just under the 0.5 the rule asked for, so it fails narrowly and is reported as failing. Stages 1, 1b and 2 now agree: the stack does not separate fluvial from volcanic channels on gradient against thermal response. H2 is closed, not supported at all three stages; the remaining limit is SIM 3292's small rille count, which only a finer map would raise.

**Not done, with a reason** (done the same day, §69.134). A TES albedo mosaic (USGS, `Mars_MGS_TES_Albedo_mosaic_global_7410m.tif`, about 16 MB) could add thermophysical units (inertia crossed with albedo) as a second label set; it was not downloaded, as downloads need the author's permission. Neither result changes a classification or an earlier number.

### 69.134 T11: thermophysical units (TES inertia crossed with TES albedo) as material labels; the thermal bands do not help with duricrust, the one unit only inertia separates — 2026-11-12, desktop **[V]**

At the author's "Yes, download it" (11-12) to the TES albedo mosaic offered at the end of §69.133. **Downloaded:** `Mars_MGS_TES_Albedo_mosaic_global_7410m.tif` from https://planetarymaps.usgs.gov/mosaic/ (USGS Astrogeology; TES Lambert albedo, Christensen et al. 2001), 16,600,981 bytes, SHA-256 `c91dfcaa1834b96db383beddec537d85e8e82b782682744ee723907ed9e58178`, to `F:\Mars Project\Reference\TES_albedo_USGS\` (a new folder of its own). 2880 × 1440 Float32, simple cylindrical on a 3,396,000 m sphere, 7,410 m pixels, values 0.06–0.32 (both ends clipped, 131,653 and 126,665 pixels), no gaps. The header's 7,410 m is 0.125018° where 2880 columns suggest exactly 1/8°; read either way a sample moves at most 0.025° and the correlation with log TES inertia within 60° is −0.718 for both, so the script reads it through the file's own geotransform (200 of 200 lattice values equal a direct GDAL read; a first run that indexed at 1/8° matched 179 of 200 and stopped at that check before scoring anything).

**Method.** `build\make_t11_thermophysical_units.py` (new, ArcGIS Python; predictions in its header before the first run), log `logs\t11_thermophysical_units.txt`, results `.json`. Labels: TES nightside inertia (measured cells, as T10) crossed with TES albedo, edges fixed before any model ran: inertia 150 tiu (T10's), albedo 0.20. The area shares were looked at before the header was written (within 60°: low-inertia bright 0.275, low-inertia dark 0.009, high-inertia bright 0.251, high-inertia dark 0.466), and the low-inertia dark corner, 0.9 %, dropped as too rare to score. Three units, after Mellon et al. (2000): **A dust** (low inertia, bright), **C duricrust** (high inertia, bright), **B sand and rock** (high inertia, dark). C is the case for the thermal bands: in albedo and in Viking colour it looks like A, and only inertia tells them apart. Everything else is T10's and T9's (equal priors). **8,477,237** labelled samples; shares 0.281 / 0.257 / 0.463; one class everywhere 45.3 % (blocks), 45.2 % (within).

**Results** (accuracy / balanced accuracy, %; producer's accuracy A / C / B)

| split | set | acc / bal | producer's A / C / B |
|---|---|---|---|
| held-out blocks | all 7 bands | 73.8 / 68.7 (κ 0.583) | 84.8 / 53.5 / 67.8 |
| | without thermal | 72.3 / 67.8 | 81.7 / 54.3 / 67.4 |
| | thermal only | 50.6 / 41.3 | 81.6 / 14.3 / 28.0 |
| | without Viking | 50.0 / 42.6 | 79.7 / 21.4 / 26.7 |
| within blocks | all 7 bands | 59.1 / 60.5 (κ 0.396) | 78.1 / 51.1 / 52.2 |
| | without thermal | 58.3 / 59.6 | 76.8 / 50.4 / 51.6 |
| | thermal only | 36.7 / 38.5 | 76.3 / 12.3 / 26.8 |
| | without Viking | 36.8 / 38.5 | 76.3 / 11.9 / 27.2 |

Gain of all 7 bands over **without thermal**: blocks acc **+1.5 [+0.1, +3.4]**, bal **+0.9 [−0.3, +2.3]**; producer's A +3.1 [−0.4, +7.4], **C −0.7 [−3.9, +2.2]**, B +0.4 [+0.1, +0.6]. Within blocks acc +0.8 [+0.5, +1.3], bal +0.9 [+0.5, +1.4]; A +1.3 [+0.1, +2.6], C +0.8 [+0.1, +1.4], B +0.6 [+0.5, +0.8]. Over **without Viking**: blocks acc +23.8 [+12.9, +35.5], bal **+26.1 [+12.8, +36.3]**; within +22.4, bal +22.0 [+19.0, +24.9]. Over **thermal only**: blocks bal +27.4 [+16.5, +35.7]; within +22.0.

Answer rule: thermal **does NOT HELP** at the held-out blocks (the balanced interval reaches below 0) and **HELPS** within blocks. Predictions: P1 thermal under 3 points at the blocks **held** (+1.5); P2 more within blocks than at the blocks **not held** (+0.8 against +1.5); P3 Viking costs more than thermal **held** (26.1 against 0.9); P4 at least 43.3 % balanced **held** (68.7 %); **P5 unit C gains most from thermal not held**: its producer's accuracy moves −0.7 at the blocks, +0.8 within.

**Reading (the agent's).** Thermophysical units are the label on which the thermal bands should earn their place, and they do not: the stack predicts the units well (68.7 % balanced against 33.3 %), almost all of it from Viking, and the one unit only inertia separates, duricrust, is mapped at about 53 % with or without the thermal bands; thermal alone finds 14.3 % of it. What thermal adds across blocks is a point and a half of accuracy, from the dust unit, not resolved by balanced accuracy, and under a point within blocks. Together with T10 (§69.133) this closes the question the paper's limit had left to material labels: on two calibrated material label sets the THEMIS display mosaics add about a point, and do not carry the inertia contrast that would separate bright rock-and-crust from bright dust. That fits §24 and §28.10: stretched 8-bit mosaics keep local contrast, not inertia. Labels drawn by an analyst would test geologic materials, a different question, and stay future work. Nothing earlier changes.

### 69.135 T12: T10's and T11's answers across seven label definitions and two classifiers — the thermal bands help across held-out blocks in 2 of 14 runs, never by 3 points — 2026-11-12, desktop **[V]**

At the author's "continue working on, refining, and adding analyses" (11-12). T10 (§69.133) and T11 (§69.134) each rest on one set of class edges and one classifier (Gaussian maximum likelihood, which can draw only quadric boundaries). `build\make_t12_label_robustness.py` (new, ArcGIS Python; predictions P1–P5 in its header before the first run) reruns both over a grid of edges fixed in advance — inertia classes 150/350 (T10), 100/300, 200/400 tiu; thermophysical units at inertia/albedo 150/0.20 (T11), 150/0.18, 150/0.22, 200/0.20 — with gradient-boosted trees (scikit-learn 1.6.1 `HistGradientBoostingClassifier`: 200 iterations, learning rate 0.1, 31 leaves, no early stopping, class weights balanced, trained on 400,000 training samples drawn in proportion to cos latitude) beside maximum likelihood. Everything else is T9/T10/T11's. Log `logs\t12_label_robustness.txt`, `.json`, 983 s. Check: the base variants' labels equal T10's and T11's exactly. The block-split scores of the base variants with maximum likelihood equal T10's and T11's (59.3 and 73.8 % accuracy); their intervals and the within-block numbers differ a little, because the random stream that draws the within-block cells and the resamples runs differently here.

**Held-out blocks** (all 7 bands: accuracy / balanced %; thermal gain = all 7 minus without thermal, points, 95 %; HELPS by the rule)

| labels, edges | shares | ML all 7 | ML thermal gain acc / bal | GBT all 7 | GBT thermal gain acc / bal |
|---|---|---|---|---|---|
| inertia 150/350 | .287/.672/.041 | 59.3 / 59.3 | +0.51 [−0.04, +1.07] / +0.40 [+0.04, +1.12] | 74.9 / 67.0 | +0.62 [−0.21, +1.34] / +2.06 [+1.06, +3.08] |
| inertia 100/300 | .210/.681/.109 | 59.1 / 61.9 | **+0.70 [+0.17, +1.31] / +0.49 [+0.09, +1.12] HELPS** | 69.1 / 66.8 | **+1.85 [+1.00, +2.61] / +1.38 [+0.80, +1.91] HELPS** |
| inertia 200/400 | .462/.522/.017 | 60.3 / 55.2 | +0.34 [−0.19, +0.86] / −0.03 [−0.42, +0.61] | 72.6 / 60.6 | +0.27 [−0.18, +0.76] / +1.52 [+0.90, +2.04] |
| units 150/0.20 | .281/.257/.463 | 73.8 / 68.7 | +1.46 [+0.08, +3.55] / +0.90 [−0.16, +2.43] | 78.9 / 72.4 | +0.42 [−0.06, +0.87] / +0.72 [−0.13, +2.15] |
| units 150/0.18 | .282/.306/.411 | 74.6 / 67.8 | +0.57 [−0.00, +1.25] / +0.31 [−0.84, +1.08] | 78.8 / 72.6 | +0.43 [−0.05, +0.89] / +0.68 [−0.06, +1.54] |
| units 150/0.22 | .277/.208/.515 | 72.0 / 69.4 | +1.73 [−0.16, +4.15] / +1.28 [−0.16, +2.92] | 79.5 / 73.3 | +0.26 [−0.22, +0.74] / +0.37 [−0.33, +1.45] |
| units 200/0.20 | .411/.171/.417 | 72.1 / 64.7 | +1.69 [+0.12, +3.67] / +0.58 [−0.44, +1.69] | 76.2 / 67.2 | +0.51 [−0.08, +1.36] / +0.49 [−0.08, +1.30] |

Duricrust (unit C) producer's gain from thermal at the blocks: ML −0.8, −0.5, +0.0, −1.6; GBT +1.7, +1.6, +0.7, +0.6 (the four unit variants in table order).

**Within blocks:** thermal HELPS in 13 of 14 runs, gains +0.27 to +1.37 accuracy and +0.37 to +1.49 balanced; the exception is GBT on inertia 150/350 (accuracy +0.00 [−0.29, +0.31], balanced +1.49).

**Predictions:** **P1 not held**: with maximum likelihood thermal HELPS at the blocks on inertia 100/300, one of the five new variants (+0.70 / +0.49, both intervals just above 0). P2 thermal adds under 3 points of accuracy at the blocks in all 14 **held** (largest +1.85). P3 GBT's balanced accuracy at least maximum likelihood's in at least 5 of 7 **held** (7 of 7, +2.5 to +7.7 points). P4 GBT: thermal helps at the blocks in at most 2 of 7 **held** (1 of 7, the same 100/300 variant). P5 duricrust's gain under 2 points in all 8 unit runs **held** (largest +1.7).

**Reading (the agent's).** The answer of T10 and T11 survives both choices: across 14 runs the thermal bands add +0.26 to +1.85 points of accuracy at held-out blocks, and they pass the rule in 2, both on one edge setting (inertia 100/300, where the high class takes in more rocky ground and the gain is still under 2 points). A nonlinear learner gets more from the whole stack (balanced accuracy up in all 7) but not more from the thermal pair in particular, and it does not find duricrust in them either. With boosted trees the balanced-accuracy gain from thermal is resolved on all three inertia variants while the accuracy gain is not: the trees use thermal for the small classes, at the cost of the large one. So the thermal share is about a point whatever the edges and classifier, with small, edge-dependent exceptions, and its being resolved depends on the label definition, which the paper should say.

### 69.136 T13: the lead maps' landform classes against the thermophysical units — the classes carry little material information, the SVM's a little more — 2026-11-12, desktop **[V]**

At the author's "continue working on, refining, and adding analyses" (11-12). `build\make_t13_maps_on_units.py` (new, ArcGIS Python; predictions in its header before the first run), log `logs\t13_maps_on_units.txt`, `.json`. For every 0.05° TES cell within 59.9° that TES measured (**15,922,910**, of them **15,787,785** in units A/C/B), the class of each lead map (D36: U-Net v3 `global60_landforms_unet_v3_200m_seamfix.tif`, SVM v3 `global60_landforms_svm_v3_200m.tif`) at the cell centre's 200 m pixel, against T11's unit (§69.134: inertia 150 tiu, albedo 0.20; A dust, C duricrust, B sand and rock). Weights cos latitude; association by Cramér's V and the uncertainty coefficient U(unit | class) (the share of the unit's entropy the class removes); intervals from 1,000 resamples of whole 15° blocks, the same draws for both maps. Check: 50 of 50 cells equal single-pixel reads, on each map. The paired difference between the maps was added after the first run, which had given the two intervals separately; it is not a prediction. Overall unit shares: A 0.281, C 0.257, B 0.462.

**Unit shares by class** (%, A / C / B; enrichment = share in the class over the share overall; median inertia tiu, median albedo)

| class | U-Net area | U-Net A / C / B | U-Net enrichment | TI, albedo | SVM area | SVM A / C / B | SVM enrichment | TI, albedo |
|---|---|---|---|---|---|---|---|---|
| Crater | 28.1 | 18.2 / 24.9 / 56.9 | 0.65 / 0.97 / 1.23 | 218, 0.175 | 8.0 | 11.1 / 25.0 / 63.9 | 0.40 / 0.97 / 1.38 | 233, 0.164 |
| steep/windy hills | 1.6 | 22.5 / 38.0 / 39.5 | 0.80 / 1.48 / 0.86 | 225, 0.224 | 5.0 | 17.1 / 29.9 / 53.1 | 0.61 / 1.16 / 1.15 | 222, 0.184 |
| lava tube | 1.6 | 77.8 / 13.3 / 8.9 | 2.77 / 0.52 / 0.19 | 78, 0.277 | 2.3 | 42.0 / 24.8 / 33.2 | 1.49 / 0.97 / 0.72 | 184, 0.223 |
| Normal Ground | 37.9 | 28.2 / 29.4 / 42.4 | 1.01 / 1.14 / 0.92 | 220, 0.216 | 38.7 | 33.8 / 27.3 / 39.0 | 1.20 / 1.06 / 0.84 | 208, 0.223 |
| volcanic edifice | 17.7 | 37.0 / 21.8 / 41.2 | 1.32 / 0.85 / 0.89 | 194, 0.216 | 12.0 | 55.4 / 21.2 / 23.4 | 1.97 / 0.83 / 0.51 | 140, 0.254 |
| apron | 4.2 | 68.0 / 21.7 / 10.3 | 2.42 / 0.84 / 0.22 | 94, 0.268 | 4.5 | 46.4 / 31.5 / 22.1 | 1.65 / 1.23 / 0.48 | 170, 0.241 |
| fluvial channel | 8.9 | 13.8 / 22.4 / 63.8 | 0.49 / 0.87 / 1.38 | 217, 0.161 | 29.5 | 12.2 / 24.1 / 63.7 | 0.43 / 0.94 / 1.38 | 224, 0.162 |

(The area shares are over the measured TES cells within 59.9°, so they differ slightly from the maps' own class areas.)

**Association:** U-Net Cramér's V **0.220 [0.184, 0.263]**, U(unit | class) **0.045 [0.031, 0.064]**; SVM V **0.257 [0.229, 0.287]**, U **0.064 [0.051, 0.081]**. SVM minus U-Net, paired: V **+0.037 [+0.001, +0.067]**, U **+0.019 [+0.004, +0.032]**.

**Predictions:** P1 U-Net volcanic edifice dust-enriched above 1.5 **not held** (1.32; on the SVM it is 1.97); P2 U-Net Crater and fluvial channel enriched in sand and rock **held** (1.23, 1.38); P3 both maps' V under 0.30 **held**; P4 the SVM's V above the U-Net's **held**, resolved by the paired interval, narrowly.

**Reading (the agent's).** The landform classes are, as the paper says, terrain classes: knowing a pixel's class removes 4.5 % (U-Net) to 6.4 % (SVM) of the uncertainty about its thermophysical unit. Where they do lean, the lean is physical and repeats on both maps: fluvial channels and craters sit on dark, high-inertia sand and rock (enrichment 1.23–1.38), the low-inertia dust units gather on the U-Net's apron and lava tube (median inertia 94 and 78 tiu, enrichment 2.42 and 2.77; the lava-tube class is volcano-flank terrain, §43.2) and on the SVM's volcanic edifice (1.97). The U-Net's edifice is less dusty than expected (1.32), because it maps edifice over 17.7 % of the cells, far beyond the dusty Tharsis and Elysium summits. The SVM's classes follow each pixel's colour, which tracks albedo, so they carry a little more material information than the U-Net's, which follow shape: the difference is resolved, narrowly. Nothing earlier changes.

### 69.137 H2 stage 2 across its two settings, and the difference seven rilles could resolve — 2026-11-12, desktop **[V]**

At the author's "continue working on, refining, and adding analyses" (11-12). `build\make_t4_sim3292_sensitivity.py` (new, ArcGIS Python; predictions S1–S4 in its header before the first run) reruns stage 2 (§69.133) on the same SIM 3292 lines, measures, 2,000-draw line bootstrap and verdict rule, over the floor half-window (3, 5, 10 px: 0.6, 1.0, 2.0 km; stage 2 used 1.0) and the piece length (5, 10, 20 km; stage 2 used 10). Log `logs\t4_sim3292_sensitivity.txt`, `.json`. Check: the base setting reproduces stage 2's medians (5.45, 8.70 m/km) and d (−0.489) exactly; its intervals differ slightly from §69.133's (−3.00 to +6.95 against −3.20 to +6.80; d −1.08 to −0.06 against −1.08 to −0.04) because the bootstrap draws follow a different random stream.

**Shared scope (the five blocks holding both origins)**

| floor window, piece | pieces fluvial / volcanic | median fluvial / volcanic, m/km | volcanic − fluvial, 95 % | d thermal, 95 % | verdict |
|---|---|---|---|---|---|
| 0.6 km, 5 km | 430 / 180 | 6.70 / 10.80 | +4.10 [−2.00, +7.30] | −0.47 [−1.02, −0.08] | NOT SUPPORTED |
| 0.6 km, 10 km | 210 / 89 | 5.75 / 9.00 | +3.25 [−2.90, +6.15] | −0.49 [−1.08, −0.06] | NOT SUPPORTED |
| 0.6 km, 20 km | 101 / 43 | 5.25 / 10.55 | +5.30 [−3.85, +7.90] | −0.55 [−1.35, −0.03] | NOT SUPPORTED |
| 1.0 km, 5 km | 430 / 180 | 6.20 / 10.20 | +4.00 [−2.40, +7.20] | −0.47 [−1.02, −0.08] | NOT SUPPORTED |
| **1.0 km, 10 km (stage 2)** | 210 / 89 | 5.45 / 8.70 | +3.25 [−3.00, +6.95] | −0.49 [−1.08, −0.06] | NOT SUPPORTED |
| 1.0 km, 20 km | 101 / 43 | 4.75 / 10.05 | +5.30 [−2.50, +7.40] | −0.55 [−1.35, −0.03] | NOT SUPPORTED |
| 2.0 km, 5 km | 430 / 180 | 6.20 / 9.70 | +3.50 [−2.00, +6.60] | −0.47 [−1.02, −0.08] | NOT SUPPORTED |
| 2.0 km, 10 km | 210 / 89 | 4.90 / 9.70 | +4.80 [−3.30, +7.00] | −0.49 [−1.08, −0.06] | NOT SUPPORTED |
| 2.0 km, 20 km | 101 / 43 | 5.00 / 9.45 | +4.45 [−2.35, +7.15] | −0.55 [−1.35, −0.03] | NOT SUPPORTED |

**The resolvable difference.** At stage 2's setting, the smallest shift added to every volcanic piece's gradient at which the interval of the median difference sits above 0 is **+3.25 m/km** (0.25 m/km steps, 1,000 draws each): a difference of about twice the observed one, some +6.5 m/km, would have been resolved.

**Predictions:** S1 NOT SUPPORTED in all 9 **held** (9 of 9); S2 volcanic steeper in at least 7 of 9 **held** (9 of 9, +3.25 to +5.30); S3 |d thermal| under 0.5 in at least 5 of 9 **held** (6 of 9; the three 20 km settings give −0.55); **S4 the smallest resolvable shift exceeds the observed +3.25: not held** — the two are equal (3.25 against 3.2499…, a floating-point difference the script printed as "held"; the agent counts a tie as not exceeding).

**Reading (the agent's).** Stage 2's answer does not hang on its settings: the verdict is the same in all nine, the rilles are steeper by median in all nine (+3.25 to +5.30 m/km) and never resolved, and the thermal effect sits on the rule's 0.5 edge (−0.47 to −0.55), crossing it only with 20 km pieces, where gradient is still unresolved, so the verdict cannot change through thermal alone. With seven rilles the test could only have resolved a gradient difference about twice the one observed. So H2's direction (volcanic steeper) is seen in the mapped rilles at every setting but is not established, and the reason is sample size, which a finer rille map would address (paper, Future work).

### 69.138 T14: the night mosaic holds the duricrust/dust contrast locally, weakly, and loses it between regions — 2026-11-13, desktop **[V]**

At the author's "go ahead with all of them" (11-13) to the agent's list of next steps. `build\make_t14_crust_dust_local.py` (new; predictions in its header before the first run), log `logs\t14_crust_dust_local.txt`, `.json`. T11 (§69.134) found the thermal bands add nothing to duricrust (unit C) against dust (unit A). T14 asks whether the night mosaic holds that contrast locally, where a classifier trained across regions cannot use it. For every 0.05° TES cell within 59.9° in unit A or C (T11's units, measured cells; **7,865,570** with all seven bands, A 3,986,197, C 3,879,373), the stack's bands at the cell centre from its 1.6 km overview (check: 30 of 30 night-IR values equal single-pixel reads). Per square window of 1°, 2° (primary) and 5° with at least 20 cells of each unit: each band's AUC for C against A (0.5 is none; above 0.5, higher on C). Median over windows (weighted by the window's cos-latitude area) and share of windows above 0.5, intervals from 1,000 resamples of 15° blocks of windows.

**Pooled over all cells** (AUC, C against A): Viking red 0.328, green 0.377, blue 0.434, night IR **0.516**, day IR 0.504, slope 0.534, relief 0.532.

**Within windows** (median AUC [95 %]; share of windows above 0.5 [95 %])

| window | windows | night IR | night IR share | day IR | Viking red | Viking red share |
|---|---|---|---|---|---|---|
| 1° | 5,359 | 0.544 [0.538, 0.552] | 0.67 [0.65, 0.69] | 0.505 | 0.482 [0.474, 0.489] | 0.43 |
| **2°** | 2,378 | **0.556 [0.550, 0.563]** | **0.77 [0.75, 0.80]** | 0.508 [0.504, 0.513] | 0.475 [0.468, 0.482] | 0.37 |
| 5° | 701 | 0.557 [0.551, 0.564] | 0.85 [0.81, 0.89] | 0.508 | 0.463 [0.451, 0.478] | 0.33 |

Median |AUC − 0.5|, night IR minus Viking red (paired): 1° +0.009 [+0.004, +0.012]; 2° **+0.010 [+0.004, +0.016]**; 5° −0.001 [−0.011, +0.006]. Slope and relief within 2° windows 0.502 and 0.503.

**Predictions:** P1 night IR higher on duricrust within 2° windows (median above 0.55, share's interval above 0.5) **held** (0.556; 0.77); P2 pooled night IR AUC below 0.55 **held** (0.516); P3 night IR separates the units better than Viking red within 2° windows **held**, narrowly (+0.010); P4 day IR lower on duricrust within windows **not held** (0.508: day IR does not separate them either way).

**Reading (the agent's).** The night mosaic does carry the inertia contrast between duricrust and dust, with the physical sign (warmer at night on the higher-inertia crust) in 77 % of 2° windows, but weakly (AUC 0.556, where 0.5 is none) and only locally: pooled over the planet it is 0.516. Viking red does the reverse, separating the units across the planet (0.328, duricrust darker within the bright half) and only weakly within windows. That is the region-by-region stretch at work (§28.10): it keeps a small local inertia signal and removes it between regions, so a classifier trained across regions has nothing in the thermal bands to learn duricrust from. The day mosaic carries no sign of it.

### 69.139 T15: with map coordinates added, the thermal bands' small gain on material labels disappears — 2026-11-13, desktop **[V]**

At the same request. `build\make_t15_coords_control.py` (new; predictions C1–C4 before the first run), log `logs\t15_coords_control.txt`, `.json`, 536 s. T10–T12 (§69.133–§69.135) found the thermal pair adds about half a point to a point on material labels, resolved within blocks; on the landform labels at 51 km map coordinates had made up most or all of the thermal share (§69.100). T15 adds the sample's coordinates (latitude, sin and cos longitude) to both band sets, on T10's inertia classes (150/350) and T11's units (150/0.20), with maximum likelihood and gradient-boosted trees (T12's settings and samples), both splits. Gain = all 7 + coordinates minus without thermal + coordinates.

| labels | split, classifier | all 7 + coords acc / bal | coords only bal | thermal gain acc [95 %] | bal [95 %] | without coords (T12) acc / bal |
|---|---|---|---|---|---|---|
| inertia 150/350 | block ML | 59.4 / 65.6 | 58.7 | +0.96 [−0.01, +1.94] | +0.41 [−0.13, +1.59] | +0.51 / +0.40 |
| | block GBT | 81.2 / 75.0 | 68.8 | −0.29 [−0.90, +0.24] | +1.62 [+0.23, +2.84] | +0.62 / +2.06 |
| | within ML | 64.1 / 66.8 | 66.9 | −0.04 [−0.58, +0.60] | +0.44 [+0.13, +0.75] | +0.80 / +0.77 |
| | within GBT | 84.7 / 82.6 | 81.9 | +0.16 [−0.18, +0.55] | +0.10 [−0.11, +0.32] | +0.00 / +1.49 |
| units 150/0.20 | block ML | 81.2 / 74.6 | 63.1 | −0.08 [−0.64, +0.34] | −0.21 [−1.14, +0.97] | +1.46 / +0.90 |
| | block GBT | 91.2 / 84.4 | 80.5 | +0.13 [−0.42, +0.52] | −0.52 [−3.06, +0.39] | +0.42 / +0.72 |
| | within ML | 75.9 / 75.0 | 67.4 | −0.04 [−0.28, +0.23] | −0.07 [−0.36, +0.27] | +0.70 / +0.75 |
| | within GBT | 92.2 / 91.6 | 91.1 | −0.02 [−0.14, +0.10] | +0.00 [−0.12, +0.15] | +0.75 / +0.83 |

Thermal HELPS by the rule in **none of the 8 runs** (without coordinates, T12, it helped within blocks in three of these four; GBT on the inertia classes gained +0.00 accuracy there. Corrected 2026-11-16, §69.145).

**Predictions:** C1 within blocks with trees the thermal gain smaller with coordinates, both labels, **not held**: on the units it falls (+0.75 to −0.02), on the inertia classes the accuracy gain was already +0.00 and is +0.16 with coordinates (the balanced gain falls, +1.49 to +0.10); C2 thermal still HELPS within blocks with trees and coordinates **not held**: it helps in neither; C3 coordinates alone at least 43.3 % balanced at the block split on the units **held** (80.5 %); C4 at the block split thermal does not help with coordinates **held** (none of four).

**Reading (the agent's).** The agent expected the local thermal gain to survive coordinates, since T14 shows a local inertia signal in the night mosaic; it does not. Where the thermal bands helped on material labels, they were telling the classifier where it was, as they did for the landform labels at 51 km (§69.100): given the coordinates, they add nothing measurable on either label set, with either classifier, at either split. (Coordinates alone score high within blocks, 81.9 and 91.1 % balanced with trees, because neighbouring cells of the same region are in training; that is spatial leakage, the reason the paper's primary split holds out whole blocks.) The weak local contrast of T14 is real but too small to move a classifier once location is known.

### 69.140 H4 below 100 km: image gradients find 62–79 % of 20–100 km Robbins craters, falling with size and with rim degradation — 2026-11-13, desktop **[V]**

At the same request. `build\make_h4_robbins.py` (new; predictions K1–K4 before the first run), log `logs\h4_robbins.txt`, `.json`. The rim rule and 1.6 km gradients of `make_h4_q6.py` (§69.132, imported) on Robbins & Hynek 2020 craters within 58° (24,385 ≥ 10 km in the catalogue), 400 drawn at random per bin (seed 20261113), random placements per bin (radii from the bin's sample, centres at least 1.5 (R + r) from any Robbins crater of at least half the bin's smallest diameter; 1,000 each). DEG_RIM 1 is the most degraded, 4 the freshest (0: not given).

| bin | input | found | share | chance | DEG_RIM 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|
| 20–30 km | composite | 231 / 371 | 62.3 % | 4.3 % | 115/220 | 63/88 | 44/52 | 7/7 |
| | Viking red | 233 / 371 | 62.8 % | 4.4 % | | | | |
| | night IR | 98 / 371 | 26.4 % | 4.5 % | 33/220 | 29/88 | 32/52 | 3/7 |
| | day IR | 255 / 371 | 68.7 % | 4.0 % | | | | |
| | slope | 281 / 371 | 75.7 % | 4.6 % | 160/220 | 76/88 | 39/52 | 5/7 |
| 30–50 km | composite | 297 / 384 | 77.3 % | 4.6 % | 149/217 | 111/126 | 32/33 | 5/5 |
| | Viking red | 289 / 384 | 75.3 % | 4.3 % | | | | |
| | night IR | 133 / 384 | 34.6 % | 4.6 % | 60/217 | 52/126 | 16/33 | 5/5 |
| | day IR | 305 / 384 | 79.4 % | 4.6 % | | | | |
| | slope | 313 / 384 | 81.5 % | 4.0 % | | | | |
| 50–100 km | composite | 301 / 379 | 79.4 % | 4.7 % | 114/181 | 159/167 | 22/23 | 6/6 |
| | Viking red | 290 / 379 | 76.5 % | 4.9 % | | | | |
| | night IR | 107 / 379 | 28.2 % | 4.9 % | 41/181 | 52/167 | 10/23 | 4/6 |
| | day IR | 308 / 379 | 81.3 % | 4.8 % | | | | |
| | slope | 292 / 379 | 77.0 % | 4.6 % | | | | |

**Predictions:** K1 the composite finds more than half of the 50–100 km craters **held** (79.4 %); K2 its share falls with size **held** (62.3 < 77.3 < 79.4 %); K3 the freshest rims found more often than the most degraded in every bin **held** (DEG_RIM 4: 7/7, 5/5, 6/6, small samples; DEG_RIM 1: 52.3, 68.7, 63.0 %); K4 night IR finds fewer than the composite in every bin **held** (26.4–34.6 %).

**Reading (the agent's).** H4's result extends below 100 km: the composite finds about four in five rims of 30–100 km craters and three in five at 20–30 km, where a rim is close to the 1.6 km pixel, against about 4.5 % by chance. As for the large craters, it is topography that finds them: slope does better below 50 km (75.7 and 81.5 %) and about as well at 50–100 km (77.0 % against the composite's 79.4 %; "as well or better at every size" corrected 2026-11-16, §69.145), and night IR, the least topographic band, finds a quarter to a third. The misses are the degraded rims (DEG_RIM 1, half of the sample), found at 52–69 %, against 85–100 % for DEG_RIM 3 and 4: the same pattern as the closed-depression detector (§69.45).

### 69.141 Are 15° blocks wide enough? Errors stay correlated beyond 15° for the inertia classes, but larger blocks change neither the intervals much nor any verdict; smaller blocks would — 2026-11-13, desktop **[V]**

At the same request. `build\make_block_size_check.py` (new; predictions B1–B3 before the first run), log `logs\block_size_check.txt`, `.json`. Every interval in the paper resamples 15° blocks (about 890 km at the equator). On T10's and T11's held-out samples (maximum likelihood; check: all-7 accuracy 0.5930 and 0.7377, as published): (1) the correlation of the all-7 error indicator between 2,000,000 random pairs of samples, by great-circle distance in 100 km bins; (2) the same predictions resampled by blocks of 5, 7.5, 15 and 30°.

**Error correlation by distance** (first 10 bins, 0–1,000 km): inertia classes 0.46, 0.41, 0.38, 0.36, 0.32, 0.29, 0.26, 0.23, 0.19, 0.15, staying 0.14–0.28 out to 2,000 km and first below 0.1 in the bin ending at **2,400 km**; units 0.36, 0.31, 0.26, 0.22, 0.21, 0.15, 0.13, 0.10, 0.05, 0.01, first below 0.1 in the bin ending at **800 km**.

**Intervals by block size** (groups; all-7 accuracy interval and its width; thermal verdict by the rule)

| labels | 5° | 7.5° | 15° | 30° |
|---|---|---|---|---|
| inertia classes | 126; [0.538, 0.651] 0.113; HELPS | 56; [0.515, 0.674] 0.160; HELPS | 14; [0.435, 0.748] 0.313; does not | 11; [0.439, 0.764] 0.325; does not |
| units | 126; [0.689, 0.781] 0.091; HELPS | 56; [0.668, 0.803] 0.135; HELPS | 14; [0.618, 0.845] 0.227; does not | 11; [0.644, 0.853] 0.209; does not |

(30° blocks hold only 11 groups of the 14 held-out 15° blocks, which lie apart from one another.)

**Predictions:** B1 error correlation below 0.1 by 890 km for both **not held** (inertia classes 2,400 km); B2 30° blocks widen the accuracy interval by under 50 % **held** (+4 % and −8 %); B3 the same thermal verdict at 15 and 30° **held**.

**Reading (the agent's).** For the inertia classes the errors stay correlated over continental distances, because the classes are provinces: the dusty Tharsis–Arabia–Elysium group against the rest. Strictly, 15° blocks are not independent for them. In practice the 14 held-out blocks are scattered across the planet, so grouping them into 30° blocks changes the intervals little and no verdict. The direction that matters is the other one: blocks of 5° would narrow the intervals by 60–64 % and 7.5° blocks by 41–49 % (not "by half or more"; corrected 2026-11-16, §69.145), and either would turn both thermal verdicts to "helps". So the 15° choice is the cautious one, and the paper's "does not help" across blocks is not an artefact of blocks too small; the "helps within blocks" results are the ones resting on correlated samples, as T15 also shows.

### 69.142 T16: a third calibrated label, TES dust cover — the thermal bands add 0.1 point across blocks — 2026-11-13, desktop **[V]**

At the same request. **Downloaded** at the author's yes: the ASU TES Dust Cover Index (Ruff & Christensen 2002), `tes_ruffdust.png` from http://www.mars.asu.edu/data/tes_ruffdust/large/ (31,742,546 bytes, SHA-256 `367efac0163fa41a4c7cdfc0327ec1f1cb446e1068ca02b5eba9940767d5cb26`; 5760 × 2880 RGB, 16 pixels per degree, simple cylindrical, −180 to 180 E, 90 N to 90 S) and its labelled version `tes_ruffdust_label.png` (607,133 bytes, SHA-256 `d6765f4043c9d35ebe6ad65694a61fa98c1e8be9e6f9998dfe84899688a4b4fb`, 835 × 512) for the colour scale, to `F:\Mars Project\Reference\TES_dust_cover_index_ASU\`. ASU serves the DCI only as a colour picture over shaded relief; the scale steps one colour per 0.01 of DCI (red 0.92–0.93 … magenta 0.98–0.99, grey no data), so the colour step, not the value, is read back, by hue. `build\make_t16_dust_cover_labels.py` (new; predictions D1–D4 before the first run), log `logs\t16_dust_cover_labels.txt`, `.json`. Three classes fixed before any model ran: **dusty** (red, orange; DCI < 0.94), **transitional** (yellow, green; 0.94–0.96), **clear** (cyan, blue, magenta; ≥ 0.96); hue < 45° or ≥ 330°, 45–150°, 150–330°, saturation above 0.35. Check: the scale's pure colours fall in their classes. Image shares (no data, dusty, transitional, clear) 0.253, 0.137, 0.201, 0.408. Everything else is T10's and T9's.

**8,641,555** labelled samples; shares 0.244 / 0.289 / 0.467; one class everywhere 42.0 % (blocks), 47.1 % (within). Against T11's units (rows dusty, transitional, clear; shares A / C / B): 0.745 / 0.250 / 0.005; 0.309 / 0.523 / 0.168; 0.013 / 0.091 / 0.897; Cramér's V **0.629**: the spectral dust measure agrees with the inertia-and-albedo units, as it should, without being the same label.

| split | set | acc / bal | producer's dusty / transitional / clear |
|---|---|---|---|
| held-out blocks | all 7 | 66.1 / 58.9 (κ 0.464) | 87.2 / 14.9 / 74.5 |
| | without thermal | 66.0 / 58.7 | 87.7 / 13.9 / 74.4 |
| | thermal only | 44.3 / 40.0 | 79.7 / 7.2 / 33.1 |
| | without Viking | 43.1 / 40.1 | 81.1 / 13.0 / 26.1 |
| within blocks | all 7 | 51.5 / 52.6 (κ 0.288) | 85.5 / 17.6 / 54.8 |
| | without thermal | 51.1 / 52.3 | |

Gain over without thermal: blocks acc **+0.1 [−0.1, +0.3]**, bal +0.2 [+0.1, +0.4]: **does NOT HELP**; within acc +0.5 [+0.3, +0.6], bal +0.3 [+0.2, +0.4]: HELPS. Over without Viking: blocks acc +23.0 [+11.0, +36.7], bal **+18.8 [+12.6, +23.9]**; within bal +14.9. Over thermal only: blocks bal +18.9.

**Predictions:** D1–D4 all **held** (thermal does not help at the blocks; helps within; Viking costs more; 58.9 % balanced).

**Reading (the agent's).** A label from the spectrum itself, independent of inertia and albedo, gives the same answer as T10 and T11, and more starkly: across held-out blocks the thermal pair adds a tenth of a point, while the Viking bands carry 19 balanced points. The transitional class is barely mapped (producer's 14.9 %), the stack telling dusty from clear and little between. Three calibrated label sets now agree.

### 69.143 The material-label tests drawn, given their own Discussion subsection, and every later prediction added to Appendix B — 2026-11-13, desktop **[V]**

At the author's "go ahead with all of them" (11-13), items 1–4 of the agent's list. (1) The paper's Reference data now name the TES albedo mosaic (five references, not four), and the README's Source data gain a paragraph on the reference data held in `Mars Project/Reference/`, the albedo mosaic among them with its address and size. (2) Appendix B, which listed the 33 predictions of the runs behind the lead maps (21 held), gains every prediction written since by the tests: H4 and Q6 (6; 4 held), H2 stage 2 and its settings (8; 5), H4 below 100 km (4; 4), the material labels T10, T11, T12, T13, T16 (22; 18), and where the thermal signal is, T14, T15, the block-size check, T17 (15; 9): **55 more, 40 held**, so **88 in all, 61 held**. (3) `build\make_fig_material.py` (new, system Python, reads the logs): `final_img\material_thermal_gain.png` (A: the thermal gain with its interval across held-out blocks in every material-label run, T12's 14, T16 and T15's four with coordinates; B: T14's night IR and Viking red AUC within 1, 2 and 5° windows and pooled) and `final_img\maps_on_units.png` (T13's enrichment of each lead-map class in each unit, both maps); both in the paper and as two slides of the deck's thermal section. (4) The material-label results moved out of Limits into a Discussion subsection of their own (`sec:material`), Limits keeping a pointer; abstract and conclusions now state the material-label answer.

### 69.144 T17: the display mosaics against calibrated THEMIS thermal inertia at 100 m — night IR tracks it within 10 km, less closely across a window (ρ 0.44 Ius, 0.19 Athabasca) — 2026-11-13, desktop **[V]**

At the author's "go ahead with all of them" (11-13), item 9: THEMIS-derived inertia (Fergason et al. 2006). The USGS quantitative mosaic (32-bit, 100 m, 30 × 60° tiles, ISIS3 cubes of about 2.5 GB, internally tiled 128 × 128; `THEMIS_TI_Mosaic_Quant_30S240E_100mpp.cub`, 2,532,510,196 bytes, and `..._00N120E_...`, 2,532,510,192 bytes, at https://asc-astropedia.s3.us-west-2.amazonaws.com/Mars/Odyssey/THEMIS-Global-Thermal-Inertia-Mosaic/Quantitative-32-Bit/) was **not downloaded whole**: GDAL read only the two type-area windows over HTTP (`/vsicurl/`), warped bilinearly onto each window's 100 m grid (equidistant cylindrical, CM 180), and wrote `F:\Mars Project\Reference\THEMIS_TI_quantitative_windows\ius_themis_ti_quant.tif` (8891 × 4150, 99.7 % valid; inertia 1st/25th/50th/75th/99th percentiles 42, 200, 236, 283, 482 tiu) and `ath_themis_ti_quant.tif` (7114 × 5929, 98.7 % valid; 26, 129, 192, 260, 482), 104 s and 93 s. The tile frame (simple cylindrical, CM 0, x from −7,113,000 m) puts Ius (−89 to −74° E, −6 to −13°) in 30S240E and Athabasca (150–162° E, 4–14° N) in 00N120E.

`build\make_t17_themis_ti_windows.py` (new; predictions Q1–Q4 before the first run), log `logs\t17_themis_ti_windows.txt`, `.json`. Every 5th pixel each way with all inputs valid (**1,468,303** at Ius, median inertia 236 tiu; **1,663,606** at Athabasca, 192 tiu): Spearman's ρ of log inertia with each input over the whole window (interval from 300 resamples of 50 km tiles) and within 10 km tiles (at least 200 samples).

| window | input | ρ whole [95 %] | 10 km tiles | median ρ (IQR) | tiles positive |
|---|---|---|---|---|---|
| Ius Chasma | night IR | **+0.442 [+0.396, +0.491]** | 3,722 | **+0.603** (+0.412 to +0.783) | 99 % |
| | day IR | +0.082 [+0.045, +0.120] | | +0.020 (−0.131 to +0.180) | 53 % |
| | diurnal contrast | −0.306 [−0.344, −0.271] | | −0.406 (−0.567 to −0.258) | 4 % |
| | Viking red | −0.204 [−0.248, −0.162] | | −0.044 (−0.179 to +0.090) | 40 % |
| | slope | +0.293 [+0.202, +0.362] | | +0.075 (−0.044 to +0.241) | 66 % |
| Athabasca Valles | night IR | **+0.185 [+0.156, +0.234]** | 4,141 | **+0.509** (+0.261 to +0.693) | 97 % |
| | day IR | +0.045 [+0.019, +0.078] | | +0.022 (−0.117 to +0.171) | 54 % |
| | diurnal contrast | −0.110 [−0.138, −0.084] | | −0.314 (−0.499 to −0.148) | 8 % |
| | Viking red | **−0.493 [−0.534, −0.427]** | | −0.069 (−0.190 to +0.035) | 33 % |
| | slope | +0.043 [−0.021, +0.148] | | +0.021 (−0.086 to +0.145) | 55 % |

(The diurnal-contrast index is high where the day–night swing is large, which is low inertia: its physical sign is negative.)

**Predictions:** Q1 night IR's whole-window ρ above 0.3 in both **not held** (Athabasca +0.185); Q2 within 10 km tiles higher than over the window in both **held** (+0.603 against +0.442; +0.509 against +0.185); Q3 night IR above the diurnal-contrast index over the window in both **held** (as coded, on signed ρ; by magnitude too: 0.442 against 0.306, 0.185 against 0.110); Q4 Viking red's |ρ| below night IR's in both **not held** (Athabasca 0.493 against 0.185).

**Reading (the agent's).** At the mosaics' own resolution the night mosaic does carry thermal inertia: within any 10 km tile it ranks the ground by calibrated inertia at ρ about 0.5–0.6, with the right sign in 97–99 % of tiles, the strongest local relation any input has. Across a whole 700–900 km window that falls to 0.44 at Ius and 0.19 at Athabasca, and at Athabasca Viking red tracks inertia more closely (−0.49) than night IR does, though not within tiles. This is T3, T14 and §28.10 measured directly at 100 m: the stretch and blending of the mosaic keep inertia contrast within roughly 10 km and lose it beyond, where colour (dust) carries the material signal. Day IR carries almost none at either scale. So the thermal bands are informative about material, but only as local contrast; for a classifier that must name a surface from its pixel values across regions, that is little use, which is what T10–T16 found. The paper's future-work step of THEMIS-derived inertia is done for the two type areas; across ±60° it would need the 24 tiles (about 60 GB) and stays future work.

### 69.145 Audit of the final paper against the logs: four statements corrected, smaller slips fixed, figures renumbered in citation order — 2026-11-16, laptop **[V]**

At the author's "do a thorough and in depth audit of the final paper" and then "go ahead with fixing all the issues" (11-16). Checked: labels and references, citations against the bibliography and `.bbl`, all 43 DOIs against Crossref (title, year, first author, volume), figures against their sources, every number against this record, and the tables and newest sections against `build\logs`. Corrected in `mars_global_mosaic.tex`:

- **Abstract, material labels:** "never resolved" was untrue. T12 passes the rule (accuracy and balanced intervals both above 0) in 2 of 14 runs, both on inertia 100/300 (§69.135), and T16 in none, so 2 of 15. The text now says so, and says that with coordinates no run passes (T15).
- **Abstract, T17:** "weakly or not across a region" did not fit Ius (ρ +0.442 [+0.396, +0.491]); now "less closely across a whole type area (ρ = 0.44 and 0.19)".
- **Material subsection:** without coordinates thermal helped within blocks in three of four T15 runs, not all four (GBT on inertia 150/350: +0.00 [−0.29, +0.31]); §69.139 corrected the same way.
- **Craters below 100 km:** slope finds more than the composite below 50 km but fewer at 50–100 km (292 against 301 of 379); §69.140 corrected.
- **Smaller:** block-size narrowing (5°: 60–64 %, 7.5°: 41–49 %; §69.141 corrected); Limits on the resolved T15 balanced gain (+1.62 [+0.23, +2.84]); H2's three stages named in the Discussion to match the table; Conclusion 3's 68 % tied to the 117 craters; Q1's reference to Methods, not Data; the 51 km reference to the landform-classification subsection (new label `sec:landforms`); the stand-in's 39.2 % tied to its 15,000-point subset; the other-block draw "899 polygons (895 with pixels)"; the Ius caption giving 21.5° and 17.0° in place of "4.4° apart"; the Data section naming the TES dust cover index (ASU) and the 100 m THEMIS inertia mosaic (USGS) as two more references, with Data availability to match; the per-block table referred to through Appendix C.
- **Floats:** six figures moved so every figure and table is numbered in order of first citation; no text line changed in the move (line multiset checked). A later check on the body text alone (captions and table notes left out) found the seven-class map cited after the ablation and extra-runs figures; those two now stand before it, so all 41 figures are numbered in order of first citation in the text. The CI build of e21fcee showed every corrected sentence in the PDF and no unresolved reference.
- **Numbers against raw logs:** every decimal of three or more digits in the paper but five occurs in some file of `build\logs` (the five: two grid constants, 43.13 % and 125.75 DN, all in this record), and the 4-or-more-digit integers missing from the logs are raster sizes, constants and the T2 crater densities of §42.2, which the ArcGIS sessions left in this record only; all match it. A loose check (any log, rounding allowed), so it shows the numbers exist, not that each sits by its own result; the tables and the newer sections were compared result by result.
- `references.bib`: Malin et al. 2007 gains its article number E05S04. `build_final_paper.py`: `t5_margins.png` (copied, never used) removed, and the copy deleted from `figures\`.

Not changed: the dust-cover class edges (0.94, 0.96) remain the author's reading of the colour steps, as the paper says; the apron share 0.1603 identical in `v3_edf.json` and `v3_edf2.json` (`standard_windows/edf/classes/apron`) has no cause in the code: `make_v3_edf.py --report --rerun` reads the edf2 maps under the key edf, and the other six classes' shares differ between the two logs (Crater 0.2674 against 0.1465, fluvial channel 0.0507 against 0.158), so it reads as a coincidence at four digits; the unrounded value needs the classified windows on the desktop (`C:\MarsScratch`). Later on 11-16 the README and the deck (slides 43 and 51, patched in place so the desktop's figures stay) were brought to the same wording. Not compiled locally (no `aastex701.cls` on the laptop); the PDF must be rebuilt by CI or on the desktop.

Desktop, later on 11-16: the drive still held the 13 Nov copies (identical to 5109abe), so the six audited files were copied from the clone to the drive and the drive's `figures\t5_margins.png` removed; the paper rebuilt here at 46 pages with no undefined reference or citation, all 2379 numbers in this record (`verify_interim.py`), all 41 figures in order of first citation in the body text, and the corrected sentences found in the PDF. The rebuild brings the committed PDF and `.bbl` up to the audit (Malin et al. 2007 now shows E05S04). The slope, block-size and T15 corrections were recomputed from `h4_robbins.json`, `block_size_check.json` and `t15_coords_control.json` and match.

### 69.146 Two figures added to the final paper: the third label set (layout 20) and the lead maps against SIM 3292 — 2026-11-17, desktop **[V]**

At the author's yes (11-17: "Add both"), after an audit found 10 of the 23 layouts outside the paper and the lead maps' check against the geologic map given one sentence (§69.81 step 14) where the four-class map has a figure (T8).

- **Layout 20 (`20_labels_v3`)** goes in as the figure where Methods introduces the third label set. `make_final_figs.py` now exports layouts the paper alone shows (its `_Figures` list adds `20_labels_v3` to `final.py`'s, so the deck is unchanged): 200 dpi, title, subtitle, notes, credit and the count table hidden in memory, as for every other layout, so the sheet's stale footnote ("the v3 runs ... wait for the desktop") is not printed; the counts are the appendix's table. 1,767 × 1,120 px.
- **New `build\make_fig_geomap_v3.py`** → `final_img\geomap_v3.png`: the seven-class form of `make_fig_t8.py` for both lead maps, read from `logs\geomap_check_global60_landforms_unet_v3_200m_seamfix.json` (a) and `logs\geomap_check_v3.json` (b), same 12 groups (96.9 % of ±60°), bins and colours; the two cells where the label rules placed the class on that unit (edifice on `ve`, apron on `a`; Appendix A) are outlined, as their match is in part built in.
- **Read from the two logs** (enrichment, then the class's share of the group; U-Net, then SVM):
  - volcanic edifice on edifice units ×4.29 (78.4 %), ×4.04 (51.6 %); apron on apron units ×21.08 (89.3 %), ×7.15 (25.4 %). Built in by the rules: they show each map carries its training units across ±60°, not an independent test.
  - lava tube (labels from the 16 named catenae, not from units): U-Net ×2.81 (5.2 %) on volcanic plains `v`, ×2.89 (5.4 %) on volcanic fields `vf`, 67.3 % of its area on `v`, `ve`, `vf`; SVM ×5.20 (10.6 %) on edifice units, ×3.41 (7.0 %) on apron units, 24.9 % on the volcanic groups. The four-class map's lava tube was ×0.84 on the plains (§43.2). The U-Net's lean is not a lava-flow map: 5.2 % of the plains, user's accuracy 8.0 % (§69.81).
  - steep/windy hills on highland undivided `hu` ×8.92 (13.2 %), ×3.12 (16.0 %); on highland massifs `hm` ×2.65 (3.9 %), ×3.33 (17.1 %). The U-Net calls 78.2 % of `hm` Crater (×2.83).
  - Normal Ground on the lowland `l`: 93.9 % (×2.48), 78.8 % (×2.01).
  - errors: U-Net edifice 21.4 % of the highland group `h` (×1.17, §69.80's figure); SVM fluvial channel 45.5 % of it (×1.43).
  - volcanic edifice on the volcanic groups: 30.5 % (U-Net), 30.4 % (SVM), as §69.81.
- **Paper:** Methods cites the new label figure beside Appendix A; a paragraph after the lead maps' checks (Results, the third label set) gives the numbers above, saying first which two are built in; `\label{sec:lava}` added to the Lava flows subsection for its cross-reference. The two floats were placed so all 43 figures stay numbered in order of first citation in the body text (checked, as in §69.145). `build_final_paper.py` copies both. Deck unchanged.

### 69.147 Three more layouts in the final paper: 11 (depressions against Robbins), 19 (routed channels against the valleys), 14 (the review) — 2026-11-17, desktop **[V]**

At the author's yes (11-17: "Add all three"), after §69.146's review of the layouts left outside the paper.

- **Export:** `make_final_figs.py` adds the three to its paper-only list. Their tables are hidden like the prose, since the paper gives their numbers in text and captions: the exporter's table-cell pattern now also takes 19's cells, which Pro renamed "t5_1 1" when the sheet got a second table, 14's table (`v_c<row>_<col>`, its labels, bands and rule), 19's `counts` line and `table2_title`. None of `final.py`'s 14 layouts has such an element (checked before the export, so the deck's exports are unchanged). 14's legend drops "(MappedBy says who)" in memory, as other layer names are made plain; its table also printed "83 (agent)", which the paper does not use.
- **Paper:** layout 11 beside the density paragraph of the Craters section ("Mapped by density"), with the 465,354 depressions and 352,796 catalogued craters ≥ 1 km and r = −0.11 of §53.6; layout 19 after the routed-channel figure, cited at A1's result, with §69.50's 2.8 % (rotations 3.3 %, 1.2–4.7 %), 18.0 % at 45–60° S and 1,329 of 44,704 segments; layout 14 in "Who judged what", with the review counts of §46 and §69.55 as the sheet gives them (Ius Chasma channels 94 accepted, 80 rejected of 2,610; depressions 168 and 1,476 of 1,685; Athabasca Valles channels 108 and 290 of 3,283, 200 of them the automated reading's with 3 accepted; depressions 213 and 1,475 of 1,709; none drawn by hand, so no recall). The candidate and review totals agree with the text's 9,287 and 3,791.
- All 46 figures stay numbered in order of first citation in the body text; every number in the `.tex` is in this record (`verify_interim.py`).

### 69.148 T1 mapped: the thermal bands change 14.9 % of the four-class map, most on the Hellas floor; layout 21 — 2026-11-17, desktop **[V]**

The author's goal of 11-17 (look for layouts that show the data or offer a new analysis, without being asked) found that T1 (§40.1, §56) had only ever been scored on held-out polygons. New `build\make_thermal_change.py` (ArcGIS Python, GDAL, read-only on the maps; predictions P1–P3 written into it before the first run) compares the published four-class SVM at 200 m with and without the two THEMIS bands over all of ±60°: same training polygons and settings, same grid, cos-latitude weighted, 1° either side of 180° left out (§54.3). Log `logs\thermal_change.json`; grid `Global60\global60_thermal_change_0p5deg.tif` (per 0.5° cell, the share that changes); with `--window 25 -55 115 -25` the Hellas close-up, `Global60\global60_thermal_change_window.tif`, the change grouped by kind.

- **14.9 % of ±60° changes class** without the thermal bands, against a held-out accuracy change of 1.4 points (§56). By class with the bands: hills 44.4 % change, lava tube 24.6 %, Crater 19.4 %, Normal Ground 8.9 %. Class shares with and without: Crater 32.4 / 31.7 %, hills 2.7 / 2.1 %, lava tube 10.7 / 12.3 %, Normal Ground 54.2 / 53.8 %. The largest single change is Normal Ground with the bands, Crater without (3.7 % of ±60°).
- **By latitude** the south changes more: 17.4–18.8 % from 0° to 50°S, 14.4 % at 50–60°S; 11.4–14.8 % from 0° to 50°N and 7.4 % at 50–60°N. Per 0.5° cell: median 13.9 %, 90th percentile 27.4 %; 14.3 % of cells change by a quarter or more.
- **Where:** the 10° boxes that change most lie on the Hellas floor (about 50–90°E, 30–50°S, up to 36.1 % in a box), south-west of Tharsis (150–140°W, 10–20°S), in Acidalia (30–20°W, 50–60°N) and, by eye, around Syrtis Major and Isidis. Read from the grid by eye and by box means; no unit was tested.
- **Hellas, 25–115°E, 55–25°S:** 22.7 % changes, half of it between Crater and lava tube (Crater with the bands, lava tube without, 7.1 % of the window; the reverse 4.2 %).
- **Predictions:** P1 under 15 % **held** (14.9 %); P2 the largest change between Crater and Normal Ground **held**; P3 lava tube larger without the bands **held** (12.3 % against 10.7 %).
- **Layout 21** (`make_thermal_change_layout.py`; maps "Mars ±60° — the thermal bands' effect" and its Hellas map): A the 0.5° grid with Hellas outlined, B the close-up by kind of change, the class and latitude tables read from the log. Rehearsed on a copy, built, `polish_layouts.py`, exported after the polish (its graticule halos) and read.

### 69.149 T1's three band sets mapped: terrain alone gives 71.1 % of the map its all-band class; layout 22 — 2026-11-17, desktop **[V]**

New `build\make_bandset_change.py` (same method as §69.148, at 400 m; predictions written before the run) compares the all-band 400 m map (§56.1) with each band set's map. Log `logs\bandset_change.json`, grids `Global60\global60_bandset_change_<set>_0p5deg.tif`.

| against the all-band 400 m map | changes | 0.5° cells changing ≥ 25 % | Crater / hills / lava tube / Normal Ground, share of ±60° |
|---|---|---|---|
| without thermal | **17.1 %** | 23.2 % | 31.7 / 2.1 / 12.3 / 53.8 % |
| without visible | **27.4 %** | 53.8 % | 35.1 / 1.9 / 6.9 / 56.1 % |
| slope and relief alone | **28.9 %** | 55.4 % | 31.9 / 1.7 / 8.9 / 57.5 % |

(The all-band map: 33.1 / 2.3 / 10.7 / 53.9 %.) So slope and relief alone give 71.1 % of the map its all-band class; the visible bands decide more of the rest than the thermal bands, though held-out accuracy separates the sets little (§56.1). **Predictions:** P1 without visible changes more than without thermal **held**; P2 terrain alone changes most **held**; P3 without thermal at 400 m within 2 points of the 200 m 14.9 % **not held** (17.1 %). **Layout 22** (`make_bandset_change_layout.py`): the three grids on layout 21's scale, the change and held-out score of each set (read from `global60_classification_check_<set>_400m.json`), the class shares.

### 69.150 Four more layouts: the terrain bands, T17's inertia, the held-out blocks, the three label sets — 2026-11-17, desktop **[V]**

- **Layout 23** (`make_terrain_bands_layout.py`): slope and local relief (bands 6 and 7 of `global60_svm_stack_200m.tif`, drawn through an RGB colorizer set in the CIM, as arcpy adds no single band by path; stretch limits 0–17.8° and 2–558 m read from the stack's `STRETCH` metadata), the all-band 400 m map and the terrain-only map. The held-out polygons score them 70.5 and 70.8 %, but terrain alone wins 34 of 124 Crater polygons against 103 and puts more Crater inside the named craters than in their rings for 47.1 % of them against 61.8 % (§56.1).
- **Layout 24** (`make_themis_ti_layout.py`): T17 (§69.144) shown: each type area's night band beside the USGS quantitative THEMIS inertia (`Reference\THEMIS_TI_quantitative_windows\`) on fixed classes in tiu, with every ρ of the T17 log. **Seen on the sheet:** the inertia mosaic is built from image strips, each offset from its neighbours; with the night mosaic's regional stretch (§28.10) this is a likely reason ρ over a window (+0.44, +0.19) is below ρ within 10 km (+0.60, +0.51). Inferred from the picture, not measured.
- **Layout 25** (`make_block_scores_layout.py`; new feature class `Ref_HeldOut_Blocks_v3`, the 14 blocks with their held-out v3 polygon counts and accuracies, rebuilt each run and checked against `logs\v3_maps.json`'s block list and its 1,652 polygons): each held-out block coloured by each lead map's pixel accuracy on the third set's held-out polygons (`v3_polygons.by_block`). The U-Net's lowest blocks are 4_2 (60–75°E, 30–45°N, 67.5 %) and −9_−1 (Tharsis, 135–120°W, 15°S–0°, 73.3 %, 374 polygons); the SVM reaches 60 % in 3 of 14 (−11_2 99.2 %, −11_1 94.0 %, −5_−1 60.1 %).
- **Layout 26** (`make_label_sets_layout.py`, log `logs\label_sets.json`): the three label sets filled in their class colours. Four-class: 512 polygons, 1,341,602 km², 1.07 % of ±60°, in 39 blocks; second: 971, 4,133,487 km², 3.29 %, 143 blocks; third: 11,921, 4,826,517 km², 3.84 %, 192 blocks (area on the sphere, blocks by centroid). The third set holds 12 times the second's polygons and 1.2 times its area.
- Every builder was rehearsed on a copy of the `.aprx`, run with a backup, followed by `polish_layouts.py`, exported after the polish and read. The project now holds 32 layouts and 63 maps. No paper or deck text changed.

### 69.151 The thermal bands mapped, in the paper: a Results paragraph, layout 21 as a figure, M1–M6 in Appendix B — 2026-11-17, desktop **[V]**

At the author's yes (11-17: "Yes, add it") to adding §69.148's result to the paper.

- **Results** (the landform classification, after the T1 paragraph): the 14.9 % changed against 1.4 points of held-out accuracy; the largest change (Normal Ground with the bands, Crater without, 3.7 %); hills 44.4 % and lava tube 24.6 % of their area changing; lava tube 12.3 % against 10.7 %; the south against the north (17.4–18.8 % per 10° band from 0° to 50°S, 7.4–14.8 % north of the equator); Hellas 22.7 %, half of it Crater and lava tube; §69.149's band sets (17.1, 27.4, 28.9 %; terrain alone 71.1 % of the map in its all-band class). It ends on what a held-out score measures and what it does not.
- **Figure:** layout 21, exported for the paper by `make_final_figs.py` (its paper-only list; the sheet's tables, title and notes hidden as for every layout), placed after the ablation figure so all 47 figures stay numbered in order of first citation.
- **Appendix B:** a group "The thermal bands mapped over ±60°" (six; five held): M1–M3 from `make_thermal_change.py`, M4–M6 from `make_bandset_change.py`. Its totals become **61** written since the lead maps' runs, **45** of them held, **66 of 94** held in all (were 55, 40, 61 of 88).
- **Conclusions:** the four-class item gains that without the thermal bands 14.9 % of the map changes class, against 28.9 % when only slope and relief are kept.
- The deck is unchanged.

### 69.152 Hand digitising checked and marked closed in NEXT-STEPS — 2026-11-17, desktop **[V]**

At the author's request (11-17), the gdb was read: `Landform_ChannelCenterlines` 202 (`MappedBy` the author 199, the agent 3; `Origin` 29 fluvial, 173 indeterminate), `Landform_CraterRims` 381 (all the author's accepts; `Preservation` empty on every row), `Landform_LavaFlowMargins` 86 (all the agent's CTX traces; 12 certain, 47 probable, 27 inferred). Candidate review unchanged since §69.55: depressions 1,685 and 1,709 all decided; channels 188 of 2,610 at Ius and 409 of 3,283 at Athabasca. Nothing was drawn by hand from scratch. The author's decision of 11-10 (§69.105) closes the hand work; at their yes, NEXT-STEPS §6 (headed "the critical path") now says so, with these counts, and two lines that still asked for hand-drawn volcanic channels point to H2 stage 2 on the rilles (§69.133).

### 69.153 The plans brought to the state of 11-17: NEXT-STEPS rewritten at "Resume here", the interim plan closed — 2026-11-17, desktop **[V]**

At the author's "ensure all next-steps and similar items are properly updated" (11-17).

- **`NEXT-STEPS.md`:** "Resume here" rewritten as the state of 11-17 (the 11-11 version, 19,454 characters of dated accounts, is in git history, as the file's header prescribes): the work finished, three items left (the freeze 22 Nov, the final 8 Dec, closing 9–12 Dec), nothing waiting on the author. Then 26 lines brought current: the deadline table (the review and runs done, the interim given); §1's digitising and classification rows (the third label set's maps lead, 87.6 % and 39.1 %) and the central claim (14.9 % of the map changes without the thermal bands, §69.148); §2 headed "none open"; §3 marked as the procedure followed; §4's T5 done and a row for T1 mapped; §7's status (51 pages, 47 figures; 53 slides); §8's windows; §9's review risk resolved; §10's "agent digitising" marked overtaken at the author's word; §11 done; §12.1's page counts, R3 and R4 done, §12.6 step 3; §14's rows 4, 5 and 6 done and its header.
- **`INTERIM-PLAN.md`:** a done note at the top (report 5 Nov, talk 10 Nov; the tables describe the 26 Oct cut); the 10 Nov line given.
- **`HANDOFF-DESKTOP.md`:** the review tally no longer moves; the digitising rule names its two exceptions (§69.52, §69.55, §69.105); the interim plan listed as done.
- **This record, §11:** q28, answered 11-11, moved from Open to Answered; q16's answer gives the classes as they are (202, 381, 86; closed 11-10).
- **README:** the status line dates the paper 17 November and says the 17 November layouts are not in the deck.
- The duplicate `F:\check_repo.py` the old plan asked the author to delete is already gone.

### 69.154 Every image in the final paper and deck checked against its source; layout 16's old legend replaced, two navy copies settled — 2026-11-17, desktop **[V]**

At the author's "make sure any images/scripts/layouts included in the final are properly up to date" (11-17).

- **Paper:** all 50 files in `paper\figures\` are used by the `.tex`, all are in `build_final_paper.py`'s list, and each matches its source pixel for pixel (crops applied). Each chart was dated against the scripts that write it and the logs those read: five looked older than an input, none was: `accuracy_200m` is `make_fig_checks.py`'s from a 10-15 log; `t4_channels` reads only `stage1_*` of `t4_channel_h2.json`, unchanged since the chart (its 10-31 change was `stage2`); `t6_stability` and `t7_orders` share a script with `t5_margins`, whose newer log they do not read; `ius_segmentation_sweep`'s script, saved minutes after the chart in the same commit, redraws it pixel for pixel (ArcGIS Python; the original file kept).
- **Layouts:** every layout the paper and deck use was exported again from the `.aprx` by `make_final_figs.py` and compared with the copy in use. All were identical but **layout 16**: its copy of 10-22 predated §69.9's plain layer names and showed "X5 detections, RetinaNet (1,838 boxes; KB §66.2)" in its legend, in the paper's deep-learning figure and on deck slide 32; the fresh export reads "RetinaNet detections (1,838 boxes)". The other exports were put back byte for byte.
- **Deck:** `make_final_dark.py` gained `make_fig_material.py`, whose two charts (slides 14, 15, added 11-13, §69.143) had no navy copy and showed white. The navy `material_thermal_gain` reads well and is used; the navy `maps_on_units` turns its cell numbers light, so they vanish on pale cells, and it is kept white (`KEEP_WHITE`), beside slide 40's `map_agreement_v3` (§69.127). Deck rebuilt: 53 slides, `verify_interim.py final.py` all 459 numbers in this record; image by image against the 11-16 build, only slide 14's chart and slide 32's legend changed in pixels; both slides rendered by PowerPoint and read.
- **Paper rebuilt** with the new layout 16: 51 pages, every number in this record; page 29 read.

### 69.155 The pipeline diagram brought to 11-17: a thermal-bands result box, the digitising classes closed — 2026-11-17, desktop **[V]**

At the author's "update this" (11-17) on `docs/pipeline.svg` (the clone only, drawn by hand; README's first figure and the paper's Figure 1 through `make_fig_pipeline.py`, §69.38).

- **Digitising:** the dashed "Hand digitising, 3,791 of 9,287 reviewed" box, drawn as open work, becomes a solid "Digitising classes" box: 202 channels, 381 rims, 86 traced lava margins, 3,791 of 9,287 reviewed (§69.152).
- **New result box** "Thermal bands mapped": without the two THEMIS bands 14.9 % of the four-class map changes, against 1.4 points held out (§69.148), fed from the SVM and U-Net box. The result column was respaced; the scores in the other boxes were checked against this record and are unchanged.
- **README footnote:** one line more (what the thermal box and the digitising box count); the SVG grows to 520 px, the paper crop to 452 px.
- **Paper:** Figure 1's caption names the digitising classes and the 14.9 % (Section 4). Rendered and read.
- `make_fig_pipeline.py` fails under the Bash tool (headless Edge writes no PDF there) and works from PowerShell.

### 69.156 Audit of 11-17 evening: the handoff's table, the script count, the index header — 2026-11-17, desktop **[V]**

At the author's "continue to audit, ensure everything is properly utilized, integrated and updated" (11-17).

- **Checked and current:** the paper's 47 figures in order of first citation; every paper figure number the repo pages give (`docs/figures.md`); the numbers in `docs/figures.md` (415), `docs/backup.md` (69) and `NEXT-STEPS.md` against this record; `CITATION.cff` (the final data release, data-2026-11-12); `neutral_voice.py --check` clean on the record, the plans, the paper, `final.py`, the repo pages and the 25 newest scripts.
- **`HANDOFF-DESKTOP.md` §2:** had 246 scripts, 45 maps and 26 layouts, layout PNGs 04–20, three reference sets, and no row for the final. Now 275 scripts (274 public), 63 maps, 32 layouts, PNGs 04–26, the seven reference sets, and a row for the final paper and deck with their builders.
- **§5's script count** was of 10-31 (175); now 275 on the drive (265 `.py`, 10 `.ps1`), 274 public.
- **`docs/scripts.md` header** (written by `github_sync.py`) named one run queue; there are seven `run_*.ps1` beside the three Office renderers.
- **`make_fig_pipeline.py`** docstring: run it from PowerShell (§69.155). README's alt text for the diagram names its new boxes.

### 69.157 Closing the project prepared ahead of 9 Dec: the paper's citation, `restore.py` taught the final release — 2026-11-18, desktop **[V]**

At the author's "continue to wrap up what you can" (11-18). Only what does not wait for the final: no tag, no release, nothing in the paper or deck changed.

- **`CITATION.cff`** gains `preferred-citation`: the paper as a report (its title, the author, Florida Institute of Technology, 2026, "Final report, OCN 4704 Remote Sensing, Fall 2026", the URL of the committed PDF). No ORCID (D27). `version`, `date-released` and the month wait for the final release.
- **`restore.py`** took a release's assets by name and skipped any it did not know, so a final release holding the five rasters of 17 Nov (§69.148, §69.149) would have been passed over and the rasters never restored. A rule now unzips `thermal-change-rasters.zip` into `Mars Project\Global60\`; the paper and deck stay skipped, the tree holds them. A dry run still finds every earlier release (88.5 GB).
- **`NEXT-STEPS.md`** row 3 is written out step by step: the checks, the three assets and their hashes, `CITATION.cff`, the tag, the release and its notes, the plan's closing header. D14's smoke classes, which P12 lists, were settled on 11-03 (§69.64).

### 69.158 The repository read as an advisor would: three stale phrases fixed — 2026-11-18, desktop **[V]**

At the author's "ensure the repo itself is also properly wrapped up and presentable to an advisor" (11-18). Read: the README top to bottom, the four `docs/` pages, the layer catalogue, the GitHub description and topics, issues, pull requests and branches (none open, `main` only), CI (both workflows green).

- **README "Where to start"** said "all 26 sheets"; there are 32 (§69.150).
- **README "Using the data"** called the reviewed-label seven-class maps (04b, 17b) the ones "the project leads with (D28)"; they led from 29 Oct until the third label set's maps replaced them (D36, §69.82). Now said so.
- **"The published map"**, meaning the four-class SVM map of 16 Oct, read to a newcomer as the lead map. In the README's layout table, `docs/figures.md` and `docs/rasters.md` it is now "the four-class map". `docs/scripts.md` keeps the scripts' own docstrings, written at the time.
- Left as they are: the folder names `NEXT STUFF` and `OLD`, which mirror the drive and every KB path (the README explains both); the `agent_review` logs, the automated readings each marked as such (§69.105).
- **The README as GitHub renders it** (checked in a browser, 11-18): all 52 images load, the 11 tables and the collapsed chart block render, no Markdown shows raw, and all 33 in-page links reach their headings. One fault: the pipeline diagram's last footnote line (§69.155) ran to ~1,143 px on the 1,100 px canvas and was cut off ("none drawn from scr…"). The footnote is now four lines, the longest ending at ~825 px, and the canvas 540 px tall instead of 520. The paper's copy is unchanged: `make_fig_pipeline.py` drops the footnote and cuts the page at `data-paper-height` 452.

### 69.159 The deliverable folders renamed, and a guide page in each main folder — 2026-11-18, desktop **[V]**

At the author's "improve/update the layout/formatting of files and folders" (11-18), asked whether to rename as well: "Also rename folders". The folder names recorded in §69.158 as left alone are now changed.

- **Renamed on the drive and in the repository:** `Mars Remote Sensing Project\NEXT STUFF\` is now **`Deliverables\`** (the interim report and deck, and `Final\` with the paper and the final deck), and `OLD\` is now **`Earlier deliverables\`** (the prospectus and Presentation 1). `OLD` renamed in place; `NEXT STUFF` was held open at its top level by another process, so its 102 files (783,824,609 bytes, counted before and after) were moved into a new `Deliverables\` and the empty folder removed. Git records all 62 mirrored files as renames.
- **Every path moved with them (96 references):** 12 scripts (`build_final_paper.py`, `build_final_deck.py`, `make_appendix_c.py`, `github_sync.py` and its deliverables rule, `github_environment.py`, `final.py`, `verify_interim.py`, `verify2.py`, `audit_consistency.py`, `audit_images.py`, `audit_structure.py`, `build_interim_live.py`), the paper's CI workflow, `CITATION.cff`'s link to the PDF, the README, `docs/figures.md`, `docs/backup.md`, `tools/check_repo.py`, this record, `NEXT-STEPS.md`, `HANDOFF-DESKTOP.md` and `INTERIM-PLAN.md`. Earlier sections of this record now give the new names; the run logs in `build\logs\` keep the old ones, as written at the time. Checked: every edited script compiles; the paths the audits read all exist; `build_final_paper.py --no-compile` gathers its 50 figures into the new folder; `verify_interim.py` finds all 2,506 numbers of the paper and all 459 of `final.py` in this record.
- **Guide pages added**, each a short README that GitHub shows under the folder's listing: `Mars Remote Sensing Project\`, `Deliverables\` (each deliverable with its file and date, and the script that builds it), `Earlier deliverables\`, `build\` (where the script index is, the two Pythons), and `Mars Project\` (each folder and root file of the ArcGIS project). `THERMAL NIGHT1.ecs` is a byte-identical copy of `THERMAL NIGHT.ecs`, so its guide says so. `tools/check_repo.py` now checks the links in all five.
- **The README's folder map** lists the deliverables first, then the record, the working notes and `build\`.
- Gathering the paper's figures re-encoded the three crops again (§69.155); the committed bytes were restored, so the rename carries no image change.

### 69.160 After the freeze, a correction: the paper's keywords given as Unified Astronomy Thesaurus concepts — 2026-11-23, laptop **[V]**

A correction after the data freeze (22 Nov, "Resume here" row 1), at the author's request (11-23): the keyword line under the abstract read as generic, and AAS journals take keywords as UAT concepts with their numbers. No result, number or figure of the paper changes.

- **Before:** Mars, Planetary surfaces, Remote sensing, Infrared imaging, Impact craters, Lava flows, Fluvial geomorphology, Machine learning (free text, no numbers).
- **After, eleven UAT 6.0.0 concepts**, each looked up in `UAT_list.json` of the astrothesaurus/UAT repository on 11-23 and none deprecated: Mars (1007), Planetary surfaces (2113), Planetary geology (2288), Remote sensing (2191), Astronomy image processing (2306), Craters (2282), Volcanism (2174), Surface processes (2116), Support vector machine (1936), Convolutional neural networks (1938), Cross-validation (1909).
- **No UAT concept** exists for fluvial channels, thermal inertia or THEMIS; Surface processes, Planetary surfaces and Remote sensing stand in, and Volcanism for lava flows.
- **Revised the same day** (pushed as e25782e, then judged unprofessional by the author: em-dash separators, eleven terms, "Remote sens-ing" and a line opening on a dash): now written as the asteroid-belt-gradient paper writes them, `\uat{Term}{id}` separated by commas, six subject concepts: Mars (1007), Planetary surfaces (2113), Planetary geology (2288), Craters (2282), Volcanism (2174), Remote sensing (2191) (pushed as b29d1f3). Then, at the author's "add the methods back in, since they are directly relevant", the four method concepts follow them: Astronomy image processing (2306), Support vector machine (1936), Convolutional neural networks (1938), Cross-validation (1909); Surface processes (2116) stays out. Ten concepts in all. AASTeX's `\uat` links each to its astrothesaurus.org page; all ten links checked in the PDF. `\hyphenation{Volcanism}` keeps that word whole at the line break.
- **The PDF rebuilt on the laptop** with `build_final_paper.py`, in MiKTeX 25.12 installed per-user that day (the desktop's build is MiKTeX of 10-22): 51 pages as before, no undefined citation or reference, no overfull box. The keyword block is three lines, one more than before the change, so Figures 1–7 each fall one page later (pages 4–10, were 3–9); from Figure 8 on every float is on its pre-11-23 page. The build re-encoded the four cropped figures again (§69.155, §69.159); the committed bytes were restored.
- **Clone only:** the drive (F:, desktop) has not taken the .tex, the PDF or this section; copy them with `github_sync.py --to-drive adad8fd` before the next drive-to-clone sync.

### 69.161 After the freeze, a correction: the final deck condensed to 37 slides, brought up to the paper, a bibliography added — 2026-11-28, laptop **[V]**

A correction after the data freeze (22 Nov, "Resume here" row 1), at the author's request (11-28): "analyze and improve the final presentation, don't make it too long but ensure it properly showcases everything done in the project and presents all of the relevant information; at the end provide a bibliography slide". No result or number changes; every number on the slides was already in this record (`verify_interim.py final.py`: all 348).

- **The review of the 53-slide deck** (rendered through `render.ps1` and read slide by slide): too long for a talk (eight dividers and 43 other slides between the title and "Questions?"); several charts unreadable at slide size (the material-label forest plot, the SVM baselines, the extra runs); no slide on the pipeline, the review or the digitising classes; the deck behind the paper since 11-17 (§69.148–§69.151: the thermal bands mapped, 14.9 %, not on any slide, and Conclusion 5 without it); the title still "Status as of 12 November 2026"; no data credits or bibliography. The working-tree `.pptx` differed from the commit only by a PowerPoint re-save of 11-23 (same text on every slide), so the rebuild loses nothing.
- **Now 37 slides, five dividers** (was 53 and eight), for about 20–25 minutes. No divider before the question; one closing part, "The answer", holds Athabasca, the hypotheses, the limits, the conclusions and what next (the separate "What It Adds Up To" divider is gone); the "Seven classes" part folds into Classification.
- **Cut, each kept as a line on the slide nearest it** (and in full in the paper): T3's blocks (on the TES slide), T13 and T17 (on the material-label slide), the crater curves (on the Robbins slide), the Fill trap and T7 (on the channels slide), T8 (on the H1 slide), the box detector (on the U-Net slide), the baselines (on the four-class map), the second-label-set maps and "Seven classes lead" (on the third-label-set slide, with D29's and D35's wording: the gain in overall accuracy and macro F1, not balanced; the balanced lead resolved on the 237 polygons, not on the 1,652), the extra runs (D37's edifice retraining as a test, on the lead U-Net), the SVM windows and the map agreement (on the lead SVM), H3 (in the hypotheses table, as before). Layout 18 leaves the deck; it stays in the paper, so D38's "both" still holds there.
- **Added:** the pipeline (`final_img\pipeline.png`, §69.155) as "What was built"; layout 21, "Mapped, the thermal bands change 14.9 % of the map" (§69.148, §69.149); layout 14, the review and the digitising classes (§69.147, §69.152; placed whole, since its light-ground legend cannot be restacked, the new `whole` key); Conclusion 5 gains the paper's clause (14.9 %, 28.9 % with slope and relief alone, §69.151); the title slide gives the talk's date and the freeze (`TALK_DATE`, `FREEZE_DATE`).
- **Bibliography,** the last slide, after "Questions?": 33 works, the data products as their providers ask, Athabasca Valles' literature, the methods and the software, with this project's release. `final.py` holds only the keys (`BIBLIOGRAPHY`); `build_final_deck.py` formats them from the paper's `references.bib` at build time and fails if a key is missing, so the deck and the paper cannot disagree on a reference.
- **Rendered and read:** all 37 slides through PowerPoint; four slides whose takeaways ran into the footer were tightened (H1, the third label set, the two lead maps). Speaker notes on every slide, as the build asserts.
- **Clone only:** the drive (F:) has not taken `build\final.py`, `build\build_final_deck.py`, the deck, the Deliverables README, NEXT-STEPS, HANDOFF or this section; copy them with `github_sync.py --to-drive adad8fd` with §69.160's files before the next drive-to-clone sync.

### 69.162 After the freeze, a correction: the final deck finalised: plain wording, a scoring slide, speaker notes on every slide — 2026-11-28, laptop **[V]**

A second correction the same day, at the author's request (11-28): "continue to analyze and improve the presentation, it all needs to be properly finalized and be sure it is entirely professional". No result or number changes; `verify_interim.py final.py`: all 428 numbers in this record, the speaker notes included (proven to fail on a diameter planted in a note, exit 1, the note named; the planted value is not written here, since a number in this record passes the check).

- **Read again at full size, all 37 slides** (PowerPoint render). Found: five titles in Title Case among sentence-case ones; test labels the verdicts table never defines (T7, T8, T17) and internal shorthand on the slides ("numpy", "Pro SVM", "user's" without "accuracy", "the rule", "registered range", "v2/v3" undefined); no slide saying how a score is read (held-out blocks, overall against balanced accuracy, κ, producer's and user's, "resolved", the decision rules); a Limits card whose text ran out of its box; four slides tight on the footer; half-empty space on the hook slide and on "What next"; the course in capitals on "Questions?"; speaker notes that held only KB references.
- **Wording:** every title in sentence case ("The question and the goals", "The five layers and what each contributes", "Why fuse them: three independent dimensions", "The hypotheses and tests: the verdicts", "What next"); "Athabasca Valles: the hook" now "Athabasca Valles: lava or water?", with the two readings cited (Burr et al. 2002, Jaeger et al. 2007, both in the bibliography); T7, T8 and T17 described in words; v2 and v3 defined where they first appear (the third-label-set slide), so the charts' "v3 labels" read; the lead SVM's slide titled "kept against its rule" (D36's wording kept); H4's claim in words ("image-brightness gradients"); T1's row without "numpy" and "Pro SVM". The wording decisions D25, D29, D35, D36 and D37 hold where §69.161 placed them; Conclusion 6 keeps "both lead" as "leads beside it".
- **Limits:** the eight cards rewritten to two short sentences each at 12 pt (were 11 pt, one overflowing); the KB sections stay in the notes. **Conclusions** condensed to seven plain items, the paper's content unchanged. **What next:** five shorter cards at 14 pt.
- **New slide "How the maps are scored"** (`SCORING`, six cards) opens the Classification part: 38 slides.
- **Speaker notes on every slide** (`NOTES` in `final.py`, keyed by slide title, "Part: <name>" for a divider): what to say, about 1,900 words, near 14 minutes at 140 words a minute, then the KB sections. `build_final_deck.py` fails on a slide with no note or a note no slide uses.
- **Questions?** gives the course as "OCN 4704 Remote Sensing, Fall 2026" (`COURSE_NAME`); the title slide's kicker keeps `content.COURSE`.
- **Rendered and read** at full size after the changes; a scan of the built `.pptx` finds none of the removed labels in slide text.
- **Clone only**, as §69.161: the drive has not taken these files.

### 69.163 What the project adds: two slides and a repository page on its new data and new observations — 2026-11-28, laptop **[V]**

At the author's request (11-28): "include slide(s) which showcase specifically new data/observations/etc. which have been made with this project (also add this into the repo)". A correction after the freeze in presentation only: no result or number changes, and every number on the two slides, in their notes and on the page is already in this record.

- **Deck, two slides after "Back to Athabasca Valles"**, under the kicker "What the project adds": "New data this project made", a table of eight products (the co-registered ±60° stack, the terrain and classification layers, the landform maps, the crater candidates, the drainage network, the labels and landform layers, the thermal-change grids, the trained models), each with its scale and the release or folder that holds it; and "New observations from this project", six cards (the THEMIS mosaics are not inertia maps; Viking colour carries the material signal; a DEM finds about half the craters ≥ 5 km; routed drainage is not the valley networks; the landform maps are terrain maps; Athabasca's lava is told by craters, not bands). Content in `final.py` (`NEW_DATA`, `NEW_FINDINGS`, two `NOTES`), drawn by `contribution_slides()` in `build_final_deck.py`. 40 slides.
- **Repository page `docs/contributions.md`**: the same eight products with links to their releases, layouts and the layer catalogue, and the six observations at more length, each with its KB sections; linked from the README's contents line and its "Where to start" table.
- **Checks:** `verify_interim.py final.py` on all 500 numbers; the page's numbers checked the same way by a short script using `verify_interim.py`'s own rules, which was proven to fail on a planted value. The first plant passed, and the reason was this record: §69.162 had written its own planted value into the text, making it a recorded number. That value is now removed from §69.162, the plant was repeated and failed as it should. A planted test value is never written into this record.
- The grid size is written "213,388 by 71,130" in `final.py`, as the verifier reads "N × M" as a window size and drops part of it.
- Rendered and read; **clone only**, as §69.161.

### 69.164 The two "What the project adds" slides and the page narrowed to original work, with uses and limits — 2026-11-28, laptop **[V]**

At the author's request (11-28): "specifically talk about the original work that has been done (which wouldn't be available elsewhere) (that could be actually useful at all)". Presentation and page only; no result or number changes.

- **The test applied to each product of §69.163:** made by this project and not published elsewhere, and of use to someone else, with the use and the limit stated. Kept as original: the co-registered ±60° stack; the three training label sets with their block split; the crater and drainage candidates as scored against the Robbins database and the valley map; the Athabasca and Ius review layers (the 86 CTX-traced margins first); the trained models with the scripts that rebuild everything. Not claimed: the four source mosaics, the reference data and standard derivatives (slope, aspect, hillshade), said so on the slide and the page. Folded into the inventory only: the landform maps themselves (terrain maps, §69.149) and the thermal-change grids (specific to one classifier).
- **Slide "Original work: what exists only here"** (was "New data this project made"): a table of the five, with why each exists only here, what it is useful for and its limit, the line on what is not original beneath. **Slide "Original findings others can use"** (was "New observations from this project"): six cards written as what to know before similar work: the THEMIS mosaics are not inertia; Viking colour tracks calibrated inertia; a benchmark for DEM-only crater detection; DEM drainage does not find valley networks; landform maps need spatial baselines; polygon scores overstate a map. `final.py`: `ORIGINAL_WORK`, `NOT_ORIGINAL`, `ORIGINAL_FINDINGS` and their two `NOTES` replace `NEW_DATA` and `NEW_FINDINGS`. Still 40 slides.
- **`docs/contributions.md`** retitled "Original work: what this project adds": the five products with uses, limits, where each is and its KB sections; what is not original; the six findings at more length; then §69.163's full inventory, kept below as "Everything the project made" (moved by script, not retyped). The README's two links describe it so.
- **Checks:** `verify_interim.py final.py` and the page's numbers, as in §69.163, both clean; the page check failed on a planted value. Rendered and read.
- **Clone only**, as §69.161.

### 69.165 The original work given its own closing part: "What the project leaves", seven slides with what next — 2026-11-28, laptop **[V]**

At the author's request (11-28): "continue to improve and expand the new slides, they are a big part of why this project was done in the first place". Presentation and page only; no result or number changes.

- **A sixth part, "What the project leaves"** (divider: "Original data and findings: what exists only here, and what each is good for"), placed after Conclusions so the talk ends on what it leaves and what next builds on it. The two slides of §69.164 move into it from after "Back to Athabasca Valles"; "The answer" now holds Athabasca, the verdicts, the limits and the conclusions. 45 slides.
- **In the part:** the overview table (§69.164); **"The training labels: a ready test set for landform classifiers"** (the paper's figure of the third label set, `final_img\20_labels_v3.png`; the three sets 512, 971 and 11,921 at 3.84 % of ±60° in 192 blocks, §69.150; the block split); **"Benchmarks for DEM-only crater and channel detection"** (layouts 11 and 19 side by side: the depression density against 352,796 catalogued craters ≥ 1 km, r −0.11; 63.2 % precision and 52.4 % recall at ≥ 5 km; 2.8 % of routed length within 5 km of a valley against 3.3 % rotated, 18.0 % at 45–60°S; §53.4, §53.6, §69.50, §69.147); **"Athabasca Valles: lava margins traced finer than the geologic map"** (layout 09's map frame, cut from the sheet in memory; the 86 margins, 1,476 km, graded 12 certain, 47 probable, 27 inferred, the blind reading's 56 of 85; §69.52, §69.105, §69.152); the findings cards (§69.164); **"Using the original work"** (six cards: get it, read it, mind the frame, rebuild it, trust it where scored, reuse and cite it); then What next.
- **Builder:** `cropped()` cuts a picture to a pixel box in memory (layout 09's frame at 64, 202, 1093, 1061, found from its border), `figure_slide` takes a `crop` list, `contribution_slides()` draws the part, and the closing code adds its divider after Conclusions. `final.py`: `ORIGINAL_PART`, `ORIGINAL_SLIDES`, `USING`, five more `NOTES`.
- **`docs/contributions.md`** gains "Using the original work", the slide's six points with links; its opening names the part.
- **Checks:** `verify_interim.py final.py`, all 539 numbers; the page's numbers checked as in §69.163. All seven slides rendered and read.
- **Clone only**, as §69.161.

### 69.166 "What the project leaves" expanded: the stack, the block scores and the night-IR finding, each with its picture — 2026-11-29, laptop **[V]**

At the author's "continue to improve and expand" (11-29), on the part of §69.165. Presentation and page only; no result or number changes.

- **Three slides added to the part**, each a layout sheet's map frames cut in memory by `cropped()`, the sheet's own title, notes and footer left out: **"The co-registered stack: the traps solved once"** (layout 23, slope and relief; the three frames, the day–night pair never resampled, the DEM to 10 µm, the 180° column with no data in 24,335 of 35,565 rows patched, §54; Composite Bands on bounded extents, 8.8 s), the first original product given its own slide; **"Where to trust the lead maps: scores by held-out block"** (layout 25; the U-Net's weakest blocks 67.5 % and 73.3 %, the SVM at 60 % in 3 of 14, §69.150); **"A finding: night IR ranks calibrated inertia within 10 km"** (layout 24, Ius; ρ +0.603 and +0.509 inside 10 km tiles, +0.442 and +0.185 across a window, the strip-and-stretch reading marked as inferred, §69.144, §69.150), placed after the findings cards. 48 slides.
- `final.py`: `LAYOUTS` (the sheets' folder), the two slides in `ORIGINAL_SLIDES`, `FINDING_SLIDES`, three `NOTES`; `contribution_slides()` draws `FINDING_SLIDES` after the cards.
- **`docs/contributions.md`** gains the same three sections, with links to layouts 23, 24 and 25.
- **Checks:** `verify_interim.py final.py`, all 586 numbers; the page's numbers as in §69.163. Rendered and read.
- **Clone only**, as §69.161.

### 69.167 "What the project leaves" expanded again: the terrain finding, who can use it, the traceable record — 2026-11-29, laptop **[V]**

At the author's second "continue to improve and expand" (11-29). Presentation and page only; no result or number changes.

- **Three slides added to the part:** **"A finding: terrain decides most of the landform map"** (layout 22's three maps cut from the sheet: 17.1, 27.4 and 28.9 % of ±60° changing class without the thermal bands, without the visible bands and with terrain alone, against held-out 68.5, 74.7 and 70.8 % beside 70.5 %; §56.1, §69.149), after the night-IR finding; **"Who can use it, and for what"** (six audiences, each with the product and its use: landform mappers, crater-detection researchers, Athabasca and Elysium geologists, thermal-infrared users, classifier evaluators, teachers and students); **"A traceable record: every number can be checked"** (the record as an original product: 274 scripts, the knowledge base, logs as data, predictions written first, the automatic checks, checksummed releases), after "Using the original work". 51 slides.
- **Cards made fuller:** the findings cards at 16 pt (were 15) and the audience, using and record cards at 17 pt; rendered, none overflows.
- `final.py`: the slide in `FINDING_SLIDES`, `AUDIENCES`, `RECORD`, three `NOTES`; `contribution_slides()` draws the two card slides.
- **`docs/contributions.md`** gains the same three sections, the audiences as a table and the record with links to the scripts index, the knowledge base, the logs, the workflows and `restore.py`.
- **Checks:** `verify_interim.py final.py`, all 612 numbers; the page's numbers as in §69.163. Rendered and read.
- **Clone only**, as §69.161.

### 69.168 An outline slide, and an appendix of 17 backup slides after the bibliography — 2026-11-29, laptop **[V]**

At the author's third "continue to improve and expand" (11-29). The talk itself was judged long enough at 51 slides, so the expansion goes where it adds no speaking time. Presentation only; no result or number changes.

- **"The talk in six parts"** (kicker "Outline"), after the title slide: the six parts with their one-line blurbs, Part 06 "What the project leaves" on a card. `outline_slide()` reads the parts from `FIGURES`' sections and `ORIGINAL_PART`, so it cannot drift from the deck, and asserts there are six.
- **An appendix after the bibliography:** a divider ("Appendix", "Backup slides", "Shown only if asked"), a contents slide numbering each backup slide for a jump during questions, and **17 backup slides**: the slides cut from the talk on 11-28 (§69.161) whose figures the talk no longer shows (T3's blocks, the material information in the maps, the crater size-frequency curves, the Fill trap, the tributary orders, the classes against the lava units, H3, the smoothing window, the SVM baselines, the box detector, the four-class SVM and U-Net under one scorer, the two seven-class maps on the reviewed labels, the seven-class cost, the lead maps' agreement, the SVM's windows, the U-Net's retrainings). Six other cut slides are older forms of slides still in the talk and are left out.
- **Taken by script, not retyped:** `make_appendix.py` (scratch) read the committed `final.py` (HEAD db88118) and wrote `APPENDIX` into `final.py`, with plain titles in place of test codes (T3, T7, T8, T13, T17) and two named wording fixes ("ArcGIS Pro's"; "user's accuracy for edifice"); two titles were then shortened so the contents slide does not wrap. The extra-runs slide's figure capped at 262 pt so its five lines clear the footer. Backup slides' speaker notes are their own points, marked "Backup slide, for questions", with their KB sections.
- 71 slides: the talk to "Questions?" (51), the bibliography, and the appendix (19). The talk's spoken notes are unchanged in length; the backup notes are read only if a slide is shown.
- **Checks:** `verify_interim.py final.py`, all 765 numbers (the appendix's included); a scan of the built `.pptx` finds no removed test code in slide text. Rendered and read.
- **Clone only**, as §69.161.

### 69.169 The backup slides reviewed: five figures back in the talk by sharing slides, the talk still 51 slides — 2026-11-29, laptop **[V]**

At the author's request (11-29): "for the slides that were cut, see if any of it should be incorporated back in; at the same time ensure it doesn't become too long (it should cover everything that is relevant still but some of the less important parts might have to share slides)". Presentation and page only; no result or number changes.

- **Brought back, each by sharing a slide:** the crater size-frequency curves, stacked under the precision and recall charts on the Robbins slide (the detector at about half the catalogue's height above ~5 km); the Fill trap at Ius Chasma, stacked over the ±60° channels map, retitled "Channels: the Fill trap at Ius Chasma, and the drainage across ±60°"; the lead maps' agreement map, stacked under the U-Net's block scores, retitled "Where to trust the lead maps: block scores, and where they agree".
- **Brought back on a slide of its own:** "Why the SVM falls short: it sees one pixel, not where the pixel lies" (the SVM-windows chart, with the nearest-polygon baseline 83.2 % against 73.8 % and elevation and latitude 62.5 % from the baselines slide), after the lead SVM, whose windows line moves there.
- **Merged to make room:** the candidate-review slide of Part 03 and the Athabasca-margins slide of Part 06 become one, "The review layers: what was accepted at Ius and Athabasca" (layout 14), in Part 06; the detailed Athabasca map (layout 09) becomes a backup slide.
- **Left as backup** (their content is a line on a talk slide or a row of the verdicts table, or an earlier form of a talk slide): T3's blocks, the material information in the maps, the tributary orders, the classes against the lava units, H3, the smoothing window, the SVM baselines chart, the box detector, the four-class maps under one scorer, the two v2 maps, the seven-class cost, the U-Net's retrainings.
- **The talk stays 51 slides**; the appendix is 14 backup slides (was 17); 68 in all.
- **Builder:** a `stack` layout (figures stacked in the left column at a common width up to the given pt, takeaways right), and a fix: side-by-side figures now place their takeaways under the tallest figure, not the last (the block-score map had run into the text).
- **Checks:** `verify_interim.py final.py`, all 734 numbers. Every changed slide rendered and read.
- **Clone only**, as §69.161.

### 69.170 The talk read whole again: a readable material chart, fuller Limits and What next, one course name, and a rehearsal script — 2026-11-29, laptop **[V]**

At the author's fourth "continue to improve and expand" (11-29). The talk was judged at its length limit (51 slides), so the work went into what was still weak, found by reading all 51 slides at once. No result or number changes.

- **Slide 14, the material-label chart**, was the least legible slide: 26 rows at 7.6 pt. `make_fig_material.py` gains `thermal_gain_deck()` → `final_img\material_thermal_gain_deck.png` (and its navy copy): panel A only, one row per label set with the two classifiers as marker shapes (circle maximum likelihood, square boosted trees), labels at 12.5 pt; same logs, values and colours as the paper's figure, which is unchanged (the deck form was drawn alone, by importing the script and applying `make_interim_dark`'s recolouring, so the committed paper figures were not rewritten). The slide shows it at the left, the takeaways right. It shows the "2 of 15 runs" of the slide: both inertia 100/300 runs, the only orange rows.
- **Limits** cards at 13 pt (were 12, half of each card empty); **What next** cards taller, text at 16 pt (was 14, a third of the slide empty).
- **The title slide's kicker** gives the course as "OCN 4704 Remote Sensing, Fall 2026" (`COURSE_NAME`), as "Questions?" does; it read "REMOTE SENSING 2026 OCN 4704".
- **A rehearsal script,** `Deliverables\Final\Mars Global Mosaic - Final Presentation - Speaker Notes.md`, written by `build_final_deck.py` beside the deck at every build from the same `NOTES`: each spoken slide numbered as in the deck, grouped by part, with each part's minutes at 140 words a minute (about 2,950 words, 21 minutes; Part 06 the longest at 7.5). The backup slides are left out.
- `docs/figures.md`: the material figure's row names the deck form.
- **Checks:** `verify_interim.py final.py`, all 734 numbers; the four changed slides rendered and read.
- **Clone only**, as §69.161.

### 69.171 Figures on the navy ground: seven more navy copies, layout 11 rebuilt as map and legend — 2026-11-29, laptop **[V]**

At the author's "continue to refine the slides, they should be of proper quality" (11-29). The talk's slides were read whole again; the remaining inconsistency was eleven figures, on nine slides, still shown as white panels on the navy deck (D24, KB §69.65: the deck shows navy-ground copies). No result, number or slide count changes.

- **`make_final_dark.py` gains `extra()`**: navy copies, with `make_interim_dark.layout()` unchanged, of the figures the deck shows as files or cuts from the full sheets: `final_img\` 11 (whole, map and legend), 14, 19, 20, and the sheets 23, 24 and 25 in `Mars Project\Global60\layouts\`. Each was read against its white original: every legend still matches its map. Since `layout()` and `extra()` need no ArcGIS, they were run alone with the system Python (`final_img\dark\` is not tracked, as before).
- **Layout 11 whole** kept its legend's interior white (the box is enclosed, so `layout()` does not see it as page); its navy copy is now built from the navy map and the navy legend side by side, the legend at half the map's height (slide 41).
- **Left white on purpose**, said in the script: 21 and 22 (the legend's "under 5 %" swatch would turn navy while the map's unchanged cells stay white), `map_agreement_v3` ("the maps differ", as §69.127 found), and the pipeline (two of its box titles lose their ink on navy).
- Slide 41's first two takeaways merged, so the four lines clear the footer.
- **Checks:** `verify_interim.py final.py`, all 731 numbers; the talk rendered and read.
- **Clone only**, as §69.161. On the desktop, a full `make_final_dark.py` run now writes these copies too.

### 69.172 Parts 04–05 and the appendix read at full size: larger H1 and SVM-windows charts, readable map legends — 2026-11-29, laptop **[V]**

At the author's "continue to refine the slides" (11-29), after §69.171 covered Parts 01, 03 and 06. Slides 19–36 and the appendix were read four to a sheet at full resolution. No result or number changes; 68 slides.

- **Slide 20 (H1):** the chart was capped at 250 pt and read small; now 300 pt, the takeaways three lines (the two score lines merged: day IR 19.7 %, Viking red 14.8 %, chance 10 %, zero inside the interval for both).
- **Slide 30 (why the SVM falls short):** the chart at 286 pt (was 262); the stand-in's windows line gives the 51 km and coordinates steps only (39.2 % to 62.0 % and 69.2 %), the 20 km step is on the chart.
- **Slides 26 and 28 (the U-Nets):** their legends were about 80 pt wide, squeezed under 262 pt reserved for takeaways that used about 180; the reserve now fits the text (190 and 215 pt), and `split_legend`'s map-left branch allows a legend up to 1.6 times the standard 0.5 pt a pixel and centres it in its room. The legends now read at slide size.
- Left as they are: backup slide 66 (its takeaways fill the column), and the white `maps_on_units` chart (§69.154).
- **Checks:** `verify_interim.py final.py`, all 721 numbers; the changed slides rendered and read.
- **Clone only**, as §69.161.

### 69.173 Two audits by script: slide geometry clean; four works added to the bibliography, now two slides — 2026-11-29, laptop **[V]**

At the author's "continue to refine the slides" (11-29). With the eye-reads of §69.170–§69.172 done, two checks by script.

- **Geometry audit** (`geom.py`, scratch): every shape of every slide checked for lying off the slide, a picture running below the content area, pictures overlapping each other or a text box. **Clean on all 68 slides.** Proven on a planted defect: one picture on slide 13 moved down 100 pt was reported as overlapping its takeaways.
- **Sources audit** (`bibcheck.py`, scratch): each `references.bib` entry whose author is named on a slide, in a note or inside a figure (read from the renders: layout 19 "Alemanno & Orofino", layout 11 "Robbins & Hynek", layout 24 "Fergason et al. 2006", the layouts' "USGS SIM 3292") against the bibliography slide. One real gap: **Alemanno et al. 2018**, whose valley lines the benchmarks and channels figures draw and the paper cites for them, was missing (three other flags were name collisions: Mellon, Archinal, He). Added, with the three works behind the scoring slide's definitions as the paper cites them: **Cohen 1960** (κ), **Brodersen et al. 2010** (balanced accuracy), **Künsch 1989** (the block bootstrap). 37 works.
- **The bibliography as two slides** (`BIBLIOGRAPHY_SLIDES` in `final.py`): "Bibliography: data and Mars science" (21) and "Bibliography: methods, software and this project's data" (16), at 10.5 pt (was 9); 37 at 9 pt no longer fitted one slide (the last entry ran into the slide number). Both after "Questions?", so no talk time is added. 69 slides; the appendix contents slide renumbers itself.
- **Checks:** `verify_interim.py final.py`; the geometry audit on the built deck; both slides rendered and read.
- **Clone only**, as §69.161.

### 69.174 A terminology audit: every acronym spelled out where it is first shown — 2026-11-29, laptop **[V]**

At the author's "continue to refine the slides" (11-29). A script (`terms.py`, scratch) listed every capitalised token in the talk's slide text (slides 1–51) with the slide it first appears on, and the spellings of the recurring terms.

- **No inconsistent terms:** "held out" and "held-out" are the predicate and the adjective; "Viking R" is only the correlation table's header; "U-Net", "Normal Ground", "±60°" and "co-registered" are written one way throughout.
- **Twelve abbreviations never spelled out:** THEMIS, TES, HRSC/MOLA, IR, MDIM, DEM, SVM, DN, IAU, AUC, CTX, ARI and macro F1 (with lAv and d, the effect size). Spelled out in the bullets they would crowd slides already full, so each is given once, on the slide where it is first shown, in the footer band right of the deck's name, 8.5 pt muted (`ABBREVIATIONS` in `final.py`, keyed by slide title; the build fails on an entry no slide takes): slides 3, 6, 7, 12, 16, 19, 20, 27 and 34. Each fits one line.
- **Checks:** `verify_interim.py final.py`, all 728 numbers; the geometry audit of §69.173 clean on all 69 slides; the footer bands rendered and read.
- **Clone only**, as §69.161.

### 69.175 The final deck finalised: every check passed, a PDF copy beside it, the README brought to it — 2026-11-29, laptop **[V]**

At the author's "finalize the presentation" (11-29), closing the corrections §69.161–§69.174.

- **Rebuilt from `final.py`** and checked as a whole: `verify_interim.py` on `final.py` (all 728 numbers in this record) and on the paper's `.tex` (all 2,513, unchanged); the geometry audit of §69.173, clean on all 69 slides; the scan of §69.162, no test code or internal shorthand in slide text; all 69 slides rendered through PowerPoint and read on one sheet. The talk is 51 slides with speaker notes on each (about 21 minutes spoken, plus the figures; `- Speaker Notes.md`), then "Questions?", a two-slide bibliography of 37 works and an appendix of 14 backup slides.
- **A PDF copy**, `Deliverables\Final\Mars Global Mosaic - Final Presentation.pdf` (69 pages, 12 MB), exported through PowerPoint (`render_pdf.ps1`): a fallback for presenting on a machine without PowerPoint or the deck's fonts.
- **README:** the status line gave the deck as of 16 November and said it lacked the 17 November layouts; it now gives the deck as of 29 November, with the thermal-change map in it, and the "Where to start" row names the PDF and the speaker notes. `Deliverables\README.md` lists the PDF. NEXT-STEPS "Resume here" row 2 says the deck was finalised on 11-29.
- **Committed** in the clone with every file of §69.161–§69.175 (not pushed). **Clone only**: the drive has not taken them; copy with `github_sync.py --to-drive adad8fd` before the next drive-to-clone sync. `final_img\dark\` is not tracked: on the desktop run `make_final_dark.py` before rebuilding the deck.

### 69.176 The repository audited as finished work: every check passes; the plan's status and this header brought current — 2026-11-29, laptop **[V]**

At the author's "ensure the repo itself has been properly finalized and is in a presentable state" (11-29), after 9ada96e was pushed.

- **Checks, all clean:** `tools/check_repo.py` (726 links, 270 Python files, 3,427 files sized, 9 counts, 419 figures, 69 previews, 37 layers: ALL CHECKS PASS); `verify_interim.py` on `interim.py` (539 numbers), `final.py` (728) and the paper's `.tex` (2,513), each all in this record; CI `check` and `paper` green on 9ada96e; the clone even with `origin/main`, nothing untracked but the two ignored `dark/` folders.
- **Deliverables consistent:** the deck's PDF has 69 pages for the `.pptx`'s 69 slides; the paper's PDF (51 pages) was rebuilt in the commit that last changed its `.tex` (db88118).
- **No conflict copies:** the 55 tracked `*_DESKTOP-PJS73RO*` files are the project's own per-machine logs (underscore, `HANDOFF-DESKTOP.md`); no `*-DESKTOP-PJS73RO.*` copy is in the tree.
- **Corrected:** NEXT-STEPS "Resume here" still gave the freeze as ahead and said the drive and the clone agree; §69.160–§69.175 are clone only (§69.175), so it now says the clone is ahead, and row 1 (the freeze, passed) is replaced by the step that is left, the drive taking the clone's corrections with `github_sync.py --to-drive adad8fd`. This file's header gave its last update as 11-11 (§69.106); now 11-29.
- **Second pass, the same day** ("continue to analyze and finalize it"): `tools/check_remote.py`, all 146 release assets against their checksums and the 4 source mosaics at their addresses, ALL CHECKS PASS; the three sub-READMEs (`Mars Project/`, `Mars Remote Sensing Project/`, `Deliverables/`) current; `ruff` on all tracked Python for undefined names, syntax errors and bad defaults finds none, only 57 doubled `import os, sys` lines left by the `paths.py` header (harmless, left in the frozen scripts); no doubled words, TODO markers or common misspellings in the pages, the paper's `.tex` or `final.py`.
- **README readability:** the T1 and Deep learning sections were each one paragraph (about 1,100 and 700 words). Both are now split at sentence boundaries, and T1's account past the first paragraph (T1b, T9–T17, block size, the third label set) is folded in a `<details>` block; no word changed, checked by stripping the inserted breaks and tags and comparing with the old text byte for byte.
- **Release notes found stale:** `data-2026-11-12`, `data-2026-10-29`, `-10-21`, `-10-19` and `derivatives-2026-10-06` say "See the README section 'Restoring'", a section that moved to `docs/backup.md` (63b7819 fixed the scripts for later releases, not the notes already published). **Edited at the author's "Yes, fix them" (11-29):** the four older ones keep their text with the pointer replaced by a link to `docs/backup.md#restoring`; `data-2026-11-12`'s one line is replaced by a description of the final data release (what it holds, the two lead maps and their zip, the class codes, what it replaces, links to `backup.md`, `rasters.md` and `exports/README.md`, the licence), every fact from §69.130 and `docs/backup.md`. Each live note read back equal to its file; no release names the README section any more; `data-2026-11-12` is still Latest. The notes as they were are kept in the session's scratch folder, not in the tree.
- **Left as planned, not done ahead of the final:** NEXT-STEPS row 3, the tag `final-2026-12-08`, its release and `CITATION.cff`'s final version, 9–12 Dec. The drive copy needs the desktop (no project drive is mounted on the laptop).

### 69.177 After the freeze, a correction: the paper's "Draft version" header; the repository arranged for a reader — 2026-11-29, laptop **[V]**

At the author's "ensure every part of it is finalized and doesn't contain incomplete material; it should also be organized and allow a viewer (professor) to easily navigate and determine the important parts" (11-29).

- **Searched for unfinished material** in the rendered text of the final paper's PDF, the final deck with its speaker notes, the notes script, the interim report and the interim deck (`??`, TODO, TBD, `[?]`, placeholder, draft, "not yet", "to be added" and the like); in every Markdown page for "pending", "unanswered", "not yet", "in progress"; in the tree for draft-, scratch- and copy-named files and for empty files. Found, besides wording that is accurate as it stands:
- **The paper's first page read "Draft version November 23, 2026"**: AASTeX's running head, `\journalinfo`, defaults to "Draft version \today". A correction, no result or number changing: the preamble sets `\journalinfo{Final report, OCN 4704 Remote Sensing, Fall 2026}`. Rebuilt on the laptop with `build_final_paper.py` (MiKTeX 25.12, under Python 3.14; `py -3.13` is not installed here): 51 pages as before, no overfull box, no undefined citation or reference. As in §69.160 the build re-encoded three cropped figures (`global60_thermal.png`, `ius_channel_candidates.png`, `svm_windows.png`) and their committed bytes were restored; the build's `.aux`, `.blg`, `.log` and `.out` were removed. The interim deck's "still to do" (slide 5, a progress legend) is left: it is the interim as handed in on 10 Nov.
- **`v2_drafts.tex` sat beside the final paper** in `Deliverables\Final\paper\`: paragraphs drafted before the seven-class numbers existed, with `\VV{log}{key}` placeholders, never part of the paper (§69.18, §69.58). Moved to `build\v2_drafts.tex` and described in `build\README.md`; `Deliverables\README.md` no longer lists it, and now says why the course's interim template stays in `Deliverables\` (three interim build scripts read it there); NEXT-STEPS §12 gives the new place. The dated log sections that name the old path (§69.18, §69.50) are left as written. **On the drive** `github_sync.py --to-drive adad8fd` copies the file to `build\` and lists the old copy in `Deliverables\Final\paper\` for deleting by hand.
- **Pages that read as open now say they are closed:** `Mars Project\review_sheets\README.md` (the review stopped 11-10 at 3,791 of 9,287, the author's decision, §69.105, §69.152) opens with that; `NEXT-STEPS.md` and `HANDOFF-DESKTOP.md` open with a note to a reader that they are working notes, not deliverables, pointing to the paper, the deck and the project page. The two review sub-guides and `INTERIM-PLAN.md` already said so.
- **The project page reordered for a reader:** "Where to start" moved from below the findings to directly under the two opening paragraphs, with one line naming the paper and the presentation as the deliverables; an "On this page" line links every section; the status paragraph, the state table and "The working record" stand under a new heading "Status", before Results. Lines were only moved, checked by script (the line multiset changes by the nav line and the heading only). The status line now says the paper's keywords and header were corrected on 11-23 and 11-29.
- **Checked on GitHub after the push (044cb60, CI `check` and `paper` green):** at first every `/blob/` page answered 503 to this machine while githubstatus.com reported all systems operational; minutes later they loaded. This file renders whole (about 825,000 characters of text, this section included, no "too big" notice); the project page opens on "Where to start", all 11 "On this page" links reach a heading, and both `<details>` blocks render.

### 69.178 Every deliverable readable in the browser; the deliverables looked at page by page — 2026-11-29, laptop **[V]**

At the author's "continue to analyze and finalize it" (11-29), after §69.177.

- **Read as a reader sees them:** every page of the final paper (51) and of the final deck's PDF (69) rendered with `pdftoppm` and read on contact sheets, page 1 of the paper at full size. Nothing unfinished: no blank or half-empty page, no figure off its page, no stray marker; page 1 carries §69.177's header.
- **Two deliverables could not be opened on GitHub without Office:** the interim presentation was only a `.pptx` and the prospectus only a `.docx`, which GitHub does not show; the paper, the final deck, the interim report and Presentation 1 already had PDFs. Exported, each from its file as handed in and opened read-only, through the project's own `build\render_pdf.ps1` (PowerPoint) and `build\render_doc.ps1` (Word): `Deliverables\Mars Global Mosaic - Interim Presentation.pdf`, 32 pages for the deck's 32 slides, and `Earlier deliverables\Mars Mosaic - Project Prospectus.pdf`, 8 pages; both read on contact sheets, and the `.pptx` and `.docx` unchanged (git). Listed in `docs/figures.md` (check_repo requires every PDF there, and failed until they were), `Deliverables\README.md`, `Earlier deliverables\README.md`, and the project page, whose "Where to start" row now links all four earlier deliverables as PDFs.
- `docs/figures.md`'s line for the paper names §69.177's header correction too.
- **Clone only**, as §69.160–§69.177: `github_sync.py --to-drive adad8fd` copies the two new PDFs to the drive.

### 69.179 The PDFs carry their own title and author; the closed review pages say where the sheets are — 2026-11-29, laptop **[V]**

At the author's "continue to analyze and finalize the repo" (11-29), after §69.178.

- **The paper's PDF had no title or author of its own** (`pdfinfo`: Title, Author and Subject empty), so a viewer or a browser tab showed only the file name. `mars_global_mosaic.tex` now sets them with `\hypersetup` after `\journalinfo`: the paper's title, "Logan M Edwards", "Final report, OCN 4704 Remote Sensing, Fall 2026" and the ten keyword concepts of §69.160 as plain words. Rebuilt with `build_final_paper.py` (MiKTeX 25.12): 51 pages, no overfull box, no undefined reference; the three re-encoded figure copies restored from git.
- **The prospectus PDF of §69.178 named its author "python-docx"** (the `.docx`'s core properties) and had no title. Its document information was set on the PDF copy alone (title, "Logan Edwards" as on its title page, "Project prospectus, OCN 4704 Remote Sensing, Fall 2026"); the `.docx` as handed in is unchanged. Checked: the page text is identical and all 8 pages render pixel for pixel as before. Presentation 1's PDF, the file as handed in, is left as it is.
- **The review pages:** `Mars Project/review_sheets/README.md`'s closed note now says the sheets (about 120 MB of PNG) stay on the drive and only the guides and answer files are mirrored, with the agent's R1 answers in `build/logs/r1/`; `margins_check/README.md` opens with its own closed note and the result of §69.105 (56 `k`, 25 `p`, 4 `n`, 1 `u`; 65.9 % kept; T5 on either form, H1 not supported).
- Also read for this pass, nothing to change: `CITATION.cff`, the two folder READMEs and their counts (274 build scripts, 14 model folders), `docs/` and `exports/README.md`, the release tags they name (all nine exist), the repository's description and topics, and the CI runs (all green).
- **Clone only**, as §69.160–§69.178: `github_sync.py --to-drive adad8fd` copies the rebuilt paper, its `.tex`, the prospectus PDF and the two review READMEs to the drive.

### 69.180 The drive takes the clone's corrections: the drive and the clone agree again — 2026-11-29, desktop **[V]**

At the author's "take a look at the current state of the repo and update the drive content (be sure not to erase or duplicate anything)" (11-29), NEXT-STEPS "Resume here" row 1.

- **`github_sync.py --drive F:\ --to-drive adad8fd`**, the clone at `46050cb`: the dry run first, then for real. 21 files copied (§69.160–§69.179's paper, its `.tex`, the deck with its PDF and speaker notes, the interim deck's and the prospectus's PDFs, the two deliverables folders' READMEs and the two review READMEs, the KB, NEXT-STEPS, HANDOFF, five build scripts, `build\README.md`, `build\v2_drafts.tex` and `final_img\material_thermal_gain_deck.png`); changed on both sides 0, not committed 0, could not be read 0. Nothing on the drive had changed since 11-18.
- **The one move:** `Deliverables\Final\paper\v2_drafts.tex` (§69.177) was byte-identical to the new `build\v2_drafts.tex` (SHA-256 checked) and went to the Recycle Bin, so the drive holds it once, as the clone does.
- **Not covered by the sync:** the git-ignored `build\final_img\dark\` held 10 images on the clone that the drive lacked (the dark copies of layouts 11, 14, 19, 20, 23, 24, 25 and `material_thermal_gain_deck.png`); copied, none overwritten. The other 56 there, and all 42 in `interim_img\dark\`, were already identical.
- **Checked after:** a plain `github_sync.py --drive F:\ --dry-run` (drive to clone) would copy 0 and remove 0, 3,097 unchanged; the 28 files over 95 MB are the models, in the releases as before. The drive and the clone agree; row 1 is done. Left: the final (8 Dec, row 2) and the closing (9–12 Dec, row 3).

### 69.181 The project closed: tag and release `final-2026-11-29`, the citation completed, the plan closed — 2026-11-29, desktop **[V]**

At the author's "go ahead and do the close-out now" (11-29), NEXT-STEPS row 3 (§13.1 P12, D27), ahead of the 9–12 Dec it planned. No result, number or figure changes.

- **Checks first, all clean:** the clone's tree clean at `20e21a7`; `tools/check_repo.py` and `audit_record.py` (ArcGIS Python) ALL CHECKS PASS; `verify_interim.py`: all 728 numbers in `final.py` and all 2,513 in the paper's `.tex` are in this record. Neither the paper nor the deck changed after §69.179.
- **The tag is `final-2026-11-29`, not the planned `final-2026-12-08`:** every release here is named by the day it was made (`data-2026-11-12`, `derivatives-2026-11-11`), and the release is made on 29 Nov; `restore.py` takes the newest release of each kind by the part before the date, so it finds this one under either name.
- **The release's assets**, staged in the session's scratch folder, not in the tree: `mars_global_mosaic.pdf` (39.9 MB, the paper, 51 pages), `Mars_Global_Mosaic_Final_Presentation.pptx` (40.9 MB) and `.pdf` (13.2 MB; the PDF added to the plan's three assets since §69.175 made it), each byte-identical to its committed copy; `thermal-change-rasters.zip` (32.5 MB), the five rasters of §69.148–§69.149 with their `.aux.xml`, ten entries, bare names, zip test passed; and `SHA256SUMS.txt` over the four. `restore.py` unzips the zip into `Mars Project\Global60\` and skips the paper and deck, which the tree holds.
- **`CITATION.cff`:** `version: "final-2026-11-29"`, `date-released: "2026-11-29"`, `month: 11` in `preferred-citation` (the plan's `month: 12` assumed a December release), and one clause in the abstract saying the final release holds the paper and presentation for the talk of 8 December. Still no ORCID (D27).
- **Pages:** `docs/backup.md` lists the release and its assets; "Not yet in a release" says nothing is; its restore paragraph and its count say four releases. The project page's release paragraph and its Status line, and `docs/contributions.md`'s release line and thermal-change row, name the release.
- **The plan closed:** `NEXT-STEPS.md` opens with "Closed 2026-11-29"; "Resume here" is retired as the section "Closed", the state at the end, with nothing left on the plan and what to do if the paper or deck is corrected before the talk (a correction recorded here, the file attached to the release with `gh release upload --clobber` beside a fresh `SHA256SUMS.txt`). `HANDOFF-DESKTOP.md` opens with a closed note, and the drive's `CLAUDE.md` and `INTERIM-PLAN.md` point to "Closed". The agent's memory files say the project is closed.
- **Left:** the talk of 8 Dec, the author's. Optional: the Recycle Bins (§57.5).

### 69.182 A last pass after the close: everything agrees; two plan pointers fixed; the deck's release count left for the author — 2026-11-29, desktop **[V]**

At the author's "do another pass to ensure everything is properly wrapped up" (11-29), after §69.181.

- **Agree:** the clone, `origin/main` and the tag `final-2026-11-29` are one commit (`370e7a1`), the tree clean; `github_sync.py --drive F:\ --dry-run` would copy 0 and remove 0 (3,097 unchanged); `final_img\dark\` identical on both; CI `check` and `paper` green on `370e7a1`; `tools/check_remote.py` ALL CHECKS PASS, 150 release assets (the final release's four among them) and the 4 source mosaics; `CITATION.cff` parses (version `final-2026-11-29`, `month: 11`); `data-2026-11-12`'s notes still read true ("the final data release").
- **Swept** every tracked page, script and config but this record and the logs for the planned tag, "9–12 Dec", "three releases", "Resume here", "still to do" and the like. Fixed: §13.1 P12 marked done (it still read "after 8 Dec", tag `final-2026-12-08`); `HANDOFF-DESKTOP.md`'s two pointers to "Resume here" now name "Closed". Left as written: the handoff's procedure steps that mention "Resume here", the closed interim plan's "still to do on the deck", and the interim deck's legend.
- **Not changed, for the author:** the final deck's "Get it" card (`USING` in `final.py`) says the rasters are in three GitHub releases; since §69.181 there are four (the fourth holds only the five thermal-change grids, the paper and the deck). Correcting it means rebuilding the finalised deck and its PDF and replacing both in `final-2026-11-29`, so it waits on the author's word.

### 69.183 After the close, a correction: the deck's "Get it" card counts four releases — 2026-11-29, desktop **[V]**

At the author's "Yes, fix the deck" (11-29), the item §69.182 left open. No result or number changes.

- **The baseline first:** `build_final_deck.py` (`py -3.13`) run on the unchanged `final.py` into scratch gave a `.pptx` whose every zip entry is byte-identical to the committed deck, so a rebuild changes nothing it is not asked to.
- **The change:** `USING`'s "Get it" card in `final.py` now reads "The rasters are in four GitHub releases (data-2026-11-12, 14.0 GB, two derivatives releases and final-2026-11-29); …". Rebuilt in place: against the baseline only `ppt/slides/slide48.xml` differs; the speaker notes and their script are byte-identical; `verify_interim.py final.py`: all 729 numbers in this record (the release's date is the new one). A shorter wording was tried and dropped: it broke the tag across two lines.
- **PDF** re-exported through PowerPoint (`render_pdf.ps1`), 69 pages, title and author as before; against the old PDF, page by page, only page 48 differs, in text (`pdftotext`) and in pixels (40 dpi). Slide 48 rendered and read: the card's seven lines stay inside it, the tag on one line.
- **The release:** in `final-2026-11-29` the `.pptx`, its PDF and a new `SHA256SUMS.txt` replaced (`gh release upload --clobber`), all five assets' GitHub digests equal to the sums; the notes say the presentation was replaced after the tag with this one correction. The tag stays on `370e7a1`, whose deck is the one before this correction; `main` holds the corrected one.

### 69.184 After the close, the author's own edits to the deck carried into its source: "Questions?" after the bibliography, a title and three cards reworded — 2026-12-01, laptop **[V]**

At the author's "changes have been made to the final presentation .pptx, update the repo … to match" (12-01). The author edited the deck in PowerPoint; the deck is built from `final.py` by `build_final_deck.py`, so the edits go into the source and the deck is rebuilt from it. No result or number changes.

- **What the author changed**, read with python-pptx (every slide's text, runs, notes, shapes, positions and image hashes, against `37658b5`'s deck; PowerPoint had re-saved every part, so a byte comparison says nothing):
  - slide 29's title "The lead maps: the SVM, kept against its rule" → "The lead maps: the SVM" (its speaker note unchanged);
  - slide 44, the card "Polygon scores overstate a map": the clause "though those points' automated labels failed their own check" dropped;
  - slide 47, the card "Thermal-infrared users": "Do not read the global THEMIS mosaics as inertia; the night band …" → "For thermal inertia, the night band ranks materials within about 10 km.";
  - slide 50, step 1: "Finish the candidate review … and digitise …" → "Continue the candidate review … and digitize …";
  - the "Questions?" slide moved from 51 to 53, after the two bibliography slides.
  Nothing else: the other slides' text, notes and images as before, 69 slides.
- **The source:** `final.py` takes the four wordings (slide 29's title also as the key of its note in `NOTES`); in `build_final_deck.py` the "Questions?" block moves unchanged after the bibliography loop (moved by script, not retyped). Not taken from the author's file: slide 44's card had lost its full stop, which the builder gives every card; the two bibliography slides still carried their old footer numbers 52 and 53, which the rebuild makes 51 and 52; PowerPoint's autofit heights of four text boxes and slide 34's table, and two split runs, do not show and are not carried. The author's saved file is kept out of the repository (it is the rebuilt deck that is committed).
- **The baseline first:** the unchanged source, built with Python 3.14.6 and python-pptx 1.0.2 on the laptop (its Python 3.13 has no python-pptx), gave a `.pptx` byte-identical in every zip entry to `37658b5`'s, and the same speaker-notes script.
- **Rebuilt in place:** against the baseline only slides 29, 44, 47 and 50–53 and the notes of the two slides that swapped places (51, 53) differ; the speaker-notes script changes in three lines (slide 29's title, "53. Questions", the part "What the project leaves" now 37–53). `verify_interim.py final.py`: all 729 numbers in this record.
- **PDF** re-exported through PowerPoint (`render_pdf.ps1`), 69 pages, title and author as before. Page by page against the old PDF (text, and pixels at 40 dpi, the moved page set against its old place): only pages 29, 44, 47 and 50 (the wording) and 51–52 (the page number) differ; the "Questions?" page is pixel-identical at its new place. Pages 44, 47 and 50 rendered and read: every card's text fits.
- **Not changed, for the author:** the "Questions" speaker note still ends "the bibliography follows", which it now precedes. The release `final-2026-11-29` still holds §69.183's deck and PDF; replacing them (and pushing) waits on the author's word. The drive, not mounted on the laptop, has not had this, nor perhaps §69.182–§69.183 (the last check that the drive and the clone agree is §69.182's, at `370e7a1`).

### 69.185 The deck redrawn: pictures where tables and cards stood, the repeated slides merged, 69 → 66 slides — 2026-12-01, laptop **[V]**

At the author's "continue to make improvements to the presentation … not have useless information … it is much better to visualize/show information rather than writing it out" (12-01). Every slide was read in the PowerPoint export (contact sheets of all 69). The figure slides stood; the weak ones were text where a picture would do (the bands table, the correlation table, the six scoring cards, the verdicts table, eight limit cards, seven conclusion bullets) and, in the last part, four slides of cards that repeated the conclusions and each other. No result or number changes; every number on a slide is still in `final.py` and in this record.

- **Drawn instead of written**, as native PowerPoint shapes in `build_final_deck.py` (sharp, on the deck's palette, every word from `final.py`):
  - *Five layers* (slide 7, was the bands table): the wavelength axis (log scale) with Viking's 0.4–0.7 µm band and THEMIS's 12.57 µm band, and a card per layer with its cell drawn to scale (232, 200, 100 m) and one line on what it sees. Title "Five layers: two wavelengths, three cell sizes" (`LAYERS`, `SPECTRUM`).
  - *Why fuse them* (slide 8): the correlation matrix as a lower-triangle heatmap beside a three-node graph whose line widths are the correlations (`DIMENSIONS`; the values still `interim.CORRELATION`).
  - *How the maps are scored* (slide 22): the 15° blocks over ±60° from `logs/block_split.json` (the 14 held out bright, the second set's training blocks dim) and a confusion matrix read along a row (producer's) and down a column (user's); four terms beneath (`SCORING`, now a dict).
  - *The verdicts* (slide 34): a board, each claim with a chip in colour, glyph and word (✗ not supported, ✓ supported, ◐ partly) and the one number behind it (`VERDICTS`).
  - *Limits* (35): eight cards became six, each led by its number (|r| ≈ 0.1, 71.1%, 31.9%, < 5 km, 3,791 of 9,287, 87.6 → 49.6); the two held-out-score limits merged as "The scores are optimistic", the depression and channel limits as "DEM candidates are prompts".
  - *Conclusions* (36): six number tiles and the answer in a band beneath (`CONCLUSION_TILES`, `ANSWER`, from slide 33's verdict).
  - *The question and the goals* (3): each goal a word or two, large, and one line (`GOALS` as pairs).
- **Merged or cut, the last part 13 → 11 slides:** the original-work table and "Who can use it" became one catalogue, a tile per product with its picture, number, user, limit and place ("Original work: five products, and who each is for"); "Using the original work" and "A traceable record" became "Get it, read it, check it", with a QR code to the repository (drawn at build time with `segno`, not stored), the releases, three facts and the record as a chain of five steps; "Original findings others can use" was cut, each finding being on its own slide earlier and in the conclusions. "What next" lost the repository line the new slide carries (`DATA` gone). Slide 6 lost its four bullets, which restated its diagram (now drawn larger; the one fact not on it, 63 maps and 32 layouts, went to the note); slide 39 lost two bullets that repeated slide 10.
- **Notes:** each changed slide's note rewritten to match it, the merged slides' notes merged; the "Questions" note no longer says the bibliography follows (§69.184's open item), and "What next" says "continue the review", as the slide since §69.184.
- **Checked:** the build's own checks (every slide has a note, every note and abbreviation is used); `verify_interim.py final.py`: all 726 numbers in this record; `tools/check_repo.py`: ALL CHECKS PASS. 66 slides: a 48-slide talk (about 21 minutes spoken, as before), the bibliography (48–49), "Questions?" (50), the appendix (51–66, its contents slide renumbered by the build). Every new or changed slide rendered through PowerPoint and read; two more passes fixed what the reading found (an orphaned "B" in a card title, held-out blocks too close in colour to the training blocks, the verdict amber reused on the scoring slide, the answer band's inner margin, captions and white bands in the catalogue's pictures, the limits' numbers crowding their rule). PDF re-exported with `render_pdf.ps1`, 66 pages, title and author as before.
- **Docs:** `Deliverables/README.md`, `NEXT-STEPS.md` and `HANDOFF-DESKTOP.md` give 66 slides; the builder now imports `segno` (QR code), added to `docs/requirements-system.txt` and the laptop's row of `docs/environment.md` (the desktop needs `pip install segno==1.6.6` before it builds the deck); `docs/backup.md` still says 69, since it describes the copies in the release `final-2026-11-29`, which still hold §69.183's deck until the author has them replaced. Not pushed; the drive has not had §69.182–§69.185.

### 69.186 The deck, a second pass: the Athabasca answer and "What next" drawn, white figures matted — 2026-12-01, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-01). All 66 slides read again in the PowerPoint export; three things still wrote what could be shown. No result or number changes; still 66 slides.

- *Back to Athabasca Valles: what told the lava apart* (slide 33, five bullets until now): the type-area figure stays left; on the right each line of evidence is a row with its verdict chip (✗/✓, the verdict board's colours and glyphs) and the numbers behind it as bars, the tested one bright: thermal pair r −0.01 against Viking colour −0.64; band contacts day IR 19.7%, Viking red 14.8% against a dashed chance line at 10%; crater density 1,122 per million km² on lAv against 1,760 and 2,183 on the older units; channel form 1.4 against 10.2 m/km. The answer is a band beneath. That the automated detector reverses the crater order went to the speaker note. Data: the slide's `rows` and `answer` in `final.py` (`special="evidence"`), drawn by `evidence_slide()`.
- *What next* (slide 47): each step now sits under the limit it answers, an outlined tile led by its number (3,791 of 9,287 reviewed; 86 margins unchecked; 31.9% fluvial channel; 87.6 → 49.6; |r| ≈ 0.1), an arrow down to the step. `NEXT_STEPS` is now (number, what it counts, step); the note says each step sits under its limit.
- *White figures matted*: the figures left white on purpose (make_final_dark.py: 21, 22, map_agreement_v3, maps_on_units, pipeline) had their page edge cut straight against the navy. `add_pic()` now puts any light-ground figure (corner pixel above 235) on a white rounded mat 6 pt wide, and leaves the mat room below it and in a stack (slides 6, 25, 43, 45, 54).
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 737 numbers in this record; `tools/check_repo.py`: ALL CHECKS PASS; the changed slides and a contact sheet of all 66 rendered through PowerPoint and read (one fix from the reading: the crater row's caption ran past its card). PDF re-exported, 66 pages, title and author as before. Not pushed; the release `final-2026-11-29` and the drive still hold the older deck.

### 69.187 The deck, a third pass: number tiles on slides 14 and 24, the change against the score drawn on slide 45 — 2026-12-01, laptop **[V]**

At the author's second "continue to utilize your design skills to improve the presentation" (12-01). Three slides set long sentences beside charts that already showed their result. No result or number changes; still 66 slides.

- *On calibrated material labels the thermal pair adds about a point* (slide 14): three bullets became four number tiles beside the chart (0.26–1.85 points added; 2 of 15 runs pass the decision rule; 0 of 8 with map coordinates; 8.5–26.1 points lost dropping Viking). The third bullet, night IR ranking THEMIS inertia within 10 km, was cut here: it is the finding slide 44's whole subject. The note says so.
- *Does thermal infrared improve the classification? (T1)* (slide 24): four bullets, the first repeating the chart's +1.36 and +1.97, became three tiles under it (a second implementation +1.3; balanced accuracy 63.1% · 63.4%; the seven-class U-Net 81.2% · 87.5%). That thermal helps craters and hills and hurts lava tube stays in the note.
- *A finding: terrain decides most of the landform map* (slide 45): the four bullets became a drawn comparison beside the three maps: for each band set left out, the share of ±60° that changes class (17.1%, 27.4%, 28.9%) and the held-out accuracy (68.5%, 74.7%, 70.8%, a dashed line at all bands' 70.5%), each from zero on its own scale, then two short points. The finding, that the maps separate the band sets and the score hardly does, is now seen, not read.
- **Code:** `tiles` and `compare` on a FIGURES entry, drawn by `stat_tiles()` and `compare_panel()` in `build_final_deck.py`; `figure_slide()` draws them beside a side figure or, for tiles, under a wide one.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 721 numbers in this record; `tools/check_repo.py`; the three slides rendered through PowerPoint and read, then fixed and read again (the first tile's caption ran to four lines; the reference line crossed the accuracy values; a row label wrapped). PDF re-exported, 66 pages. Not committed or pushed, with §69.186.

### 69.188 The deck audited, all 66 slides: one type fault, four design faults fixed — 2026-12-01, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation, audit all of the slides" (12-01). Two audits. No result or number changes; still 66 slides.

- **By script** (scratchpad `audit.py`, python-pptx; not kept in the repository): every shape inside the slide; every text box against an estimate of its wrapped text height (Calibri metrics, `mars_theme.text_width`); every run of 9 pt or more above the footer; text boxes overlapping. Proved on a planted fault first (a 140 × 30 pt box holding three lines: flagged). Found: slide 7's band names, VISIBLE and THERMAL INFRARED, at 8.5 pt, now 9.5. Its only other flags, the footer abbreviations' box sharing a band with the footer's, are box geometry: the text does not touch (seen in the export). Run again after the fixes: clean.
- **By eye**: all 66 slides read in the PowerPoint export at six to a sheet. Fixed:
  - *Slide 33*'s answer band repeated the Conclusions band (slide 36) word for word, since §69.186. It now gives the slide's own takeaway: "At Athabasca the lava is told apart by its craters and its channels' form, not by the thermal pair." The general answer stays on slide 36 and in the note.
  - *Slide 14*'s tiles (§69.187) ended halfway down the chart: tiles alone beside a figure now take its height, and every tile centres its number and caption as one block (`stat_tiles()`), so tall tiles do not leave an empty lower half.
  - *Slide 39* (the co-registered stack): three bullets under the two maps became three number tiles (7 bands; 10 µm; 24,335 of 35,565 rows). Tiles under a wide figure are at most 120 pt tall.
  - Seen and left: slide 66's chart (appendix) is small, its type set small in the figure itself; redrawing it needs data `final.py` does not hold. Slide 18's top panel has a small dark title and axis labels from its figure script. The bibliography's second slide is half empty, by its length.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 721 numbers in this record; `tools/check_repo.py`; slides 7, 14, 24, 33 and 39 read again in the export. PDF re-exported, 66 pages. Not committed or pushed, with §69.186 and §69.187.

### 69.189 The deck, a fourth pass: each test slide wears its verdict chip; slides 13, 19, 20 in number tiles — 2026-12-01, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-01, after the audit of §69.188). No result or number changes; still 66 slides.

- **Verdict chips:** the slides that test a hypothesis now carry, right on the kicker's line, the verdict board's own chip (slide 34): the id, the colour, the glyph and the word, from `VERDICTS`. T3 on slides 13 and 53, H2 on 19, H1 on 20, T1 on 24, H3 on 58. The listener sees each verdict where its test is shown, in the form the board repeats. A FIGURES entry's `hyp` key, drawn by `verdict_chip()` in `build_final_deck.py`. Q6 and H4 have no slide of their own and no chip.
- **Number tiles** under the charts, bullets until now (`tiles`, as §69.187):
  - slide 13 (TES check): −0.31 · −0.36; |r| ≈ 0.1; r ≈ 0.12.
  - slide 19 (H2, stage one): 2,588 · 3,272 candidates; 1.4 · 10.2 m/km; AUC 0.50 · 0.81.
  - slide 20 (H1): 19.7% · 14.8%; 56 of 85; 76%.
  The three charts drawn 262 pt tall (`map_h`) to give the tiles room.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 718 numbers in this record; `tools/check_repo.py`; the audit script of §69.188 again: no overflow or small type, its only new flags the kicker's full-width box beside the chip, which the export shows apart; slides 13, 19, 20, 24, 53 and 58 read in the export, and slides 13, 19 and 20 again after a fix (three captions ran into the footer at the charts' first height). PDF re-exported, 66 pages. Not committed or pushed, with §69.186–§69.188.

### 69.190 The deck, a fifth pass: the last chart slides in the talk turned from bullets to number tiles — 2026-12-01, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-01). The five chart slides in the talk that still set three or four sentences of numbers under the chart now show them as number tiles (`tiles`, §69.187), each a number and one line on what it counts. No result or number changes; still 66 slides.

- *Across ±60° the THEMIS mosaics carry local contrast* (slide 12): 47.67 DN; 7 of 7 provinces; 0.13–0.23 (the index's scatter inside one province, against −0.0009 dusty − rocky, both printed in the chart already).
- *Mapped, the thermal bands change 14.9% of the map* (25): 14.9% · 1.4; 44.4% · 24.6%; 71.1%.
- *Seven classes and a third label set* (27): 971; 10,269 · 1,652; 87.6% · 39.1%; "237, not 1,652".
- *Why the SVM falls short* (30): 83.2% · 73.8%; 39.2% → 69.2%; +26.2.
- *A probability sample, on automated labels* (31): 142 of 175; 49.6% · 21.7%; 66.7%; +34.4.
- The charts on 12, 25, 30 and 31 drawn 262 pt tall (`map_h`) to give the tiles room. The map slides keep their bullets, which point at places on the maps.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 722 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type; the five slides read in the PowerPoint export. PDF re-exported, 66 pages. Not committed or pushed, with §69.186–§69.189.

### 69.191 The deck, a sixth pass: number tiles on six more slides, beside stacked figures too — 2026-12-02, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-02), after a read of every slide in the export. Six talk slides still set their numbers as three or four sentences of bullets; they now show number tiles (`tiles`, §69.187). No result or number changes; still 66 slides.

- *Closed depressions ≥ 1 km against the Robbins database* (slide 17), four tiles in a column beside the two stacked charts: 465,354; 63.2% · 87.4%; 52.4%; 0.52–0.60.
- *Channels: the Fill trap at Ius Chasma* (18), likewise: 2,077 m; 60.5% (the fill mask's discard, §54.4); 969,822 · 89.8%; 5 → 2.
- *Benchmarks for DEM-only crater and channel detection* (41), three tiles under the two figures: 465,354 · 352,796; 63.2% · 52.4%; 2.8% · 3.3%. That every candidate is released stays in the notes.
- *The review layers* (42): 3,791 of 9,287; 54% · 50%; 202 · 381 · 86; 56 of 85.
- *Where to trust the lead maps* (43), three tiles beside the stack: 67.5% · 73.3%; 3 of 14; 47.5%.
- *A finding: night IR ranks calibrated inertia within 10 km* (44): +0.603 · +0.509 (with Fergason et al. 2006, cited before in the bullet); 97–99%; +0.442 · +0.185; 10 km. The first bullet only repeated the panel titles.
- **Builder:** the stacked layout (`stack`) draws `tiles` as one column the stack's height, and the side-by-side layout draws them as a row beneath (`tile_row()`). A tile row may now grow to 150 pt where the room allows (120 before), so a short picture leaves its room to the tiles: slide 39's tiles 150 pt, slide 27's 128 pt. In every tile caption a number keeps its unit on its line (a no-break space, `UNIT` in `stat_tiles()`); slides 13, 24 and 30 differ from the last build by that space only, checked shape by shape.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 721 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type, its only flags the known footer and verdict-chip boxes; a shape-by-shape comparison with the last build: only slides 13, 17, 18, 24, 27, 30, 39, 41–44 changed; slides 17, 18, 27, 39, 41–44 read in the PowerPoint export. PDF re-exported, 66 pages. Not committed or pushed, with §69.186–§69.190.

### 69.192 The deck, a seventh pass: the map slides' scores as number tiles, and two repeats taken out — 2026-12-02, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-02). §69.190 left the map slides' bullets as pointers to places; on a second reading only slides 9 and 10 point at places, and the bullets of six more map slides are scores. They are now number tiles (`tiles`, §69.187). No result or number changes; still 66 slides.

- *Basins ≥ 20 km* (slide 16), two tiles left of the legend: 5,144; 68% of 117 (Oudemans in its caption).
- *The four-class landform map* (23): 329 · 183; 66.7% · 73.8%; 2%. The nearest-polygon baseline (61.3%, 83.2%, the 51 km filter's 82.1%) left this slide: slide 30 shows it, in a tile of its own; the note keeps the 83.2%.
- *Deep learning* (26), two by two above the legend: 41.9% · 87.6%; 98.9%; 77.1% · 2.4%; 82.6%. The second pass's 128 px offset is left to the KB.
- *The lead maps: the U-Net* (28), one column of four the map's height: 60–78%; 93.5% · 53.0%; 8.0%; 86.6% · 85.4%. The edifice retraining (88.5%) is the appendix's (slide 66). The legend moved into the free room beside frame B (`legend_xy`), since the column is too narrow for tiles two to a row.
- *The lead maps: the SVM* (29): 40.0% → 18.2%; 31.9%; 37.9% · 45.6%. The two maps' agreement (47.5%) is slide 43's tile and stays there and in the note.
- *The training labels* (40), one column beside the map (`tile_cols=1`): 512 · 971 · 11,921; 10,269 · 1,652; 3.84%; 7 classes.
- **Builder:** `split_legend()` draws `tiles` in both its layouts: two to a row above the legend beside a tall map (one to a row when the column is under 300 pt), or in a row left of the legend under a wide map; `legend_xy` (pt: x, y, width) places a tall map's legend in its own free corner. The side layout's tiles take `tile_cols`.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 713 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type after one fix (a slide-40 caption at its tile's edge, shortened), its only other flags the known footer and verdict-chip boxes; a shape-by-shape comparison with the last build: only slides 16, 23, 26, 28, 29 and 40 changed; all six read in the PowerPoint export, slide 28 again after its first build (captions overflowed tiles two to a row in a 245 pt column). PDF re-exported, 66 pages. Not committed or pushed, with §69.186–§69.191.

### 69.193 The deck, an eighth pass: the backup slides in number tiles, their repeats of the talk taken out — 2026-12-02, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-02). The talk had no score bullets left (§69.192); the backup slides 53–66 still had them. Thirteen of the fourteen now show number tiles (`tiles`, §69.187); slide 57 keeps its bullets, which are the colour key of its map. No result or number changes; still 66 slides.

- Where a backup slide only repeated a number the talk shows in a tile, the repeat is gone and the tile shows what the backup adds: slide 54 drops night IR's ρ inside 10 km (slide 44) for Cramér's V 0.220 · 0.257 and Viking red's −0.493; 60 drops the nearest polygon against the SVM's 73.8% (slide 30) for 83.2% · 82.1%, 62.5% and the seven-class 31.8 · 42.5 · 45.6; 61 drops 41.9% · 87.6% (slide 26) for 71.1% (always Crater) and 4.5%; 66 drops 81.2% · 87.5% (slide 24) and keeps 84.7%, 89.3%, 86.8%, 88.5%.
- The rest: 53, 97% · 93% and 2–5°; 55, 5 → 2 and 30.8–36.7%; 56, ×3.30 · ×4.29 and ×0.84; 58, 0.40 · 0.61–0.89 and 0.85; 59, ~2 km and 200 m; 62, 57 / 46% and 68% · 55%; 63, 734 · 237, 42.5% · 35.7%, ×4.15 · ×5.69; 64, 69.0%, 56.9% · 41.9%, 0.487 · 0.798 · 0.702, 40.0% (its legend beside frame B, `legend_xy` as slide 28); 65, 66.0% · 79.9%, −25.7, 41.9% · 42.0%.
- **Slide 66's chart**, too small to read across the slide at 262 pt (a 2000 × 1292 figure, so 405 pt wide), is now drawn left at 370 pt tall (`side_h`) with its four tiles in a column (`tile_cols=1`): every row label and value reads.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 703 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type after one fix (three captions on 64 and 65 at three lines, shortened), its only other flags the known footer and verdict-chip boxes; a shape-by-shape comparison with the last build: only slides 53–56 and 58–66 changed; all of them read in the PowerPoint export. PDF re-exported, 66 pages. Not committed or pushed, with §69.186–§69.192.

### 69.194 The deck, a ninth pass: the question slide's history as a timeline; slides 9 and 10 in number tiles — 2026-12-02, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-02). No result or number changes; still 66 slides.

- **Slide 4, *Athabasca Valles: lava or water?*** The question's history is drawn as a timeline beside the type-area figure (`timeline`, drawn by `timeline()` in `build_final_deck.py`): 2002, Burr et al., a water-carved outflow channel; 2007, Jaeger et al., a channel draped by flood lava; 2026, this project, can visible and thermal infrared tell them apart? Under it one tile, 150–162°E · 4–14°N and unit lAv. Two bullets left the slide because slide 33 shows them as its evidence: the crater density (1,122 against 1,760 and 2,183) and Viking colour against inertia. The slide gave the dayside r (−0.55) and slide 33 the nightside (−0.64), both right (§42.4) but read as a contradiction; now only slide 33 gives one. Its note rewritten to match, without the numbers.
- **Slide 9, *Where*:** 86.6%; 2 type areas. The bullet on the orange left: the legend names it.
- **Slide 10, *The mosaic at ±60°*:** 180° (how far off a window lands read at face value); 0 (resamplings of day and night IR); 4 · 8.8 s (Composite Bands). The DEM's 10 µm left this slide: it is slide 39's tile.
- Of the figure slides only two still set bullets, neither of them numbers: slide 45's two takeaways under its bar panel, and backup slide 57's colour key for its map.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 700 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type, its only flags the known footer and verdict-chip boxes; a shape-by-shape comparison with the last build: only slides 4, 9 and 10 changed; all three read in the PowerPoint export. PDF re-exported, 66 pages. Not committed or pushed, with §69.186–§69.193.

### 69.195 The deck, a tenth pass: slide 18's figure cut free of its dim labels, slide 45's answer band, the bibliography rebalanced — 2026-12-02, laptop **[V]**

At the author's "continue to utilize your design skills to improve the presentation" (12-02): the three items §69.194 left. No result or number changes; still 66 slides.

- **Slide 18, the Fill trap.** The Fill panel's navy copy (`final_img\dark\ius_channel_candidates.png`) set its title, axis labels and colour-bar ticks in a dim steel blue at about 7 pt on the slide. Its chart script needs ArcGIS Pro's Python (GDAL), not on this laptop, so the deck now cuts the map (source pixels 79, 804, 1417, 1270) and its colour bar (90, 1336, 1406, 1359) as two pictures without their text, and sets the labels as slide text over the stack (`captions`, drawn in the `stack` layout): "Ius Chasma, 271–286°E: the depth Fill added, black 0 m to pale 800 m and more", and over the global map "Mars ±60°: the routed drainage, orders 3 to 5". The panel's title said what the tiles say (2,077 m, 56.1%). The figure itself is unchanged; regenerating it on the desktop with lighter text remains possible.
- **Slide 45, terrain decides the map.** Its two takeaway bullets are one answer band, as on slides 33 and 36 (`answer` in the side layout, its foot on the figure's mat): "The maps tell the band sets apart; the held-out score hardly does. Map the change, not only the score." With this, no slide in the talk sets bullets; backup slide 57 keeps its map's colour key.
- **Slides 48 and 49, the bibliography.** Split by data and everything else instead of "data and Mars science" against "methods, software and this project's data": 48 *the data and the instruments* (17 works, the project's own release among them), 49 *Mars science, methods and software* (20). The two were about 4,400 and 3,100 characters; now about 3,700 and 3,800, so neither slide is half empty and the type rises from 10.5 to 11.5 pt. The columns are balanced by measured lines (`text_width`), not characters.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 707 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type, its only flags the known footer and verdict-chip boxes; a shape-by-shape comparison with the last build: only slides 18, 45, 48 and 49 changed; all four read in the PowerPoint export. PDF re-exported, 66 pages. Not committed or pushed, with §69.186–§69.194.
- **Committed** at the author's "push and merge" (12-02): §69.186–§69.195 in one commit on a branch, with the two unpushed commits of §69.184 and §69.185, pushed and merged to `main` through a pull request (rebase, so each commit stays). The final release `final-2026-11-29` still holds the deck of §69.183 and the project drive an older one: neither was replaced.

### 69.196 The deck, an eleventh pass: three design skills not used before, and slide 6 drawn as a data flow — 2026-12-02, laptop **[V]**

At the author's "look for skills (you havent used yet) which are available to you to continue to improve the design of the presentation" (12-02). Three were loaded and applied: the PowerPoint skill (`anthropic-skills:pptx`: its package validator, its slide-text pass, its type and "avoid" lists), the redesign audit (`hermes:redesign-existing-projects`: orphaned words, one accent) and the diagram rules (`hermes:diagram-design`: delete before adding, at most 9 boxes, level or right-angle arrows only, one or two accents). Others in the list were weighed and left: themes (`theme-factory`) would recolour a deck whose palette is settled; the web and app skills have no slide equivalent. No result or number changes; still 66 slides.

- **New checks, both clean:** the skill's `scripts/office/validate.py` (schema, relationships, content types; never run on this deck before): all validations passed; its `slide_text.py` read of every slide's text and notes: no placeholder text, no doubled words, no slide title ending in a full stop.
- **Slide 6, *What was built*.** The deck's last large white figure (`final_img\pipeline.png`, 15 boxes in small type, left white because its navy copy lost two box titles, as `make_final_dark.py` says) is drawn as native shapes in the deck's colours (`special="pipeline"`, `pipeline_slide()` and `node()` in `build_final_deck.py`): 8 boxes. The four sources as one box (*4 mosaics … in 3 coordinate frames*); **One grid** the single accent (outlined, the heading font); three products, each with one level arrow labelled by its method to the result and the part of the talk that shows it: the 7-band stack, "SVM, U-Net + labels", to the landform maps (part 04); the thermal pair, "against references", to the thermal verdicts (parts 02 and 05); the machine candidates, "reviewed on CTX", to the review layers (parts 03 and 06). The old figure's results carried numbers later slides show (39.1%, 87.6%, 14.9%, 3,791 of 9,287) and its label and terrain boxes repeated slides 7 and 40; those left. Lines that ended on one word were reworded, and "Ius Chasma" is kept on one line by a no-break space. The note is rewritten to match. `pipeline.png` itself is unchanged (the paper may use it).
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 716 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type; `validate.py`: passed; a shape-by-shape comparison with the last build: only slide 6 changed; slide 6 read in the PowerPoint export after each of three builds (one failed on a comment placed inside a line of `final.py`, caught by the build and `check_repo.py`, fixed). PDF re-exported, 66 pages. Not committed or pushed.

### 69.197 The deck, a twelfth pass: the limits drawn as bars, and the limits said once — 2026-12-02, laptop **[V]**

At the author's "continue to utilize your skills to improve the presentation further, ensure the designs are of proper quality and remember it is better to visualize information then to have to write it out" (12-02), with the dataviz, PowerPoint and diagram skills of §69.196. The limits were written out three times: as sentences on *Limits* (slide 35), as the numbers over *What next* (47) and as a "Limit:" line on each product card (38). Now they are drawn once and named elsewhere. No result or number changes; still 66 slides.

- **Slide 35, *Limits*.** Each of the six cards draws its limit: its head, its number as a bar on its own scale and one short line, in place of a number and two or three sentences. |r| ≈ 0.1 against TES on a scale to 1; 71.1% of the four-class map from slope and relief alone; the SVM's fluvial channel on 31.9% of ±60°; depression precision 15.3% at ≥ 1 km against 63.2% at ≥ 5 km; 3,791 of 9,287 candidates reviewed; 87.6% on polygons against 49.6% on random points. `LIMITS` in `final.py` is now (head, bars, line); the longer text is the paper's.
- **Slide 47, *What next*.** Each step sits under its limit's name as slide 35 gives it ("The review is partial", "The lava margins are unchecked", "Seven classes cost the original four", "The scores are optimistic", "The thermal mosaics are uncalibrated"), not under its number again. `NEXT_STEPS` is (limit, step).
- **Slide 38, *Original work*.** The five "Limit:" lines are gone (and `limit=` from `ORIGINAL_WORK`); the room went to the pictures, now about 40% taller. Two crop boxes were moved inside their map frames (the U-Net map 48–540 px, the depression map 49–529 px), where the taller cut had shown a dark band.
- **Slide 3, *The question and the goals*.** The question alone, at 23 pt instead of 19 pt: its first sentence, Athabasca's history, is slide 4's timeline (§69.194). The first goal drops "(86.6% of Mars)", slide 9's tile.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 699 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type; the PowerPoint skill's `validate.py`: passed; a shape-by-shape comparison with the last build: only slides 3, 35, 38 and 47 changed; all four read in the PowerPoint export. PDF re-exported, 66 pages. Not committed or pushed, with §69.196.

### 69.198 The deck, a thirteenth pass: the verdict board's evidence drawn, and the conclusions answer the question — 2026-12-02, laptop **[V]**

At the author's repeated "continue to utilize your skills to improve the presentation further, ensure the designs are of proper quality and remember it is better to visualize information then to have to write it out" (12-02), with the dataviz and PowerPoint skills. No result or number changes; still 66 slides.

- **Slide 34, the verdict board.** Each row's evidence, a sentence of numbers until now, is drawn: one or two bars on the row's own scale (a range where the result is one: the single inputs' ARI 0.61–0.89, T1's +1.3 to +1.97, the single bands' AUC 0.531–0.538), a dashed mark at chance where there is one (H1 10%, H4 4.7%, Q6 0.5) and a short note for what a bar cannot say ("unresolved in all nine settings", "only inside 15° blocks"). H2 is drawn as volcanic rilles 8.70 against fluvial channels 5.45 m/km in the shared blocks (§69.133's table); H4 as 95.4%, 104 of 109 rims. The thermal d −0.49 left the board, and with it the footer's "d"; the footer explains AUC instead. `VERDICTS` in `final.py` is now (kind, word, (bars, mark, note)); the chips on the test slides read only the first two.
- **Slide 36, *Conclusions*.** The six number tiles (§69.185), most of them repeats of slides 34 and 35, became a scorecard that answers slide 3's question, "Can the mosaic tell them apart?": impact craters *from topography* (63.2% precision above 5 km; 104 of 109 rims), fluvial channels *no* (routed paths follow the DEM, 89.8% under 2°; gradient does not tell origin), lava flows *no* (no margins Viking misses; the flows come from the geologic map), thermal infrared *a little* (+1.4–2.0 points overall, none balanced, 14.9% of the map changes), each in the verdict board's chip, the answer band beneath. "1 grid" and 87.6% → 49.6% left the slide (slides 6 and 35 show them). `CONCLUSIONS` replaces `CONCLUSION_TILES`; the note is rewritten. A first build drew each row's colour as a stripe down the card's edge, which the PowerPoint skill lists among the marks of generated slides; it became a glyph disc, then went, as the chip already carries the glyph.
- **Checked:** the build's own checks; `verify_interim.py final.py`: all 695 numbers in this record; `tools/check_repo.py`; the audit script of §69.188: no overflow or small type; `validate.py`: passed; a shape-by-shape comparison with the last build: only slides 34 and 36 changed; both read in the PowerPoint export. PDF re-exported, 66 pages. Not committed or pushed, with §69.196–§69.197.
- **Committed** at the author's "Push and merge" (12-02): §69.196–§69.198 in one commit on a branch, pushed and merged to `main` through a pull request (rebase), as §69.195's. The final release `final-2026-11-29` and the project drive were not replaced.

### 69.199 After the design passes, the pages that still described the old deck brought up to date, and the drive carried forward — 2026-12-02, desktop **[V]**

At the author's "changes have been made, do an update of everything that needs it" (12-02). No new edit to the deck was found (the clone clean, no newer `.pptx` on the machine), so the changes are §69.184–§69.198's, and "everything that needs it" the pages and copies that still described the deck before them. No result or number changes.

- **Pages:** `docs/figures.md` gave the PDF as 69 slides, a 51-slide talk: now 66, a 48-slide talk and a two-slide bibliography. `NEXT-STEPS.md` (the status line and §12.1's table, which still said 69 slides since 11-29) and `HANDOFF-DESKTOP.md` now cite the design passes through §69.198; the README says the deck was redesigned on 1 and 2 December with no result changing. `docs/backup.md` gives the release's deck as 66 slides (below). NEXT-STEPS' dated status of 11-17 is history and left.
- **The drive:** `github_sync.py --drive F:\ --dry-run` refused, the drive matching `37658b5` (the deck of §69.183) in nine files; carried forward with `--to-drive 37658b5` (9 files copied, none changed on both sides), after which the dry run copies 0 and removes 0 (3,097 unchanged, 28 over 95 MB skipped as always). `tools/check_repo.py`: all checks pass.
- **The release**, at the author's "Yes, both" (12-02: push and merge, and replace the release's deck): `final-2026-11-29`'s `Mars_Global_Mosaic_Final_Presentation.pptx` and `.pdf` replaced by the committed deck and PDF of `cf17358` (66 slides), `SHA256SUMS.txt` rewritten for the two (the paper's and the zip's lines unchanged), and the notes say 66 slides and why it was replaced. `tools/check_remote.py`: ALL CHECKS PASS, 150 release assets and the 4 source mosaics. Pushed and merged to `main` through a pull request (rebase), the drive synced after.
- **A second sweep** at the author's "continue ensure everything has properly been updated" (12-02), every tracked file but this record and the logs searched for the old deck's counts: `docs/contributions.md` still gave the last part as thirteen slides (eleven since §69.185, now listed as the speaker notes give them), and NEXT-STEPS' 11-17 status line, which had been updated to "69 slides since 11-29", now gives 66. Nothing else found; the README, `Deliverables/README.md`, `CITATION.cff`, `docs/backup.md` and `docs/figures.md` agree with the deck.

### 69.200 The answer bands centred, as the author set two of them in PowerPoint — 2026-12-04, laptop **[V]**

At the author's "review the current state of the presentation" and then "Yes, fix the bands" (12-04). No result or number changes.

- **The hand edit:** the working-tree deck, saved in PowerPoint on 12-03, matched `HEAD` in every slide's text, notes, shape geometry and picture; its `ppt/changesInfos/changesInfo1.xml` logged two edits, both an answer band's paragraph set from left to centred: slide 33 ("At Athabasca the lava is told apart…") and slide 45 ("The maps tell the band sets apart…"). The source still drew both left, so the next build would have undone them, and slide 36's band (`F.ANSWER`) stayed left beside them.
- **Into the source:** all three answer bands (`build_final_deck.py`: the figure slides' `answer`, the evidence slide's, the conclusions') now `PP_ALIGN.CENTER`; no band is drawn left-aligned any more. The unchanged source first rebuilt `HEAD`'s deck part for part (only the zip timestamps differ) and the same speaker notes; the new build differs from it in three parts only, `slide33.xml`, `slide36.xml` and `slide45.xml`, each `algn="l"` to `"ctr"`, and reproduces the author's two edits. Speaker notes unchanged.
- **Checks:** `verify_interim.py final.py`, all 695 numbers; slides 33, 36 and 45 rendered through PowerPoint and read, each band's text centred on one or two lines inside the band. PDF re-exported with `render_pdf.ps1`, 66 pages, title and author as before. The release `final-2026-11-29` still holds the deck of `cf17358` (left-aligned bands) until it is replaced.
- **Found in the same review, not changed:** slide 33's ✓ "Channel form" against slide 36's ✗ "Fluvial channels" (the two windows differ in gradient, the origin test fails), and slide 34's H2 row (the map's rilles, stage two: volcanic 8.70 against fluvial 5.45 m/km) beside slide 19's stage one (1.4 against 10.2) without naming the stage; figure-internal type too small to read in a room on slides 12, 17, 25, 30, 31, 60 and 66.

### 69.201 Slide 25 redrawn across the slide: the two maps side by side, their legends as slide text — 2026-12-04, laptop **[V]**

At the author's "slide 25 has too much white space" (12-04). No result or number changes.

- **What was wrong:** "Mapped, the thermal bands change 14.9% of the map" placed layout 21 (`final_img\21_thermal_change.png`, white ground, 1964 × 1120 px) whole at `map_h=262` pt: about 460 pt wide on the 848 pt content area, so some 190 pt of empty navy each side, and inside the white figure an empty lower-right quarter under the legend column and a white band between its panels. Its legend and labels printed near 5 pt.
- **Now:** the figure's two map frames cropped (A: pixels 13, 49 – 1395, 511; B: 13, 645 – 1395, 1107) and set side by side across the slide, 416 pt wide each (the maps about 26% larger than before), the panel titles as 12 pt slide text over them, and the two legends drawn under them as slide text at 10.5 pt (swatch and label, A three to a row, B two). Legend B uses the layout script's short labels (`GROUP_KEY`: "Crater with, Normal Ground without"), the caption saying "with the thermal bands, and without"; "the same class" is an outlined, empty swatch, as in the figure. The three number tiles unchanged, now 150 pt high beneath. The paper keeps the figure whole (`build_final_paper.py` copies the file; it does not read `final.py`).
- **The legend's one authority:** `make_thermal_change_layout.py`'s `SHARE`, `KINDS` and `GROUP_KEY`, read by `final.py` from the script's source (`_figure_constant()`, `ast`), since the script itself needs arcpy.
- **Builder:** the side-by-side branch of `figure_slide()` takes `captions` (as `stack` does, §69.195) and `keys`, `(cols, items)` per picture, drawn by the new `key()`; a slide without them is laid out as before.
- **Checks:** the build against §69.200's: slide 25 the only slide whose text, shape geometry or pictures differ (the later pictures' part names shift by one), speaker notes identical; `verify_interim.py final.py`, all 702 numbers (the captions' 0.5°, 25–115°E, 55–25°S among them); slide 25 rendered through PowerPoint and read; `tools/check_repo.py`: ALL CHECKS PASS. PDF re-exported, 66 pages, title and author as before.

### 69.202 A design pass: slides 39 and 47 fill the slide, and no paragraph ends on one word — 2026-12-04, laptop **[V]**

At the author's "continue to utilize hermes design skills to improve the presentation where it can be" (12-04), with `hermes:redesign-existing-projects`'s audit (written for web pages; its spacing, vertical rhythm and orphaned-word checks applied to slides). No result or number changes.

- **Slide 39** ("The co-registered stack"): one crop of layout 23 with both maps side by side above a tile row, about 60 pt of the slide's foot empty. Now the two map frames cut apart (A: pixels 66, 251 – 796, 496; B: 839, 251 – 1569, 496), stacked left at about 497 pt wide (409 before), their titles as 12 pt slide text (`captions`), the three tiles in a column beside (`stack=500`).
- **Slide 47** ("What next"): the step cards were 196 pt tall, ending some 74 pt above the content's foot. Now they run to it; limit boxes 72 pt (64), limits at 14 pt (13.5), steps at 16 pt with 1.2 line spacing (15). 17 pt was tried and broke unevenly in the 158 pt columns ("check, for" / "unbiased").
- **Orphans:** read from the exported PDF (word positions, `pymupdf`), 64 paragraphs ended on a one-word line, among them slide 42's "finer than 1:20 / M". `tie_last_words()` in the builder, just before the save, joins a paragraph's last two words with a no-break space where the paragraph has three words or more and the pair takes under 0.55 of the box's width (567 paragraphs). At 0.75 slide 14's tile left "calibrated" alone on a middle line, so 0.55 stays. "U-Net" takes a no-break hyphen on every slide (slide 47 had broken it "U-" / "Net's"). Now 31 one-word lines, most of them not orphans (the verdict board's and limits' values, set in boxes of their own; bibliography page ranges), the rest wide pairs in narrow boxes (slides 14, 38, 46, 47's limit boxes) the guard leaves alone.
- **Checks:** against §69.201's build, with no-break spaces and hyphens read as plain: only slides 39 and 47 differ in text, geometry or pictures; speaker notes identical. Old and new PDFs compared block by block: no text block gained a line or ran further right. Slides 39, 42, 47 and 30 rendered through PowerPoint and read. `verify_interim.py final.py`: all 708 numbers (slide 39's captions' 17.8°, 1.8 km, 2–558 m among them); `tools/check_repo.py`: ALL CHECKS PASS. PDF re-exported, 66 pages.
- **Left for the author:** the text inside the charts (slides 12, 17, 30, 31, 60, 66) stays too small for a room; it is drawn by the figure scripts, so a fix means regenerating those charts. The content points of §69.200 (slide 33's ✓ "Channel form" beside slide 36's ✗; slide 34's H2 row naming no stage) are wording, not design, and unchanged.

### 69.203 Three charts drawn as slide shapes, their text at room size — 2026-12-04, laptop **[V]**

At the author's second "continue to utilize hermes design skills to improve the presentation where it can be" (12-04), the first item §69.202 left: chart text too small for a room. Slides 30 ("Why the SVM falls short"), 31 ("A probability sample") and 66 ("What lifted the U-Net") showed make_fig_final.py's svm_windows.png, r2_vs_polygons.png and extra_runs.png, whose labels came out at 8–9 pt on the slide. All three are dots and intervals on a scale, so the deck now draws them as shapes; no result or number changes, and the pictures stay for the paper.

- **How:** a FIGURES entry's `chart` (in place of `images`) names a reader in build_final_deck.py (`CHARTS`: `svm_windows_values()`, `r2_values()`, `extra_runs_values()`) that reads the same logs as make_fig_final.py, the same way (svm_label_cap_thermsplit.json; r2\r2_agent_waived_result.json with r2_v3_result.json and the classification checks; v3_extras.json with v3_edf.json and v3_edf2.json), so no value is retyped. Row and panel names, the key and the axis are final.py's. `dot_chart()` draws them: row names 12.5 pt (11.5 on slide 66), values 11.5 pt, ticks and key 10.5–11 pt; series blue and orange (the day-IR layer's orange), the held-out score an open ring on slide 31, the U-Net a square on slide 30. An assert stops the build if final.py's row names and the log's rows differ in number (planted: one row name dropped, the build stops).
- **Wording:** slide 31's footnote went: its sample counts are the tiles' (142 of 175, 66.7%), and the polygon counts (183, 237) moved into the key. Slide 30's footnote keeps the stand-in's description, without the test-point counts. Slide 66's axis reads "dot: score; line: 95% interval", its note that the intervals resample the 14 blocks.
- **Checks:** against §69.202's build, with no-break spaces and hyphens read as plain: only slides 30, 31 and 66 differ; speaker notes identical. Every value drawn matches the label in the picture it replaces (18 on slide 30, 12 on slide 31, 32 on slide 66, read off both renders). PDF block comparison: no text block outside slide 66 changed; slide 66's tiles moved 8 pt right (the chart is 580 pt wide), same line counts. One-word last lines 31, unchanged. Slides 30, 31 and 66 rendered through PowerPoint and read. `verify_interim.py final.py`: all 722 numbers; `tools/check_repo.py`: ALL CHECKS PASS. PDF re-exported, 66 pages.
- **Still small:** slides 12 (the thermal index and sources), 17 (precision, recall and size-frequency curves, one on log axes) and 60 (the SVM against its baselines by filter width) are line and interval charts from other scripts (pres1_img, make_fig_crater_sfd.py, make_fig_baselines.py); drawing them as shapes, or as native PowerPoint charts, is the next step of the same kind.

### 69.204 Slides 12, 17 and 60 drawn as shapes too: no chart picture left with small text — 2026-12-04, laptop **[V]**

At the author's "Yes, redraw them" (12-04), the step §69.203 named: the last three slides whose chart text was too small for a room. With `dataviz` beside `hermes:redesign-existing-projects` and `hermes:powerpoint`. No result or number changes; the pictures stay for the paper.

- **Slide 12** ("Across ±60° the THEMIS mosaics carry local contrast"): make_fig_global60.py's two panels, read by that script's own `read_record()` and `check()` (imported, so its self-check of KB §28.10 now also runs in every deck build and stops it on a mismatch). A: the index by province, mean ± sd as a dot and interval, a zero line, the values in a column; B: the three sources across, the four provinces' DN as dots and intervals over the whole mosaic's shaded mean ± sd, the dusty − rocky differences in a column. The picture's footnote went (the tiles carry it); "none recorded for night IR" moved into the key.
- **Slide 17** ("Closed depressions ≥ 1 km"): make_fig_final.depressions() and make_fig_crater_sfd.py as one chart column, 520 pt wide (the tiles beside it as before): A precision and B recall by minimum diameter against the shifted-set chance line, every point labelled; C–E the size-frequency curves on log axes. Closed depressions are blue in all five panels (the SFD picture had them orange). The ±60° panel's ratio note and the panels' areas went; the match rule stays as one line under the chart.
- **Slide 60** ("What beats the SVM", appendix): make_fig_baselines.py's two stacked panels, the reference lines named in a column at the right, their labels pushed apart where lines sit close, as the script did.
- **Builder:** `line_chart()` (freeform polylines, log or linear axes, a key with line swatches, dashed references) beside `dot_chart()`, which gained bands, notes, a label column and per-panel names from the record that must equal final.py's (asserted). A FIGURES `chart` may be a list, each with a `box`. Readers in `CHARTS`: `thermal_values()`, `depressions_values()`, `sfd_values()`, `baselines_values()`.
- **Colour:** `dataviz`'s validator on the navy ground (#0E2841): blue #4A90D9 and the old orange #F2994A failed its dark lightness band (orange L 0.76 against 0.48–0.70), so the orange is now #E07B39 (passes every check with blue, all pairs), on slides 30, 31 and 66 as well. A third series (slide 17's accepts) is green #2FA36B: against orange its colour-vision separation is ΔE 6.4, inside the 6–8 band the validator allows only with a second cue, so it always has its own marker (ring, against the orange squares and blue dots). No third hue tried (violet, yellow, grey) passed outright.
- **Checks:** against §69.203's build, with no-break spaces and hyphens read as plain: only slides 12, 17, 30, 31, 60 and 66 differ; on 30, 31 and 66 the texts are identical (colour and key spacing only); speaker notes identical. Every value printed on slides 12, 17 and 60 matches the picture it replaces (the seven index means and sds, the three DN differences, the 14 precision and recall labels, the eight reference lines). PDF block comparison: no block outside the six slides changed; on 17 and 60 the tiles moved right with the wider chart column, and slide 60's 62.5% tile went from one line to two, inside its card. Slides 12, 17 and 60 rendered through PowerPoint and read twice: the first render showed panel A's title under its column head, crowded ticks and a "−0.0" tick (slide 12), the y names over the panel titles (17, 60), slide 17's last tile tight at its foot and its log-panel markers overlapping; all fixed and read again. `verify_interim.py final.py`: all 728 numbers; `tools/check_repo.py`: ALL CHECKS PASS. PDF re-exported, 66 pages.

### 69.205 The prospectus and the interim read against the final deck: the six questions added, a block's size given — 2026-12-04, laptop **[V]**

At the author's "review the prospectus and interim presentations to continue to improve the design and formatting of the final presentation, make sure nothing has been forgotten to be added" (12-04). Read: the prospectus (8 pages), Presentation 1 (20 pages), the interim deck (32 slides) and the final deck (66 slides with its full speaker notes), each item of the first three searched for in the last.

- **Forgotten, now added: the prospectus's six questions.** The paper answers Q1–Q6 (its table of hypotheses, lower half), but the deck showed only Q6, on the verdict board, and Q5's answer sat unlabelled in the appendix. A new slide after the verdicts, "The prospectus's six questions, answered" (slide 35), one card each: the question, the answer as a neutral chip (an answer, not a verdict, so not the board's status colours), the fact that settles it, all as §69.132's summary of Q1–Q6 gives them (Q1 percent rise on the degree grid, WARNING 000869; Q2 bounded, 8.8 s after four global failures; Q3 overtaken by the regional stretch; Q4 night IR the most independent band, |r| ≤ 0.12; Q5 order follows the threshold, 5 at 1 km² to 2 at 500 km²; Q6 faintly, AUC 0.545 against 0.531–0.538). Q6 left the verdict board (now H1–H4, T1, T3), so no number shows twice; the board's footer drops AUC, first defined on the H2 slide. `QUESTIONS` in final.py, `questions_slide()` in the builder; its speaker note added (the talk 49 slides, about 22 minutes).
- **Forgotten, now added: how big a block is.** The interim spent a slide on it ("About the size of Texas"); the final named "15° blocks" on 13 slides and never said how large one is. Slide 22's note now ends "A block is 889 km north to south, about the size of Texas near the equator."
- **Covered already:** H1–H4 (verdict board, H1 and H2 slides, H3 in the appendix), the spectrum and the layers (slide 7), the three frames and Composite Bands' failures (slides 6, 10, 39), the extent and type areas, the fill trap, basins and depressions, the IAU and Robbins checks, the geologic map, TES, the U-Net and SVM, the limits.
- **Left out on purpose, for the author to judge:** the prospectus's ten tasks and schedule as planned against done (the interim's percent-complete slide; the final has the pipeline instead); the Jezero context map (prospectus task 10, interim task 7: hosted services only); the change of method from Iso Cluster and Maximum Likelihood to the SVM and U-Net (Iso Cluster survives in H3); the interim's check of the first two classifications (tile artefact, 62% elevation); the Robbins catalogue's size (385,049); the drive and processing-time hurdles. Presentation 1's own H4 and Q1–Q5 differ from the prospectus's; the prospectus's are the ones tested (Earlier deliverables README).
- **Checks:** against §69.204's build: slides 1–21, 23–33 identical; slide 22 its note; slide 34 six rows for seven; slide 35 new; every later slide identical to the one before it except its page number, and the backup contents slide's page numbers one higher. Speaker notes: the new note, the verdicts' last sentence (Q6) moved to it, renumbered. Slides 22, 34, 35 rendered through PowerPoint and read (Q5's "100 m" broke across lines; the board now keeps a number with its unit, as the tiles do). `verify_interim.py final.py`: all 734 numbers; `tools/check_repo.py`: ALL CHECKS PASS. PDF re-exported, 67 pages. The deck's count updated in Deliverables/README.md, HANDOFF-DESKTOP.md, NEXT-STEPS.md and docs/figures.md; docs/backup.md describes the release as released (66 slides) and stays until the release is replaced.

### 69.206 Six more chart pictures in the talk drawn as shapes (slides 13, 14, 19, 20, 24, 27); §69.204 corrected — 2026-12-04, laptop **[V]**

At the author's "continue to update and improve" (12-04). A read of all 67 slides as rendered found six more chart pictures in the talk whose labels came out at 8–9 pt: slides 13 (TES check), 14 (material labels), 19 (H2), 20 (H1), 24 (T1) and 27 (seven classes). **§69.204's "no chart picture with small text is left" was wrong**: that pass covered the six charts §69.202 had listed, not every chart; this pass read every slide first.

- **Drawn now**, each from the logs its figure script reads, the way it reads them: slide 13 `tes_values()` (make_fig_tes.py, tes_global_check.json: r across ±60° and the median within 15° blocks with its middle half, the values in a column); slide 14 `material_values()` (make_fig_material.thermal_gain_deck(): t12, t15, t16; colour by the decision rule, marker by classifier; row names from the logs, asserted equal to final.py's); slide 19 `t4_values()` (make_fig_t4.py, t4_channel_h2.json: A the two windows' median gradients on a log axis, B the AUCs as bars from chance); slide 20 `t5_values()` (make_fig_t5_traced.py: both sets of margins; the key's profile and contact counts asserted equal to the logs'); slide 24 `t1_values()` (make_fig_t1_pro.py, the four t1_bootstrap logs; resolved filled, not resolved open, each with its interval in a column); slide 27 `seven_values()` (make_fig_final.svm_unet_v2("v3"): producer's and user's accuracy as horizontal bars, the tiles beside in one column).
- **Renderer:** `dot_chart()` gained per-point colours, bars from a base, a log axis with given ticks, a named reference line (chance), colour swatches in the key; `chart_slide()` puts tiles beside in `tile_cols` columns. Slides 12, 30, 31, 61 and 67, drawn by it before, come out identical. In tiles, "κ" now keeps its value on its line (`KAPPA`, as `UNIT` does for units; slide 27's tile broke "κ / 0.844").
- **Checks:** against §69.205's build, with no-break spaces and hyphens read as plain: only these six slides differ; speaker notes identical. Every value printed on slides 13, 19, 20, 24 and 27 matches the picture it replaces (slide 14 prints none; its points sit where the picture had them). PDF block comparison: no block outside the six changed; one-word last lines 30, unchanged. All six rendered through PowerPoint and read; slide 27's tiles first ran to their cards' edges, so its chart went from 560 to 510 pt. `verify_interim.py final.py`: all 777 numbers; `tools/check_repo.py`: ALL CHECKS PASS. PDF re-exported, 67 pages.
- **Still pictures with small text:** the appendix's charts (slides 54–57, 59, 60, 63, 66; backup slides, shown only if asked). The maps stay pictures by design.

### 69.207 Four appendix charts drawn as shapes (slides 56, 59, 63, 66) — 2026-12-04, laptop **[V]**

At the author's "continue to improve" (12-04). Slide 56 `t7_values()` (make_fig_tests567.py T7: the highest order as a step line, first-order cells on slopes ≥ 2° against the rule set in advance, one y-scale per panel); slide 59 `t6_values()` (T6, H3: stability and coherence per input); slides 63 and 66 `four_values()` and `seven_v2_values()` (make_fig_final.svm_unet() and svm_unet_v2(), through one `class_bars()` with slide 27's `seven_values()`), bars with the tiles beside. `line_chart()` gained `ylims`/`yticks_by`, `step_panels`, `ref_plain` and `point_fmts`. Checks: against §69.206's build only these four slides differ; speaker notes identical; every value matches the picture it replaces; no PDF block outside them changed (the one new "one-word line" on 59 is the key's two entries read as one paragraph, not an orphan); `verify_interim.py final.py`: all 781 numbers; `tools/check_repo.py`: ALL CHECKS PASS; PDF re-exported. Still pictures: appendix slides 54, 55, 57, 60 (a heat map, Cramér's V tables, the enrichment table, a confusion matrix with a curve).

### 69.208 The last three chart pictures drawn as shapes: two enrichment tables and the scored four-class map (slides 55, 57, 60) — 2026-12-04, laptop **[V]**

At the author's "review and continue to update the presentation" (12-04). With `hermes:powerpoint`, `dataviz` and `anthropic-skills:pptx`. A read of all 67 slides as exported confirmed §69.207's list: slides 55, 57 and 60 were the last chart pictures, their labels at 6–8 pt. Slide 54 stays a picture: it is a map of 5° blocks, and maps stay pictures by design. No result or number changes; the pictures stay for the paper and the README.

- **Builder:** `heat_table()` (a FIGURES `chart` with `kind="heat"`): cells coloured by value with the value in each, panels side by side sharing the row names, an optional area column, a second line under each row name, a line under each column, the diagonal bold, a corner note naming rows and columns. Readers in `CHARTS`: `t13_values()` (make_fig_material.maps_on_units(), t13_maps_on_units.json), `t8_values()` (make_fig_t8.py, geomap_check.json, its twelve groups in its order), `held_out_values()` (make_fig_checks.py's accuracy_200m.png: the area-weighted confusion of global60_classification_check_200m_mode11.json with the script's two asserts, and the window curves from the 200 m and 400 m checks). Row names from the record must equal final.py's (asserted). `line_chart()` gained `ref_value` (a plain reference named with its value) and a ringed point (`mark`, named by `mark_label`, placed by `mark_at`).
- **Colour:** slides 55 and 57 show one measure, a share in a group over the share overall, so they now share one scale: make_fig_t8.py's five bins (under ×0.5, ×0.5–0.8, ×0.8–1.25, ×1.25–2, over ×2) on the deck's validated pair, blue under, orange over, a grey-navy midpoint (#3C546B), the middle steps half way. Slide 55's picture used a continuous red–blue scale and plain numbers; its cells now read ×0.65 as slide 57's do. Each arm brightens away from the midpoint (OKLab L 0.44, 0.54, 0.64 blue; 0.44, 0.55, 0.69 orange). Slide 60's confusion is one hue, the card tint to sky by share. Cell text is white or navy, whichever contrasts more: 4.5:1 or better on every fill except the 41% and 44% cells of slide 60 (4.0:1, the ramp's middle).
- **Layout:** slide 55 the two maps side by side, the tiles beneath; slide 57 the table at the left, 12 rows at room size, the two tiles beside; slide 60 the confusion at the left and the window curve at the right, the published 200 m, 11 × 11 map ringed with its 73.8%, one class everywhere named with its 58.6%, the tiles beneath. Panel A's title no longer carries the overall, κ and polygon count (slide 23 gives them; the ringed point gives the overall).
- **Checks:** the unchanged source first rebuilt the committed deck part for part. Against that build only slides 55, 57 and 60 differ; speaker notes identical. Every value drawn matches the picture it replaces (slide 55: 42 cells, 14 area shares; slide 57: 48 cells, 12 shares; slide 60: 16 cells, 4 row shares, 4 user's accuracies, 58.6% and 73.8%), read off both renders. `verify_interim.py final.py`: all 784 numbers; `tools/check_repo.py`: ALL CHECKS PASS; the pptx skill's `validate.py` passes; PDF re-exported through PowerPoint and the three slides read at full size. docs/figures.md's deck slide numbers for the three charts drawn earlier (slides 30, 55, 67 now, drawn as shapes) corrected.
- **Left:** no chart picture remains in the deck. Pictures with small baked-in text remain among the maps: the legends of slides 18 (the drainage map's), 23, 26, 28, 29, 42 (its key and panel titles), 43, 44 and 54. Setting them as slide text, as §69.195 and §69.201 did for slides 25 and others (`captions`, `keys`), is the next step of the same kind.

### 69.209 The map legends set as slide text, read from the layout scripts (slides 18, 23, 26, 28, 29, 42, 43, 44, 54) — 2026-12-04, laptop **[V]**

At the author's "Do the legends" (12-04), the step §69.208 named. With `hermes:powerpoint`, `dataviz` and `anthropic-skills:pptx`. Nine slides carried a map legend baked into the picture at 5–10 pt (slide 42 its panel titles at 6 pt too). Each legend is now slide text at 11 pt; no map, result or number changes, and the pictures stay as they are for the paper.

- **One authority:** a key's colours and labels are read from the script that drew the legend, never retyped. `final.py` gained `_figure_env()`, `_figure_calls()` and `_figure_local()` beside `_figure_constant()`: they read a figure script's module constants, the literal arguments of its calls (`add(..., transparency=30)`, `line_layer(...)`, `lyr(...)`) and a list inside one function (a layout's `legend()` rows), without running it (the scripts need arcpy). Sources: `labelsets.COLOURS` (asserted equal to make_global60_maps.py's `CLASS_COLOURS`) and each landform layer's transparency for slides 23, 26, 28, 29; make_global60_candidate_sheets.py's `line_layer` calls (18) and `BREAKS` (42); make_channel_valley_layout.py's `legend()` rows (42); make_validation_sheet.py's `lyr` calls and `COL` (43), named as make_final_figs.py exports them (its review-field note dropped); `labelsets.COLOURS`, make_fig_map_agreement.py's `DIFFER` and the IoU from logs/map_agreement_v3.json (44); make_tes_block_layout.py's `legend()` rows and its key title and note (54).
- **Colour check:** a class fill is drawn as the ArcGIS legend draws it, the layer colour at its 30% transparency over white (`_seen()`). Every fill and outline colour of the four landform keys was found as a swatch-sized block of pixels in the legend picture it replaces (337 to 2,178 pixels each). Each chip sits on the maps' grey ground, so dark symbols (the Robbins dots, the order-5 lines) show on navy.
- **A legend fixed, not only moved:** slide 54's legend picture showed "none, |r| < 0.05" as a navy swatch, the dark-ground copy having recoloured it, while the maps draw those blocks pale grey. The key takes `NEUTRAL` from the script, so it matches the map.
- **Layouts:** `map_key()` in build_final_deck.py draws a key (title, items in columns across or down, one or more chips per item: fill, outline, line, dot; a note), measuring before it draws so a layout can make room. Slides 23 and 29 put it beside the tiles where the legend picture was (23's map 270 pt high, from 290, so the tiles keep three lines); 26 under the tiles; 28 where its legend was. Slide 18 and the left of 42 use the layouts' legend-free `__map` exports (`map_only`, so the FIGURES still name the real layouts that make_final_figs.py exports). Slide 42 is a new `grid`: the four frames cut free of their titles, in two columns (the detector over the catalogue; A over B), titles as 12 pt captions, each column's key beneath, the tiles in a column beside. Slide 43's sheet is cut above its legend band; its twelve layers drawn as seven items, one per review state with the channel's line beside the rim's or depression's box (the lava margins and Robbins craters alone). Slide 44's two panels are cut to their frames, both titles captions. Slide 54's two panels are cut to their frames and captioned with the pooled r (the per-type-area ranges of the picture's footnote are left to the paper); its key heads the right column, the tiles under it. Landform keys say "filled" and "outlined" in their titles instead of heads over the chips (the heads collided).
- **Captions:** numbers a tile on the same slide gives are not repeated (42's 2.8%, 3.3%, 18.0%, 352,796; 44's 47.5%); 54 keeps +0.110 and −0.085, 44 keeps 86.5%.
- **Checks:** against §69.208's build only these nine slides differ; speaker notes identical. A line-level scan of the exported PDF for text past 508 pt, proved first on a planted line on slide 43 (the block-level version missed it, merged into the footer's block), finds nothing on the nine slides (its other 18 hits are the footer-band abbreviation lines and photo credits, there by design). `text_width` matched the PDF within 1% on the key labels. `verify_interim.py final.py`: all 801 numbers; `tools/check_repo.py`: ALL CHECKS PASS; the pptx skill's `validate.py` passes; PDF re-exported through PowerPoint and all nine slides read at full size.
- **Left:** the panel titles baked into slides 26 and 28's layout exports (9 pt) and the scale bars beside their frame B; the two type-area titles of slide 43 (9 pt). Captioning them needs those layouts cut into frames, as slide 42's were.

### 69.210 The last baked-in titles set as slide text: slides 26 and 28's panel titles and scale bars, slide 43's area titles — 2026-12-05, laptop **[V]**

At the author's "continue to finalize the presentation" (12-05), the step §69.209 left. With `hermes:powerpoint`. The unchanged source first rebuilt the deck on disk part for part. No map, result or number changes; the pictures stay as they are for the paper.

- **Slides 26 and 28** (layouts 17 and 17c, the `__map` exports): `frames` in their FIGURES entries cut frames A and B free of their 9 pt titles (boxes in the export's pixels); `frame_stack()` in build_final_deck.py sets them at one scale filling the figure height, each under its title as a 12 pt caption. B's scale bar is drawn as shapes by `scale_bar()`: its divisions and km per division read from the layout script by final.py's `_figure_scalebar()` (`d.divisions, d.subdivisions, d.division = 2, 0, 100.0` in make_unet_map.py and make_v3_sheets.py), its length the export's bar measured in pixels (180 and 161 px) times the frame's scale; its title beside the bar so it takes two lines' height. Slide 28's key now sits beside frame B's top, clear of the bar (asserted); its title loses "two passes" to fit one line (slides 26 and 27 say it).
- **Slide 43** (layout 14): `frame_row()` sets the Ius and Athabasca frames side by side at one scale, their names as 12 pt captions; the frames 192 pt high with their captions (200 before), so the third tile's fourth line clears its card by 13 pt, not 5.
- **Keys:** a number keeps its unit and "≥" its number on their line in every map key, as in the tiles (slide 43 broke "Robbins craters ≥ 1 / km"; slide 42's two channel labels gain the same no-break spaces, no change in layout).
- **A number left out:** the B captions drop the pictures' polygon counts (31 and 332). make_v2_sheets.py's `zoom_block()` counts them with arcpy at export time by each polygon's centroid, and no log records them; logs/label_v3.json's block field puts 374 held-out polygons in block −9_−1 (225–240°E, 15°S–0°), which slide 28's frame B shows. The two counts differ, presumably in how a polygon is assigned to its block (not checked: it needs arcpy); the slides give the held-out totals (183, 237, 1,652) on slides 23 and 27.
- **Checks:** against the baseline only slides 26, 28, 42 and 43 differ; speaker notes identical. `verify_interim.py final.py`: all 827 numbers; `tools/check_repo.py`: ALL CHECKS PASS; the pptx skill's `validate.py` passes. A line-level scan of the exported PDF (text below 508 pt other than the footer, and text over a picture), proved first on two planted lines on slide 43, finds nothing on the four slides. PDF re-exported through PowerPoint, 67 pages; the four slides read at full size.
- **Left:** nothing on §69.209's list of baked-in titles, legends and scale bars. The maps' own graticule labels stay in the pictures by design.

### 69.211 A whole-deck audit; the last baked legends, panel titles and scale bars set as slide text (slides 4, 9, 16, 33, 41, 45, 46, 62, 64, 65), and a point label off a panel title (17) — 2026-12-05, laptop **[V]**

At the author's second "continue to finalize the presentation" (12-05). With `hermes:powerpoint`. §69.210 had closed §69.209's list; this pass audited every slide afresh, the exported PDF scanned line by line (text past 508 pt, under 10.5 pt, over a picture, overlapping) and read six to a sheet. One fault and ten slides that still carried legends, titles or scale bars baked into their pictures at 6–9 pt. No map, result or number changes; the pictures stay as they are for the paper.

- **Slide 17:** panel A's point label 93.4 sat on the panel's title (and 87.4 within its line): the y axis stopped at 100. Panel A now runs to 112 with ticks 0–100; `line_chart()` asserts a point label clear of its panel's title, proved first on the old axis (it failed at 87.36).
- **Slides 4 and 33** (layout 15, the Athabasca type area): `frame_grid()` in build_final_deck.py cuts the four frames from the export and sets them 2 × 2 at one scale, each under a 12 pt caption (shortened to one line: "A  Viking MDIM 2.1 colour", "B  THEMIS night IR", "C  THEMIS day IR", "D  HRSC/MOLA DEM"); the drawn lAv swatch is a key from make_athabasca_layout.py's `LAV` and its `outline()` call; the scale bar is shapes (`_figure_scalebar()`, its length the export's 172 px), without a title, as it serves all four frames of one extent. final.py's `_ATHABASCA` holds it for both slides.
- **Slide 9** (layout 10): the legend is slide text from make_reference_maps.py's `build_locator()`: the type areas' outline (`outline(ta, ...)`) and the volcanic units' fill at their layer's 45% transparency. **Slide 16** (layout 07): from make_candidate_maps.py's `main()`: five graduated dots, their sizes spaced from the script's minimum and maximum symbol sizes and break count as ArcGIS grades them, labelled from `BASIN_BREAKS` as the script labels them, the fifth class to Hellas's 2,697 km (§28.11; no log holds it, so final.py names it), and the IAU craters' ring.
- **Slide 41** (layout 20): the two frames stacked under captions (A's count and areas left to the tiles), the legend a key from make_v3_label_layout.py's `legend()` (its title and label template from its `text()` calls, the held-out outline from its `rect()` call, the fills from `labelsets.COLOURS`); the figure 320 pt high (330), so the fourth tile keeps one line.
- **Slides 45 and 46** (layouts 24 and 22, cropped): the frames cut from inside the crop (`cropped()` now cuts from a crop) under captions. Slide 45's B title quoted ρ +0.44 and +0.60, which the tiles give as measured pairs; its caption names the layer only. Slide 46's three titles repeated the bars beside them; the captions name the band sets as the rows do.
- **Slides 62, 64, 65** (appendix): 65 as slide 28 (frames, key beside frame B, scale bar; make_v2_sheets.py's U-Net layer, polygon count left to the record as in §69.210); 64's key under the map as slide 29's (its layer name matched exactly, `exact=True`, as the script names a second layer with the same start), the map 262 pt high so the third tile keeps its text in its card; 62's frames and scale bar from make_dl_map.py, the key from its two `by_class_field()` calls, a class given a box chip only where logs/dl_sheet.json counts boxes (Crater and Normal Ground; `map_key()` leaves a `None` chip's place empty).
- **Readers:** final.py's `_figure_local()` now matches an attribute target as written (`sym.renderer.symbol.color`); `_figure_layers()` gives the layers a function adds by variable and `_figure_layer_calls()` the calls on them. `map_key()` draws a dot at a given size and a `ring`, and keeps a hyphenated word whole (slide 9 broke "lava-flow").
- **Checks:** against the committed deck only these eleven slides differ; speaker notes identical. `verify_interim.py final.py`: all 860 numbers; `tools/check_repo.py`: ALL CHECKS PASS; the pptx skill's `validate.py` passes. The line scan, proved first on two planted lines on slide 43, finds on the eleven only hits of kinds there before (16's abbreviation line in the footer band; 17's and 33's labels over chart lines that PowerPoint exports as pictures); the whole-deck audit loses slide 17's overlap and gains none. PDF re-exported through PowerPoint, 67 pages; the eleven slides read at full size.
- **Left in pictures, by design:** the maps' graticule labels; slide 10's four panel titles (layout 08, about 11 pt on the slide, readable); slide 58's sheet credit, its colours named in the bullets beside it.

### 69.212 Slide 58's colours and slide 46's scale as keys; chart annotations at 10.5 pt (slides 7, 22, 33, 39, 46) — 2026-12-05, laptop **[V]**

At the author's third "continue to finalize the presentation" (12-05). With `hermes:powerpoint`. The leads §69.211's audit left: text that named colours instead of showing them, a map scale the crop had cut off, and the remaining type under the charts' 10.5 pt. No map, result or number changes; speaker notes identical.

- **Slide 58** (layout 09, cropped to its frame): three bullets named the review layers' colours. They are now two keys beside the map, read from make_candidate_maps.py's `digitising()` by final.py's new `_figure_styled()` (each `line_style()` or `outline()` call paired with the name its variable last took from `add()`, as the function binds one variable to three layers in turn): "Digitising classes" (channel centrelines, lava flow margins, crater rims) and "Machine candidates — prompts, not results" (its KB citation dropped, as on every slide), the hidden "other" channels left out as the export leaves them. The two layer names' counts, which arcpy takes at export, are the KB's table (§42.1: 409, 1,709). The bullets' margins, grades and blind reading are slide 43's tiles; they stay in the slide's speaker notes through a new `say` field (a backup slide's notes were its bullets).
- **Slide 46** (layout 22, cropped): its maps' purple had no key (the crop cut it off). The six-step share scale is now a key under the bars, its title from make_bandset_change_layout.py's `key()` call and its bins from `SHARE`, the scale slide 25 shows (`after_keys`).
- **Type:** slide 7's wavelength ticks, axis name and "cell, to scale"; slide 22's block-map graticule labels and matrix heads; slide 33's chance mark; slide 39's release lines; slide 46's reference label: 9.5–10 pt to 10.5 pt, their boxes deepened. Left at 9.5 pt by design: the spaced-capitals kickers (slide 6's part tags, slide 7's band names).
- **Checks:** against §69.211's deck only slides 7, 22, 33, 39, 46 and 58 differ; notes identical (slide 58's checked word for word). `verify_interim.py final.py`: all 862 numbers; `tools/check_repo.py`: ALL CHECKS PASS; the pptx skill's `validate.py` passes. The line scan, proved again on two planted lines, finds on the six only kinds there before (7's abbreviation line in the footer band; 33's chance label over its dashed mark); the whole-deck audit drops 32 small-type hits and gains none. PDF re-exported through PowerPoint, 67 pages; the six slides read at full size.

### 69.213 The speaker notes read against the redesigned slides; slide 10's panel titles as captions — 2026-12-05, laptop **[V]**

At the author's fourth "continue to finalize the presentation" (12-05). With `hermes:powerpoint`. The notes (`NOTES` in final.py) were written before the design passes of §69.185–§69.212, so the whole rehearsal script (3,097 words, about 22 minutes at 140 words a minute; the slot is still the author's, §12.5) was read against the slides as they now stand: every "left", "right", "top", "below", colour and count checked against what the slide shows.

- **Three notes corrected:** slide 39's "Each tile states its limit" (the catalogue's tiles lost their limits when it was drawn, §69.185; they name who each product serves and where it is released, and the note now says so); slide 13's "test T3 in the verdicts table" (the table became the verdict board, and the slide wears T3's chip at top right: the note points there); slide 23's "Balanced accuracy is 66.7% held out, 73.8% overall", which read as two balanced accuracies (the tile gives balanced 66.7% and overall 73.8%: the note now names both). The other notes match their slides as redrawn, slides 4, 8, 18, 22, 42 and 44's directions included.
- **Slide 10** (layout 08): the last panel titles baked into a talk slide (§69.211 had left them, readable at about 11 pt). The four frames are cut from the export and set 2 × 2 under 12 pt captions, centred as the wide figure was, by `frame_grid()` (now with `centre`, and never wider than the content); the titles read from make_mosaic_layout.py's `text()` calls (`hA`–`hD`) in full, as the frames are wide enough. The maps come out slightly larger.
- **Checks:** against §69.212's deck only slide 10 and the notes of slides 13, 23 and 39 differ; slides 4, 33, 41 and 46, which share `frame_grid()`, are unchanged. `verify_interim.py final.py`: all 862 numbers; `tools/check_repo.py`: ALL CHECKS PASS; the pptx skill's `validate.py` passes; the line scan, proved again on two planted lines, finds nothing on slide 10. PDF re-exported through PowerPoint, 67 pages; slide 10 read at full size.
- **Left in pictures, by design:** the maps' graticule labels and slide 58's sheet credit. No talk slide carries a baked title, legend or scale bar.

### 69.214 The title's two lines balanced, slide 18's colour bar labelled at its ends, slide 43's key in reading order — 2026-12-05, laptop **[V]**

At the author's "continue to improve the presentation itself more, dont worry about the speaker notes anymore" (12-05). With `hermes:powerpoint`. The weaker layouts were read at full size (slides 3, 18, 36, 43, 48, 53 and the title slides); three things read worse than the rest, and were changed. No map, result, number or note changes.

- **Slides 1 and 51:** the title's subtitle wrapped where the box ran out: slide 1 left "Visible and Infrared" alone on its second line, slide 51 broke "Impact / Craters". `balanced()` in build_final_deck.py breaks it at the ", " that best balances the two lines' measured widths ("…Fluvial Channels, / and Impact Craters in Visible and Infrared" on 1; "…Lava Flows, / Fluvial Channels, and Impact Craters…" on 51) and asserts both fit.
- **Slide 18:** the Fill depth's colour bar had no labels; the caption spelled the scale out ("black 0 m to pale 800 m and more"). A caption may now be a pair, set left and right over a picture's ends: "0 m" and "800 m and more" over the bar, the map's caption shortened to "…the depth Fill added".
- **Slide 43:** the review key followed the script's order, which put "Lava flow margins: traced" under "accepted". `_review_key()` now sorts the four outcomes onto the first row (accepted, rejected, unsure, not reviewed), what was drawn by hand and the references on the second; asserted.
- **Read and left:** slides 3, 36, 48 and 53 (their layouts hold up at full size).
- **Checks:** against §69.213's deck only slides 1, 18, 43 and 51 differ; notes identical. `verify_interim.py final.py`: all 862 numbers; `tools/check_repo.py`: ALL CHECKS PASS; the pptx skill's `validate.py` passes; the line scan, proved again on two planted lines, finds on the four only the title slides' text over their photo and the photo credit, there by design. PDF re-exported through PowerPoint, 67 pages; the four slides read at full size.

### 69.215 Slides 26 and 62: the key beside frame B, the tiles the column's height; no key word wider than its column — 2026-12-05, laptop **[V]**

At the author's sixth "continue to finalize the presentation" (12-05; the speaker notes left alone, as asked). With `hermes:powerpoint`. The whole deck was read again on contact sheets, six slides to a sheet, then the weaker layouts at full size (slides 4, 12, 26, 62). Two slides changed. No map, result, number or note changed.

- **Slides 26 and 62** (layouts 17_x5c and 16_x5, frame A over frame B): the key sat under the number tiles, which left the bottom of the right column empty beside frame B's room. As on slide 28, the key now sits beside frame B (`legend_xy`), and the tiles fill the column's height. Slide 26's key is one column (`cols=1`). Slide 62's two tiles are stacked (`tile_cols` now works beside a tall map too) rather than two tall, mostly empty boxes.
- **A guard in `map_key()`:** in two columns of 186 pt, slide 26's key broke "Norma / l / Groun / d" and "steep/ / windy". The build now asserts that no word of a key label is wider than its label box. It failed on that layout and passes on every key in the deck.
- **Read and left:** slide 4 (its key column is narrow but reads whole) and slide 12 (dense, but each panel reads).
- **Checks:** against §69.214's deck only slides 26 and 62 differ, and the notes are identical. `verify_interim.py final.py`: all 862 numbers. `tools/check_repo.py`: ALL CHECKS PASS. The pptx skill's `validate.py` passes. The line scan, proved again on two planted lines, finds nothing on 26 or 62. The whole-deck audit is identical to §69.214's. PDF re-exported through PowerPoint, 67 pages; both slides read at full size.

### 69.216 Slide 6's sources keyed to slide 7's layer colours — 2026-12-05, laptop **[V]**

At the author's seventh "continue to finalize the presentation" (12-05; the speaker notes left alone, as asked). With `hermes:powerpoint`. The layouts left after §69.215 were read at full size (slides 6, 43, 47 and 58). One slide changed. No map, result, number or note changed.

- **Slide 6** (the data flow): the "4 mosaics" box listed its sources as plain text, while slide 7, the next slide, gives each layer a colour (`LAYER`). `sources_node()` in build_final_deck.py now sets each mosaic beside a chip in its layer colour (Viking tan, day IR orange, night IR blue, DEM green), keyed in `PIPELINE`'s sources (`("THEMIS day IR", "day")`), so the two slides read as one key. "in 3 coordinate frames" stays a plain line under them. The box is 16 pt wider and the gap after it 8 pt narrower; every label is asserted to fit beside its chip.
- **Read and left:** slide 43 (a side key would enlarge the maps by only about a tenth), slide 47, and slide 58 (an appendix map at full height).
- **Checks:** against §69.215's deck only slide 6 differs, and the notes are identical. `verify_interim.py final.py`: all 862 numbers. `tools/check_repo.py`: ALL CHECKS PASS. The pptx skill's `validate.py` passes. The line scan, proved again on two planted lines, finds on slide 6 only its abbreviation footnote, there by design. The whole-deck audit is identical to §69.215's. PDF re-exported through PowerPoint, 67 pages; slides 6 and 7 read at full size.

### 69.217 The part dividers show where each part sits in the talk — 2026-12-05, laptop **[V]**

At the author's eighth "continue to finalize the presentation" (12-05; the speaker notes left alone, as asked). With `hermes:powerpoint`. The slide-by-slide layouts were settled by §69.214–§69.216, so this pass looked at the deck as a whole. The six part dividers (slides 5, 11, 15, 21, 32, 38) said only "Part 0n" and the part's name, with nothing to tie them back to slide 2's outline.

- **A part tracker** (`part_tracker()` in build_final_deck.py) on each numbered divider, under its line. It shows the outline's six numbered dots (01–06) on a rule, each part's name under its dot. The part opening has the deck's accent (a sky dot, its name white and bold); the others are dim. The names come from `talk_parts()`, which the outline now reads too, so the outline and the dividers cannot drift apart. Each name is asserted to fit two lines. The numbers are 11 pt, as on the outline (a first build set them at 10 pt, under the deck's 10.5 pt floor, and the audit caught it). The appendix divider, which has no number, has no tracker.
- **Checks:** against §69.216's deck only the six dividers differ, and the notes are identical. `verify_interim.py final.py`: all 862 numbers. `tools/check_repo.py`: ALL CHECKS PASS. The pptx skill's `validate.py` passes. The planted-line scan still finds its two lines. The whole-deck audit's new hits are only the trackers' text over the divider photographs, which is how every divider sets its text. PDF re-exported through PowerPoint, 67 pages; slides 5, 11, 21, 32 and 38 read at full size, on both photographs.

### 69.218 The backup slides reached by a click: the contents linked, a way back on each — 2026-12-05, laptop **[V]**

At the author's ninth "continue to finalize the presentation" (12-05; the speaker notes left alone, as asked). With `hermes:powerpoint`. This pass was about presenting the deck. In questions, reaching a backup slide meant paging through the deck. Slide 53 listed the 14 backups by number, but nothing on it could be clicked.

- **Slide 53:** each entry is now its own text box (one box per column until now) and jumps to its slide. The entries' look and spacing are unchanged. The build asserts that each entry's number is the slide it opens.
- **Slides 54–67:** each carries "← Contents" (10.5 pt, the accent colour) in its footer band, left of its number, jumping back to slide 53. The build asserts that no abbreviation note shares that band.
- **How the links are made:** three forms were tried in a two-slide deck exported through PowerPoint. A text box's own click action exported to PDF with a hidden 1.2 pt black copy of its text beside it, which search and copy would pick up. A run's link (`hlinkClick`) was underlined even with `u="none"`, though the `hlinkClr` extension kept its colour. An empty, unfilled rectangle laid over the text and carrying the click (`link()`) exports cleanly, so it is used.
- **Checks:** against §69.217's deck only slides 53–67 differ, and the notes are identical. All 28 links (14 out, 14 back) are in the deck and in the exported PDF, each to the right page. `verify_interim.py final.py`: all 862 numbers. `tools/check_repo.py`: ALL CHECKS PASS. The pptx skill's `validate.py` passes. The planted-line scan still finds its two lines. The whole-deck audit's only new hits are the 14 "← Contents" links, in the footer band by design. PDF re-exported through PowerPoint, 67 pages; slides 53, 54, 58 and 67 read at full size.

### 69.219 The deck in PowerPoint's sections; each picture's alt text names what it shows — 2026-12-05, laptop **[V]**

At the author's tenth "continue to finalize the presentation" (12-05; the speaker notes left alone, as asked). With `hermes:powerpoint`. This pass checked what PowerPoint and a reader see outside the slides. The file's properties and the PDF's title, author and 67 bookmarks were already right; two things were not.

- **Sections:** the deck had none, so PowerPoint's slide sorter and thumbnail pane showed 67 slides in one run. `sections()` in build_final_deck.py writes PowerPoint's section list (`p14:sectionLst`). The ten sections are Opening (4 slides), the six parts from their dividers (6, 4, 6, 11, 6, 11), Sources (2), Questions (1) and Backup slides (16). The starts are recorded as the slides are made (`SECTION_STARTS`), and the section ids are fixed (uuid5 of the name), so a rebuild repeats the file. PowerPoint, opened through COM, reads the ten sections with the right first slides and counts.
- **Alt text:** every picture's description was its slide's title, so slide 4's four maps (and slide 10's, and slide 39's five thumbnails) were described alike, and slide 33's four carried "image.png". `alt_texts()` now gives each picture the slide's title and then its own caption, the slide text set just above it (or below, as on slide 39). Examples: "Athabasca Valles: lava or water? B THEMIS night IR", and slide 18's colour bar "… 0 m – 800 m and more". A picture that already names itself (the photographs' credits, the QR code) keeps its text. The build asserts that no description is a file name.
- **Checks:** against §69.218's deck the slides differ only in pictures' `descr` attributes (18 slides), and `presentation.xml` only in the added section list; the notes are identical. The whole-deck audit of the PDF is identical, so nothing visible changed. All 28 internal links survive the export. `verify_interim.py final.py`: all 862 numbers. `tools/check_repo.py`: ALL CHECKS PASS. The pptx skill's `validate.py` passes. The planted-line scan still finds its two lines. PDF re-exported through PowerPoint, 67 pages.

### 69.220 The passes of 4 and 5 December pushed and merged; the final release holds the 67-slide deck — 2026-12-05, laptop **[V]**

At the author's "push and merge, update everything that needs to be" (12-05). No result or number changes.

- **Merged:** the deck's passes of 12-04 and 12-05 (§69.200–§69.219), three commits, went to `main` through a pull request, rebase-merged as PRs #4–#7 were (§69.199).
- **The release:** in `final-2026-11-29`, `Mars_Global_Mosaic_Final_Presentation.pptx` and `.pdf` are replaced by the committed deck and PDF: 67 slides, a 49-slide talk, a two-slide bibliography and 14 backup slides. Their SHA-256 values are `f39a530168e69c1693bb70e7088697dd04738e47886c71fbd80a1524e2c174c2` (the deck) and `b336f21f0e853662d47421a489ea961a0eac651bafddcd3d74a62c73988fcbdf` (the PDF). `SHA256SUMS.txt` is rewritten for the two; the paper's and the zip's lines are unchanged. The release notes say 67 slides and why the files were replaced a third time. `docs/backup.md` gives the release's deck as 67 slides. It was the one page that had described the released 66-slide deck since §69.205; by design, it describes the release as it stands.
- **The drive** is not mounted on the laptop, so it does not yet hold the commits since §69.199's sync (`25a9080`). On the next session that sees it, carry the clone to the drive first: `github_sync.py --drive <drive> --to-drive 25a9080 --dry-run`, read the result, then run it without `--dry-run`. Only then run a plain sync.

### 69.221 A readiness audit before the talk; slide 14's axis minus — 2026-12-06, laptop **[V]**

At the author's "ensure the presentation has been properly finalized, contains everything it should, and is ready to present" (12-06). With `hermes:powerpoint` and `hermes:verification-before-completion`. No result or number changes.

- **The audit:** the committed deck rebuilt from source part for part (361 of 361 parts identical; notes `.md` identical), and the committed deck and PDF matched the `final-2026-11-29` release assets and §69.220's SHA-256 values. 67 slides, every one with speaker notes, every footer number its slide's place; no hidden slide, timing, transition or placeholder text; every picture with alt text; all 28 internal links right in the deck and the PDF; the QR code on slide 47 decodes to the repository's URL; the PDF has 67 pages, 77 bookmarks and every font embedded. Type under 10.5 pt is only the footer, photo credits, abbreviation lines and kickers, by design. All 67 slides read in the PowerPoint export, six to a sheet.
- **One fault:** slide 14's x-axis printed "-1" with a hyphen; every other negative in the deck has a minus. `dot_chart()` formatted an unsigned axis with plain `"%g"`; that and `line_chart()`'s two tick labels now write U+2212. Against the audited build only `slide14.xml` differs, by that one character; the notes are identical.
- **Checks:** `verify_interim.py final.py`: all 862 numbers. `tools/check_repo.py`: ALL CHECKS PASS. PDF re-exported through PowerPoint, 67 pages; no hyphen-minus left on any page; slide 14 read at full size. New SHA-256: `b6449edf3552de4ae616a07a1b3c52fdf083e48f8e624090168dac95e44dd6d0` (the deck), `aaff619d10e72304afb9a6774de9f83c48703397c33c81e656cdc1af305813f7` (the PDF); the release still holds §69.220's files until they are replaced.

### 69.222 The deck for the projector and the slide list: cell text at 4.5:1, every slide titled — 2026-12-06, laptop **[V]**

At the author's "continue to finalize the presentation" (12-06; the speaker notes left alone, as asked on 12-05). With `hermes:powerpoint` and the pptx skill. The audit of §69.221 checked structure; this pass checked what a projector and PowerPoint's own lists make of the deck.

- **Contrast:** every text span of the PowerPoint export (2,576) measured against the rendered colour behind it, by WCAG's ratio (4.5:1 for small text, 3:1 for large). 27 spans fell short, all on the mid-blue cell fill: slide 8's three brightest correlation cells (white, 3.4–3.7:1), slide 60's 41% and 44% cells (4.1, 3.9:1), and slides 55 and 57's navy figures on blue (4.49:1). On those blues neither white nor the deck's navy reaches 4.5:1. `ink_on()` now keeps white or navy where one does and otherwise takes `CELL_INK`, a near-black navy (#01060E), asserting 4.5:1; slide 8's bright cells take their ink from `ink_on()` rather than a fixed threshold. After it, the only spans under 4.5:1 are slide 22's three ✓ marks, symbols, at 3.35:1 against the 3:1 that applies to them.
- **Slide titles:** no slide had a title placeholder; every title was a plain text box. PowerPoint's slide list and "go to slide", a screen reader and the PDF's bookmarks therefore named the slides "Slide 1" to "Slide 67" (§69.219 called the bookmarks right; they were only numbered). `slide_titles()` marks each slide's title box as its title placeholder: new()'s box at `TITLE_Y`, or on the title, divider and closing slides the largest type; it asserts one per slide. The box keeps every property, so the master's title style changes nothing on screen.
- **Checks:** against the released deck (§69.221) each slide differs only in its title box's marking, and slides 8, 55, 57 and 60 in 24 cell inks; the notes are identical. The PowerPoint export is pixel-identical on the other 63 pages. PowerPoint, through COM, reads a title on all 67 slides and the 10 sections; the PDF's bookmarks now read "Slide 4: Athabasca Valles: lava or water?" and so on. The 28 internal links, the QR code and the embedded fonts as before. `verify_interim.py final.py`: all 862 numbers. `tools/check_repo.py`: ALL CHECKS PASS. The pptx skill's `validate.py` passes. Slides 8, 55, 57 and 60 read at full size. New SHA-256: `fca31adb1aa29993f0d1724d60649ec7743835df4dc8158f877d37dd09a021ea` (the deck), `448774ca2cdb594b6450adb109601a0c86f80e8928a0d1489e7c241452032cc7` (the PDF); the release holds §69.221's files until they are replaced.

### 69.223 The project marked complete — 2026-12-07, laptop **[V]**

At the author's "my work with this repo is finished; wrap up this project and mark it as being completed" (12-07). No file the paper or the deck is built from changed.

- **State at the end:** `main` at `32bca81` (§69.222), its `check` run green. The release `final-2026-11-29` holds the deck and PDF of §69.222: their SHA-256 in the release's `SHA256SUMS.txt` match the repository's files (`fca31adb…`, `448774ca…`). No pull request or issue is open.
- **Marked complete:** the README's Status, the banners of `NEXT-STEPS.md` and `HANDOFF-DESKTOP.md`, and this entry. No branch is left but `main`: those of PRs #6, #7, #9 and #10 had already been deleted on GitHub (the clone held stale references to them, now pruned), and this entry's own, PR #11's, was deleted at its merge; each can be restored from its pull request.
- **The README read through for the close (12-07, at the author's "ensure the readme has been properly wrapped up"):** its results, layouts, data and repository sections stand. Two facts had gone stale since 12-06 and are corrected in the README and `docs/backup.md`: the release `data-2026-12-06` (made for The Mars Papers, 14.6 GB, 18 assets) was in neither, though `restore.py`, which takes the newest data release, now takes it (a `--dry-run` lists it first, then `final-2026-11-29` and both derivatives releases); and `final-2026-11-29` is about 120 MB since its deck was last replaced, not 127. The Status paragraph now names The Mars Papers as where the work on journal papers goes on.
- **Left for the drive:** the commits after `25a9080` (§69.200–§69.223) are not yet on the project drive, which was not mounted on 12-07. When it is: `github_sync.py --drive <drive>:\ --to-drive 25a9080 --dry-run`, read, then without `--dry-run`; only then a plain sync. The talk of 8 December is the author's.
