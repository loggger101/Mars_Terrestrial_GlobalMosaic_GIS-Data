# Original work: what this project adds

What this project made or found that is not available anywhere else, and that someone else could actually use:
each piece with what it is good for and its limit. The final presentation gives the same in its last part, "What the project leaves" (eleven slides: the overview,
the five products and who each is for, the stack, the labels, the benchmarks, the review layers, where to trust the maps,
the night-IR and terrain findings, how to get, read and check it, and what next; KB §69.185); the paper gives it at length.
"KB §N" is a section of the project's
[knowledge base](../Mars%20Remote%20Sensing%20Project/PROJECT-KNOWLEDGE.md), which holds every number below
(KB §69.163–§69.169).

## Original products, and what each is good for

| Original product | Why it exists only here | Useful for | Its limit | Where | KB |
|---|---|---|---|---|---|
| **Co-registered ±60° stack** | The four mosaics are published separately, in three coordinate frames (Viking on a 0° meridian, THEMIS on 180°, the DEM in geographic degrees). Here they share one grid taken from the night mosaic, so the day–night pair is never resampled: 213,388 by 71,130 cells at 100 m, 106,694 by 35,565 at 200 m | Any multi-band analysis over ±60° without redoing the co-registration, which failed four times on the global extent in ArcGIS before it was done on bounded extents | The THEMIS bands are 8-bit and stretched region by region: local contrast, not thermal inertia | release [`derivatives-2026-11-11`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/derivatives-2026-11-11); layout [08](../Mars%20Project/Global60/layouts/08_global60_mosaic.png) | §16, §18, §28 |
| **Landform training labels** | 11,921 seven-class polygons over ±60° (10,269 training, 1,652 held out), with the 971 reviewed and 512 hand-drawn polygons they grew from, all split by whole 15° blocks | Training and fairly testing landform classifiers on the global mosaics, with a block split that keeps neighbours out of the test | The third set is placed by rule from the second, and the classes describe terrain, not material | this repository, [`exports/`](../exports/README.md); layout [26](../Mars%20Project/Global60/layouts/26_label_sets.png) | §69.8, §69.56, §69.150 |
| **Scored crater and drainage candidates** | 465,354 closed depressions ≥ 1 km scored against the Robbins database by size and rim state, and 969,822 routed segments scored against the mapped valley networks | A measured baseline that any DEM-only crater or channel detection over ±60° must beat | Prompts, not inventories: below ~5 km most depressions are not craters, and the drainage is not a valley map | release [`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12) (GeoPackage); layouts [11](../Mars%20Project/Global60/layouts/11_global60_depressions.png), [19](../Mars%20Project/Global60/layouts/19_channels_vs_valleys.png) | §53.4, §53.6, §69.50 |
| **Athabasca and Ius review layers** | 86 lava-flow margins traced on CTX at Athabasca Valles (1,476 km), and 202 channels and 381 crater rims accepted from 3,791 reviewed candidates | Starting geometry for mapping the Athabasca flood lava more finely than the 1:20 M geologic map | The margins were traced and re-read by an automated process; no analyst has checked them | this repository, [`exports/`](../exports/README.md); layout [14](../Mars%20Project/Global60/layouts/14_validation.png) | §69.52, §69.105, §69.152 |
| **Trained models and the scripts** | Fourteen deep-learning models (RetinaNet and U-Net) and the scripts that rebuild every product from the public sources, the fix at the 180° seam included | Pre-trained starting points, and a tested recipe for the three-frame and 180° problems | The lead U-Net scores 49.6% on random points against 87.6% on held-out polygons | release [`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12) (`dl-models-part*.zip`); [`build/`](../Mars%20Remote%20Sensing%20Project/build), indexed in [scripts.md](scripts.md) | §54, §69.81, §69.130 |

**Not original, and not claimed:** the four source mosaics, the reference data (the Robbins crater database,
the USGS geologic map, TES thermal inertia) and standard derivatives such as slope, aspect and hillshade, which
any GIS makes from the public DEM. They are listed in the README's [Source data](../README.md#source-data).

## The co-registered stack: the traps solved once

