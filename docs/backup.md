# Backup, releases and restoring

The project's working copy is an external drive. This repository is its off-drive backup. The tree
holds everything small; four GitHub releases, the newest data release (since 6 December `data-2026-12-06`, which repeats `data-2026-11-12`), the two derivatives releases and the final release, hold the rasters. This page lists what is in the
releases, how the backup is kept current, and how to rebuild the drive from it. Each raster is
described in [rasters.md](rasters.md), each vector layer in [the layer catalogue](../exports/README.md).

## What is in the releases

[`data-2026-11-12`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-12), about 14.0 GB, the final data release (D41, KB §69.130; it replaces [`data-2026-11-10`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-11-10), [`data-2026-10-29`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-10-29), [`data-2026-10-21`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-10-21), [`data-2026-10-19`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-10-19), [`data-2026-10-16`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-10-16) and [`data-2026-10-06`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-10-06), kept for their history; `data-2026-10-29` was the first to hold the seven-class maps and models, `data-2026-11-10` the first with the v3 maps that lead the final, KB §69.105; this one adds both edifice retrainings, KB §69.125, §69.126):

| Asset | What |
|---|---|
| `typearea-part*.zip` | the whole Ius Chasma type area: stack, terrain, thermal index, segmentations, classifications, models |
| `athabasca.zip` | the whole Athabasca Valles type area: stack, terrain, thermal index, channel rasters ([rasters.md](rasters.md#athabasca-valles-type-area-mars-projectathabasca)); layouts 09 and 15 draw from it |
| `global60-classification-part*.zip` | the ±60° SVM maps: 200 m raw and 3–11 majority (the four-class map is the 200 m 11 × 11 one), 400 m raw and 3–9 (superseded), the four T1 band-set maps; the models; the two 0.5° density grids; smoke tests; the two U-Net terrain-province maps (one pass, and the two-pass `_seamfix` one beside the four-class SVM map, layout 17); and the seven-class maps, the SVM (200 m raw and 11 × 11, layout 04b) and the U-Net (layout 17b) on the reviewed v2 labels, with the same pair from the v2p rehearsal (a pipeline test, never a result, KB §69.4); the two maps on the third label set that lead the final (D36: the U-Net, layout 17c, and the SVM with its 11 × 11 majority, layout 04c); and `v3_extras/`, the extra runs' window maps, rep's and the edifice retrainings' among them (KB §69.84–§69.102, §69.106, §69.125, §69.126) |
| `dl-models-part*.zip` | `Mars Project/DLModels/`: the fourteen trained deep-learning models (RetinaNet X5 and X5b, U-Net X5c, the seven-class U-Nets on the v2 labels and the v2p rehearsal, and the nine on the v3 labels: `_v3`, `_v3f`, `_v3nt`, `_v3c`, `_v3a`, `_v3g`, rep's `_v3r` and the edifice retrainings' `_v3e` and `_v3e2`; `.pth`, `.emd`, `.dlpk`), their loss graphs and sample results, and X5's held-out detections |
| `Classified_*.tif` | the two SVM maps made in the Pro GUI on 29 and 30 September (superseded, kept); pixel value = class code 1–4, NoData 255, since 2026-10-07 |
| `mars_project_vectors.gpkg.zip` | the vector layers as a GeoPackage, 39 classes: those in `exports/`, plus the two ±60° candidate classes too big for git (465,354 closed depressions, 969,822 channel segments) |
| `npy-caches.zip` | decimated arrays of the globals that the figures are drawn from |
| `SHA256SUMS.txt` | checksums |

[`derivatives-2026-10-06`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/derivatives-2026-10-06), 74.4 GB in 46 assets: the products that take hours to rebuild.

| Asset | What |
|---|---|
| `global60_*.tif.partNNN` | the ±60° derivatives, original bytes cut into 1.9 GB pieces: the 7-band classification stack, the diurnal-contrast index (100 m and 200 m), DEM, slope in degrees, aspect, hillshade. The DEM, slope, aspect, hillshade and stack here predate the 2026-10-14 patch at 180°; `derivatives-2026-11-11` below holds the patched copies, and a restore takes those |
| `global60-sidecars.zip` | their statistics and lineage (`.aux.xml`, `.xml`) |
| `labeledobjects-part*.zip` | both deep-learning exports: the 1 October one from Pro and the ±60° re-export |
| `Segmented_202609290011302066080.tif*` | the ±60° mean-shift segmentation made in Pro on 29 September |
| `SHA256SUMS-derivatives-2026-10-06.txt` | checksums of every piece and of every reassembled file |

[`derivatives-2026-11-11`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/derivatives-2026-11-11), 35.3 GB in 23 assets: the five rasters patched at the 180° column on 2026-10-14 (KB §54), as they are on the drive now.

| Asset | What |
|---|---|
| `global60_dem.tif.part*`, `global60_slope_deg.tif.part*`, `global60_aspect.tif.part*`, `global60_hillshade.tif.part*`, `global60_svm_stack_200m.tif.part*` | the patched DEM, slope, aspect, hillshade and 7-band stack in 21 pieces; each whole-file hash differs from its `derivatives-2026-10-06` copy |
| `global60-sidecars.zip` | their statistics and lineage |
| `SHA256SUMS-derivatives-2026-11-11.txt` | checksums of every piece and of every reassembled file |

[`final-2026-11-29`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/final-2026-11-29), about 120 MB, the project's closing release (KB §69.181): the final paper and presentation as committed, and the last rasters that were in no release. The maps, models and vectors are unchanged in `data-2026-11-12`.

| Asset | What |
|---|---|
| `mars_global_mosaic.pdf` | the final paper, 51 pages (the tree holds the same file in `Deliverables/Final/paper/`) |
| `Mars_Global_Mosaic_Final_Presentation.pptx`, `.pdf` | the final presentation, 67 slides, and its PDF (the same files as in `Deliverables/Final/`; replaced on 2 December by the redesigned deck, KB §69.199, on 5 December by the deck of the passes of 4 and 5 December, KB §69.220, and last on 7 December by the deck of KB §69.222; no result changed) |
| `thermal-change-rasters.zip` | the five rasters behind layouts 21 and 22, made 17 November (KB §69.148, §69.149): `global60_thermal_change_0p5deg.tif`, `global60_thermal_change_window.tif` and `global60_bandset_change_<set>_0p5deg.tif` for `nothermal`, `novisible` and `terrain`, each with its `.aux.xml`; bare file names, unzipped into `Mars Project/Global60/` |
| `SHA256SUMS.txt` | checksums |

[`data-2026-12-06`](https://github.com/loggger101/Mars_Terrestrial_GlobalMosaic_GIS-Data/releases/tag/data-2026-12-06), about 14.6 GB in 18 assets, made on 6 December for The Mars Papers ([loggger101/The-Mars-Papers](https://github.com/loggger101/The-Mars-Papers)) and one Zenodo record: every file those papers cite, in one place. It holds every asset of `data-2026-11-12` unchanged, the thermal-change rasters and the paper from `final-2026-11-29`, and `Mars_Terrestrial_GlobalMosaic_GIS-Data-48cf014.zip`, the repository at `48cf014` (`git archive`), with one `SHA256SUMS.txt`; no file was rebuilt. Being the newest data release, it is the one a restore now takes; it places the same files under the same names as `data-2026-11-12`, and skips the paper and the repository zip. The derivatives and the presentation are not in it.

`restore.py` ([Restoring](#restoring)) rejoins and checks them, taking each raster from the newest derivatives release that holds it. [`tools/check_remote.py`](../tools/check_remote.py), run by hand, checks every release's assets against their checksum files without downloading them. By hand: `cat global60_dem.tif.part* > global60_dem.tif` (or `copy /b a.part001+a.part002 a` in `cmd`), then check it against the sums.

Not backed up anywhere but the drive (git history holds the files the repository once mirrored): the `.aprx` snapshots in `Mars Project/.backups/` (git versions `Mars Project.aprx` itself), the unpacked copy of the `.aprx` in `build/aprx_live/`, Presentation 1's figure folders (`build/le_img/`, most of `build/pres1_img/`) and its `.pptx` (the PDF is in `Earlier deliverables/`), the review contact sheets in `Mars Project/review_sheets/` (PNG, redrawn by `make_review_chips.py`; their guides and answer files are mirrored), the 30 Sep "new training" shapefile (a near copy of `Landform_TrainingSamples_terrain`), the three T1 band-subset stacks (re-computable), the `.ovr` pyramids (Build Pyramids re-creates them), `Global60/_0based_originals/` (the ±60° landform maps before their recode, KB §36) and the other geodatabase rasters, mostly legacy products the knowledge base finds defective and superseded (percent-rise slopes on a degree grid, a global composite mixing raw elevation with 8-bit bands).

## Not yet in a release

Nothing. `data-2026-11-12` holds every model and window map, the two edifice retrainings' included (KB §69.130), and since 29 November `final-2026-11-29` holds the five thermal-change rasters of 17 November, which were in no release until then (KB §69.181). They can also be rebuilt from the released maps in under ten minutes by `make_thermal_change.py --window 25 -55 115 -25` and `make_bandset_change.py` (KB §69.148, §69.149).

## Keeping it current

Run from `Mars Remote Sensing Project\build\` on the drive; each script finds the drive from its own location, so `Z:` and `F:` both work. "ArcGIS Python" below is ArcGIS Pro's `arcgispro-py3` environment: `C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe` on the laptop, `D:\ArcGISPro\...` on the desktop.

```bash
python github_sync.py --commit
```

copies whatever changed into the clone, regenerates `docs/scripts.md`, commits and pushes. Files over 95 MB are reported and skipped.

It copies one way, drive to clone, so work done in the clone without the drive would be reverted by it. It refuses instead (exit 3, nothing copied or removed) when a drive file is an older committed version of what the clone holds, and names the commit the drive matches; then

```bash
python github_sync.py --to-drive <commit> --dry-run
```

and again without `--dry-run` copies the clone's changes since that commit onto the drive, leaving and listing any file the drive changed too. `--drive <path>` runs the clone's copy of the script against the drive; `--force` overrides the refusal.

```bash
"C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe" github_export_gdb.py --rasters
```

re-exports the geodatabase's vector layers into `exports/` and rewrites the layer catalogue (and stages the GeoPackage and the GUI SVM maps for the release). Run it after digitising: a re-export rewrites every geodatabase file even when nothing changed, so it isn't worth running otherwise. `--catalog-only` rewrites just the catalogue; `--rasters-only` exports just the two SVM maps.

```bash
python github_release_bundle.py --upload data-YYYY-MM-DD
```

zips the rasters and publishes them as a new release.

```bash
"C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe" github_catalog_rasters.py
```

rewrites [rasters.md](rasters.md) from the rasters' own headers (a few seconds). Run it after adding or rebuilding a raster product; a raster nobody has described shows up there as "(not described)".

```bash
"C:\Program Files\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe" github_release_large.py derivatives-YYYY-MM-DD
```

does the same for the large products, staging one 1.9 GB piece at a time and resuming where it stopped. The 74.4 GB release of 2026-10-06 took about 16 hours over home Wi-Fi: run it on AC power with the lid open, wired if possible.

## Restoring

From a clone of this repository, [`restore.py`](../restore.py) rebuilds the drive (Python 3.9+, nothing to install):

```bash
python restore.py --dest E:\ --dry-run
python restore.py --dest E:\
```

It copies the repository's folders into place, downloads the newest data release, both derivatives releases and the final release (whose paper and deck it skips, since the tree holds them), the patched rasters from the newer one and the rest from the older (88.5 GB from `data-2026-11-12` on, KB §69.131; `--all-releases` adds the older data releases), checks every download against GitHub's SHA-256, unzips each bundle where it belongs, rejoins the split rasters into `Mars Project/Global60/` and checks each against its whole-file hash. Downloads resume if interrupted, and it never overwrites an existing file unless given `--force`. `--only <text>` restores just the assets whose names contain that text. The two Pro-GUI SVM maps, the segmentation and the GeoPackage go to `Mars Project/restored_from_gdb/`.

**Tested 2026-11-05 on part of a restore** (KB §69.75, §69.76): `--only athabasca` from `data-2026-10-29` restored 145 files, 1.18 GB, each identical to the drive's copy by SHA-256; the repository's 1,509 tree files copied identically; and `global60_dem.tif` rejoined from its 2 parts to its SHA256SUMS hash, differing from the drive's copy only in the patched column 53346. The steps below have not been run after a restore. **Checked 2026-11-11** (KB §69.113): `--dry-run` lists the five patched rasters from `derivatives-2026-11-11` and everything else from `derivatives-2026-10-06` and `data-2026-11-10`; the patched pieces themselves have not been downloaded and rejoined.

Then, by hand:

1. Download the four source rasters ([links](../README.md#source-data)) to the drive root.
2. Create `Mars Project/Mars Project.gdb` in Pro and copy the feature classes from `exports/mars_project_vectors.gdb` into it.
3. Re-create the directory junctions at the drive root, `TypeArea`, `Global60` and `Athabasca`, each pointing at its folder under `Mars Project\`, which the legacy Spatial Analyst tools need (they reject the space in "Mars Project"). A junction serves one drive letter; the scripts print the command when one is missing.
4. Build pyramids on the four source rasters.

The `.aprx` stores relative paths, so it opens from any drive letter. Layers that pointed at rasters not restored will show as broken until the `build/` scripts rebuild them.