The stack is the product that took longest, and the one most worth not redoing. On the way to one grid:

- **Three frames reconciled.** THEMIS is centred on 180°, Viking on 0°, and the DEM is in geographic degrees; read at face value, a window lands half a planet away. All four are placed on one grid taken from the night mosaic (KB §18, §28.1).
- **Nothing resampled that need not be.** The day and night IR keep their own pixels; the DEM lands on its native 200 m to within 10 µm (KB §28.2).
- **The 180° seam.** The DEM's last column, at 180°, holds no data in 24,335 of its 35,565 rows; it was found from a stripe in the maps, patched from its neighbours, and every product redone along it (KB §54).
- **The global extent.** ArcGIS Composite Bands failed four times on the whole ±60° extent; on bounded extents it took 8.8 s (KB §28).

Layout [23](../Mars%20Project/Global60/layouts/23_terrain_bands.png) shows two of the stack's seven bands, slope and local relief.

## Where to trust the lead maps

Layout [25](../Mars%20Project/Global60/layouts/25_block_scores.png) colours each of the 14 held-out 15° blocks by the lead maps' accuracy on the third label set's polygons inside it. The U-Net holds across most blocks; its weakest are 60–75°E, 30–45°N (67.5%) and the Tharsis block 135–120°W, 15°S–0° (73.3%, 374 polygons). The SVM reaches 60% in 3 of the 14 (KB §69.150). The two lead maps give the same class on 47.5% of ±60°, mostly the plains (KB §69.46, §69.81). Rely on the lead U-Net most where its blocks are green, and on a class boundary most where both maps agree; score any new map on the same blocks.

## One finding with a positive side: night IR within 10 km

Beside the USGS calibrated THEMIS inertia mosaic at the two type areas (layout [24](../Mars%20Project/Global60/layouts/24_themis_inertia.png)), the night band ranks inertia closely inside 10 km tiles: ρ +0.603 at Ius Chasma and +0.509 at Athabasca Valles, positive in 97–99% of tiles. Across a whole window it does less well (+0.442, +0.185); the inertia mosaic's offset strips and the night mosaic's regional stretch are a likely reason, inferred from the picture, not measured (KB §69.144, §69.150). The night mosaic can rank materials within about 10 km, never across regions.

## Original findings others can use

What someone starting similar work would want to know first. Each is tested in the paper, with its limits.

1. **Do not read the global THEMIS mosaics as thermal inertia.** Every region is stretched to the same mean and
   spread: dusty and rocky provinces differ by 47.67 DN in Viking red and by less than one DN in either THEMIS
   mosaic (−0.19 by day, +0.02 by night). A day-minus-night index from them is local contrast and cannot be compared
   across the planet (KB §24.1, §28.10).
2. **Viking colour, not THEMIS, tracks calibrated inertia across the planet.** Against TES thermal inertia,
   Viking red gives r −0.36 over ±60°; the night mosaic keeps only |r| ≈ 0.1, and only inside 15° blocks. On
   calibrated material labels the thermal pair adds about a point, and none once map coordinates are given
   (KB §43.1, §69.133–§69.139).
3. **A benchmark for DEM-only crater detection.** Closed depressions ≥ 5 km reach 63.2% precision and 52.4% recall
   against the Robbins database; recall falls from 83.1% on the freshest rims to 38.4% on the most degraded, and
   breached craters cannot appear (KB §53.4, §69.45).
4. **Drainage routed on the DEM does not find the valley networks.** 89.8% of 969,822 segments lie on ground under
   2°, and only 2.8% of the larger ones' length lies within 5 km of a mapped valley, less than a valley map rotated
   in longitude (3.3%) (KB §53.6, §69.50).
5. **Landform maps need spatial baselines.** Each pixel's nearest training polygon scores 83.2%, above the
   per-pixel SVM's 73.8%, and slope and relief alone give 71.1% of the map its class; without the thermal bands
   14.9% of the map changes class for 1.4 points of held-out accuracy (KB §69.35, §69.148, §69.149).
6. **Polygon scores overstate a map.** The lead U-Net scores 87.6% on held-out polygons but 49.6% on random points,
   though those points' automated labels failed their own check (66.7% against a 70% bar), so an analyst-labelled
   sample is still needed (KB §69.53, §69.55, §69.81).

## A second finding with a picture: terrain decides most of the map

Layout [22](../Mars%20Project/Global60/layouts/22_bandset_change.png) retrains the four-class SVM at 400 m without each band set and maps, per 0.5° cell, the share whose class changes. Without the thermal bands 17.1% of ±60° changes class; without the visible bands 27.4%; with slope and relief alone 28.9%, so terrain gives 71.1% of the map its all-band class. Held-out accuracy hardly separates the sets (68.5%, 74.7% and 70.8%, against 70.5% with all bands): a held-out score does not show what a band set decides, and mapping the change does (KB §56.1, §69.149).

## Who can use it, and for what

| Who | What they can use, and for what |
|---|---|
| Mars landform mappers | The stack and the labels: classify ±60° without redoing the co-registration, and test on the block split |
| Crater-detection researchers | 465,354 scored depressions with recall by rim state: a DEM-only baseline to beat, scored the same way |
| Athabasca and Elysium geologists | The 86 margins traced on CTX and the crater density on lAv (1,122 per million km²): a start on a finer lava map |
| Thermal-infrared users | A warning not to read the global THEMIS mosaics as inertia, and a local use: the night band ranks materials within about 10 km |
| Classifier evaluators | A worked case of polygon scores overstating a map (87.6% against 49.6%), and of a nearest-polygon baseline beating a per-pixel SVM |
| Teachers and students | A complete GIS project from public data, scripted end to end with every number traced: a template for remote-sensing coursework |

## Using the original work

- **Get it.** The rasters are in four GitHub releases: [`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12) (14.0 GB: the maps, models, candidates and type areas), the two derivatives releases (the stack and terrain layers) and [`final-2026-11-29`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/final-2026-11-29) (the paper, the presentation and the thermal-change grids). [`restore.py`](../restore.py) downloads, rejoins and checks them ([backup.md](backup.md)). The labels and every vector layer are in this repository, in [`exports/`](../exports/README.md).
- **Read it.** GeoTIFFs and a file geodatabase or GeoPackage: QGIS and GDAL read every file, and ArcGIS is not needed. In a classified raster the pixel value is the class code, 1–7, and 255 is no class. The README's [Using the data](../README.md#using-the-data) has a short Python example.
- **Mind the frame.** Everything is equidistant cylindrical on the Mars sphere (R = 3,396,190 m) with the central meridian at 180°. Software that assumes 0° puts every feature half a planet away.
- **Rebuild it.** Every product is made by a script in [`build/`](../Mars%20Remote%20Sensing%20Project/build) ([index](scripts.md)) from the four public mosaics, and the knowledge base gives each number the section that records it.
- **Trust it where it was scored.** Each map carries its held-out score and its limit. The per-block scores ([layout 25](../Mars%20Project/Global60/layouts/25_block_scores.png)) show where the lead maps hold: the U-Net's lowest held-out block scores 67.5%.
- **Reuse and cite it.** Data under CC BY 4.0, scripts under MIT; [`CITATION.cff`](../CITATION.cff) gives the citation for the release and the paper.

## A traceable record: every number can be checked

The record is itself original work, and what makes the rest trustworthy:

- **274 scripts.** Every product is made by a script, none by hand: the rasters, the 63 maps and 32 layouts, the charts, the paper and the deck ([index](scripts.md)).
- **A knowledge base.** Every result sits in a numbered section of [`PROJECT-KNOWLEDGE.md`](../Mars%20Remote%20Sensing%20Project/PROJECT-KNOWLEDGE.md), tagged verified or open; the paper's source cites the section beside each number.
- **Logs as data.** Every run's log and its scores are kept as JSON in [`build/logs/`](../Mars%20Remote%20Sensing%20Project/build/logs); the charts and the paper read their numbers from them.
- **Predictions written first.** Each test's predictions and decision rule were written before it ran, and the ones that failed are reported beside the ones that held.
- **Checked automatically.** `verify_interim.py` checks every number in the paper and the deck against the record; on each push, CI compiles the paper and checks links, syntax and sizes ([workflows](../.github/workflows)).
- **Checksummed releases.** Every release file has its SHA-256 checksum, and [`restore.py`](../restore.py) checks each one as it rebuilds the drive.

## Everything the project made

The full inventory, original or not, with the release or folder that holds each product.

| Product | What it is | Scale | Where | KB |
|---|---|---|---|---|
| **Co-registered ±60° stack** | Viking colour, THEMIS day and night IR and the HRSC/MOLA DEM on one grid (equidistant cylindrical, central meridian 180°), taken from the night mosaic so the day–night pair is never resampled | 213,388 by 71,130 cells at 100 m; 106,694 by 35,565 at 200 m | release [`derivatives-2026-11-11`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/derivatives-2026-11-11); layout [08](../Mars%20Project/Global60/layouts/08_global60_mosaic.png) | §18, §28, §31.2 |
| **Terrain and classification layers** | Slope, aspect, hillshade, local relief, the diurnal-contrast index and the 7-band classification stack | 200 m over ±60° (the index also at 100 m) | releases [`derivatives-2026-10-06`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/derivatives-2026-10-06) and [`derivatives-2026-11-11`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/derivatives-2026-11-11) | §38, §54 |
| **Landform maps** | The four-class SVM map; the seven-class U-Net and SVM maps on the third label set (the lead maps); the band-set maps of test T1 | 73.8%, 87.6% and 39.1% on held-out labels | release [`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12); layouts [04](../Mars%20Project/Global60/layouts/04_global60_landforms.png), [17c](../Mars%20Project/Global60/layouts/17c_unet_v3_provinces.png), [04c](../Mars%20Project/Global60/layouts/04c_global60_landforms_v3.png) | §57, §69.81 |
| **Crater candidates** | Closed depressions ≥ 1 km and basins ≥ 20 km from the DEM, each scored against the Robbins crater database, with 0.5° density grids | 465,354 depressions; 5,144 basins | release [`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12) (GeoPackage); layouts [07](../Mars%20Project/Global60/layouts/07_global60_basins.png), [11](../Mars%20Project/Global60/layouts/11_global60_depressions.png) | §26.3, §53.4 |
| **Drainage network** | DEM-routed channel segments with stream order, fill artefacts masked out | 969,822 segments | release [`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12) (GeoPackage); layouts [12](../Mars%20Project/Global60/layouts/12_global60_channels.png), [19](../Mars%20Project/Global60/layouts/19_channels_vs_valleys.png) | §53.6, §54.4 |
| **Labels and landform layers** | Three training label sets (hand-drawn, reviewed, and placed by rule); channels and crater rims accepted in review; lava-flow margins traced on CTX at Athabasca Valles | 512, 971 and 11,921 labels; 202 channels, 381 rims, 86 margins (1,476 km) | this repository, [`exports/`](../exports/README.md); layouts [14](../Mars%20Project/Global60/layouts/14_validation.png), [26](../Mars%20Project/Global60/layouts/26_label_sets.png) | §69.8, §69.56, §69.152 |
| **Thermal-change grids** | Where the four-class map changes class without the thermal bands, and without each band set | 0.5° grids over ±60°; a Hellas window | rebuilt in minutes by `make_thermal_change.py` and `make_bandset_change.py`; in release [`final-2026-11-29`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/final-2026-11-29) `thermal-change-rasters.zip`; layouts [21](../Mars%20Project/Global60/layouts/21_thermal_change.png), [22](../Mars%20Project/Global60/layouts/22_bandset_change.png) | §69.148, §69.149 |
| **Trained models** | RetinaNet and U-Net deep-learning models and the SVM models, with their training records | fourteen deep-learning models | release [`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12) (`dl-models-part*.zip`) | §66, §69.130 |

Each raster's grid, data type and NoData are in [rasters.md](rasters.md); each vector layer is in the
[layer catalogue](../exports/README.md); [backup.md](backup.md) says which release holds what and how to restore it.
