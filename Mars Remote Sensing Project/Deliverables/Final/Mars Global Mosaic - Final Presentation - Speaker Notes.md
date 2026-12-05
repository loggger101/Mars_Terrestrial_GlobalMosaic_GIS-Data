# Mars Global Mosaic: the talk, slide by slide

Speaker notes for the final presentation of 8 December 2026, OCN 4704 Remote Sensing, Fall 2026. Written by `build/build_final_deck.py` from `build/final.py` each time the deck is built; edit `final.py`, not this file. About 3097 words, 22 minutes spoken at 140 words a minute, plus time on the figures. The backup slides after the bibliography are not included.

| Part | Slides | Minutes spoken |
|---|---|---|
| Opening | 1–4 | 1.9 |
| Building the mosaic | 5–10 | 2.5 |
| The thermal pair | 11–14 | 1.4 |
| Landforms | 15–20 | 2.5 |
| Classification | 21–31 | 4.7 |
| The answer | 32–37 | 2.6 |
| What the project leaves | 38–51 | 6.6 |

## Opening

**1. Title**

Mars Global Mosaic: one co-registered visible, thermal-infrared and elevation stack over ±60° of Mars, and what it can and cannot map. Every result shown is as frozen on 22 November 2026. The background is Ius Chasma in Viking colour on the project's 100 m grid.

**2. The talk in six parts**

The talk in six parts. The first four build the mosaic and test what it can map: the grid, the thermal pair, the landforms, the classification. The fifth answers the question about Athabasca Valles. The sixth, on the card, is a main reason the project was done: what it leaves that exists nowhere else, and what each piece is good for. Backup slides for questions follow the bibliography.

**3. The question and the goals**

The project starts from one contested landform. Athabasca Valles was read as a flood channel, then as a channel draped by lava. The question is whether a co-registered visible and thermal-infrared mosaic can tell lava, water and impact landforms apart on its own. Four goals follow: one grid for four datasets; the three landform families; a test of the thermal infrared; and a score for every product against something it never saw. Every number in this talk is a held-out or reference score, not agreement with training data.

**4. Athabasca Valles: lava or water?**

Athabasca Valles is the lava type area, and its history is the question. It was read as a water-carved outflow channel, then as a channel draped by flood lava. The outlined unit lAv is the geologic map's young volcanic unit. Can visible and thermal infrared tell lava from water here? The talk returns here at the end with the answer.

## Building the mosaic

**5. Building the mosaic**

Part one: how four datasets in three coordinate frames were put on one grid.

**6. What was built: from four sources to the results**

The whole project on one slide. On the left, the four sources in three coordinate frames. One grid, taken from the THEMIS night mosaic, carries all of them. From it come three products, each taking its own path to a result the talk reaches: the 7-band stack, classified with the labels into landform maps; the thermal pair, tested against references for the verdicts; and automated candidates, reviewed on CTX into GIS layers. All of it is one ArcGIS Pro project of 63 maps and 32 layouts, every product built by a script.

**7. Five layers: two wavelengths, three cell sizes**

Five layers from two parts of the spectrum. Viking records reflected sunlight: visible colour, not calibrated albedo. THEMIS day and night IR record emitted heat at 12.57 µm, as 8-bit display brightness. The DEM gives slope, relief and drainage. The diurnal-contrast index is day minus night: it separates materials inside one area but is not thermal inertia, because the THEMIS mosaics carry no calibration to temperature; calibrated inertia comes only from TES, at about 3 km. The squares show the cells to scale: 232, 200 and 100 m.

**8. Why fuse them: three independent dimensions**

The case for fusing them. On the left, the correlations across Ius Chasma; on the right, what they mean. The three Viking bands are one dimension (r 0.93–0.99), day IR is a second, and night IR, nearly uncorrelated with everything else, is a third. Independent layers are what a fused stack needs.

**9. Where: the ±60° extent and the two type areas**

The analysis extent is ±60° latitude, the THEMIS night mosaic's coverage, 86.6% of the surface. Two type areas: Ius Chasma for fluvial and collapse forms, Athabasca Valles for flood lava. Orange marks the geologic map's volcanic units, the lava-flow reference.

**10. The mosaic at ±60°**

The four layers on the common grid. The sources disagree on their central meridian, so a window read at face value lands half a planet away. Every layer was placed on one grid taken from the night mosaic, so day and night IR are never resampled. ArcGIS Composite Bands failed four times on the global extent and was run on bounded extents instead.

## The thermal pair

**11. The thermal pair**

Part two: what the THEMIS day and night mosaics can and cannot measure.

**12. Across ±60° the THEMIS mosaics carry local contrast**

The first warning sign. Viking red separates dusty from rocky provinces by 47.67 DN; the THEMIS bands by a fraction of one DN, because each region was stretched to the same mean and spread. The THEMIS mosaics therefore carry local contrast, and the index is never compared across the planet.

**13. Checked against calibrated thermal inertia (TES)**

Against calibrated TES thermal inertia, Viking colour carries the planet-wide signal (r −0.36 nightside). Night IR has the physical sign only inside 15° blocks, and weakly (|r| ≈ 0.1). Smaller blocks do not help: the signal peaks at r ≈ 0.12 in 2–5° blocks, below the 0.15–0.2 predicted. This is test T3; the chip at top right is its verdict on the board.

**14. On calibrated material labels the thermal pair adds about a point**

Scored directly on calibrated material labels, thermal adds about a point and passes its decision rule in 2 of 15 runs, while dropping Viking costs 8.5–26.1 points. Given map coordinates, thermal helps in none of 8 runs, so where it helped it was standing in for location. That night IR does rank THEMIS inertia within 10 km is a finding of its own, near the end.

## Landforms

**15. Landforms**

Part three: craters, channels and lava flows, each against an independent reference.

**16. Basins ≥ 20 km: the large craters**

Large craters from fill depth on the 1.6 km DEM: 5,144 closed basins ≥ 20 km in 48 seconds. 68% of the 117 IAU craters ≥ 100 km are recovered, with a median diameter error of +2.2%. A breached crater such as Oudemans cannot appear as a closed basin.

**17. Closed depressions ≥ 1 km against the Robbins database**

At 200 m, 465,354 closed depressions ≥ 1 km, scored against the Robbins and Hynek database. Precision rises with size, to 63.2% at 5 km and 87.4% at 20 km, far above chance. Recall stops near half, mostly from degraded rims. Above about 5 km the size-frequency curve has the catalogue's shape at about half its height; below it, detections follow DEM sharpness, so they are prompts for review, not a crater count.

**18. Channels: the Fill trap at Ius Chasma, and the drainage across ±60°**

Channels were routed on the DEM. At the top, the first lesson: at Ius Chasma the Fill step raised the canyon floor by up to 2,077 m into a synthetic lake, and over half the first network ran across ground that does not exist; a fill mask removes such artefacts. Below, the result across ±60°. Across ±60° there are 969,822 segments, but 89.8% lie under 2° and they meet mapped valleys no better than chance. The stream order depends on the threshold chosen, so these are the DEM's drainage paths, not a channel map.

**19. Volcanic against fluvial channels (H2, stage one)**

H2 predicted that volcanic channels are steeper and thermally distinct. The volcanic window's channels are shallower (1.4 against 10.2 m/km), and thermal response tells the windows apart no better than chance (AUC 0.50). H2 is not supported here, nor at the two later stages on the geologic map's own rilles.

**20. Lava flows: do the infrared mosaics show margins Viking misses? (H1)**

H1 asked whether infrared shows lava-flow margins that visible light misses. Across 78 traced margins and 10 mapped contacts, day IR separates 19.7% of profiles against Viking red's 14.8%, but the interval for the difference includes zero on both. The margins were traced by an automated process and re-read blind by it; no analyst has checked them. The classifiers do not map lava plains either, so lava flows come from the geologic map.

## Classification

**21. Classification**

Part four: the landform maps, every one scored on labels the model never saw.

**22. How the maps are scored**

How to read every score in this part. On the left, the split: labels are held out by whole 15° blocks, the 14 in blue, and a map is scored only there. On the right, the scores: producer's accuracy reads along a row, how much of a class the map finds; user's reads down a column, how much of a map class is right. Overall accuracy weights by area; balanced accuracy weights every class equally, so it is the harder test. Kappa corrects for chance. Resolved means the 95% interval of a difference excludes zero. Each run had its decision rule written before it was scored.

**23. The four-class landform map at ±60°**

The first landform map: an SVM on 512 hand-drawn polygons in four classes, split by whole 15° blocks. Held out, its balanced accuracy is 66.7% and its overall accuracy 73.8%. A plain baseline beats it overall: give each pixel its nearest training polygon's class and the score is 83.2%. Normal Ground and Crater are reliable; lava tube is not.

**24. Does thermal infrared improve the classification? (T1)**

T1, the thermal question for classification. Leaving out the thermal bands costs 1.36 points at 200 m and 1.97 at 400 m, both resolved, and a second implementation finds +1.3; by balanced accuracy the gain disappears, 63.1% against 63.4%. Thermal helps craters and hills and hurts lava tube. For the seven-class U-Net, training without thermal gives 81.2% against 87.5%, a drop not resolved by block.

**25. Mapped, the thermal bands change 14.9% of the map**

Mapped rather than scored, the thermal bands matter more: 14.9% of ±60° changes class without them, most of it in hills and lava tube and on the Hellas floor. Slope and relief alone give 71.1% of the map its class. A held-out score measures the labelled polygons, not the map between them.

**26. Deep learning: a box detector, then a U-Net that maps provinces**

Two deep-learning models on the same stack and labels. RetinaNet finds craters but never names hills or lava tube. The U-Net scores 98.9% held out, but it maps provinces rather than landforms: 'Crater' fills the ring around named craters, and elevation alone reproduces 68% of its map.

**27. Seven classes and a third label set**

The labels were then revised: Crater narrowed to impact craters, and three classes added, volcanic edifice, apron and fluvial channel. This is the second label set, v2. A third set, v3, multiplied the polygons. On the same 237 held-out polygons the U-Net rose to 87.6% and the SVM fell to 39.1%. The gain is in overall accuracy, not balanced accuracy, and v3 was drawn after the v2 scores were read, so it is not a fresh test.

**28. The lead maps: the U-Net**

The lead map. Its score was above the range predicted before the run, so a leak between training and held-out polygons was sought, and none was found. 'Crater' sits inside named craters. It still misses small edifices and lava tube. Retrained on two other sets of 14 held-out blocks it scores 86.6% and 85.4%.

**29. The lead maps: the SVM**

The SVM on the same labels, presented beside the U-Net although its own decision rule would have kept the earlier map. It is no better than the nearest-polygon baseline, on these blocks or on two other sets. The two lead maps agree on 47.5% of ±60°, mostly the plains.

**30. Why the SVM falls short: it sees one pixel, not where the pixel lies**

Why the SVM falls short. A plain baseline, each pixel given its nearest training polygon's class, beats it. So position matters more than the bands. Give a stand-in SVM its surroundings, windows out to 51 km and then map coordinates, and it climbs from 39.2% to 69.2%. The U-Net sees its surroundings from the start and still leads by 26.2 points: these classes are defined by where they lie, not by one pixel's colour or heat.

**31. A probability sample, on automated labels**

Polygons sit where a class is clear, so a probability sample was drawn: 25 random points per class. Labelled blind, the lead U-Net scores 49.6%, far below its 87.6% on polygons; the SVM scores about the same either way. The labelling was automated and failed its own check, so these numbers are indicative, not final.

## The answer

**32. The answer**

Part five: back to the question, then the verdicts, the limits and what comes next.

**33. Back to Athabasca Valles: what told the lava apart**

Back at Athabasca Valles. The thermal pair did not tell the lava apart: the index is uncorrelated with calibrated inertia here. No band finds the lava contacts much above chance. What does mark the lava is the crater catalogue's density, lowest on the lava unit, though the automated detector reverses that order, and the channels' form, shallow on the lava. So, for these 8-bit, region-stretched mosaics, the answer is no; calibrated thermal data is the next test.

**34. The hypotheses and tests: the verdicts**

The verdicts at a glance, each with the number behind it. H1, H2 and H3 are not supported; H4 is supported, largely through topography. Thermal improves the classification a little, in overall accuracy only. The THEMIS pair tracks calibrated inertia weakly and locally.

**35. The prospectus's six questions, answered**

The prospectus also asked six narrower questions. Five were settled on the way. Projecting the DEM first matters: on its degree grid, slope came out in percent rise. Composite Bands completes once the frames agree and the extent is bounded. The mosaics' stretch region by region limits them more than their 8-bit depth. The night mosaic is needed: it is the band least like any other. And the DEM supports no tributary order count, because the order follows the threshold chosen. The last, image gradients at unit contacts, shows the composite a little ahead, faintly.

**36. Limits**

Six limits, each stated in the paper. The two that matter most: the thermal mosaics are uncalibrated, and the scores are optimistic, since the held-out blocks were used three times and polygons sit where a class is clear.

**37. Conclusions**

Back to the question: can the mosaic tell the three landforms apart? Impact craters, yes, and from topography: the DEM finds them above about 5 km. Fluvial channels, no: routed paths are the DEM's drainage, and gradient does not tell a channel's origin. Lava flows, no: the infrared shows no margins Viking misses, so the flows come from the geologic map. And the thermal infrared helps a little, 1.4 to 2.0 points of overall accuracy and nothing by balanced accuracy, though it changes 14.9% of the map. So, for these mosaics, the answer is no; calibrated thermal data is the next test.

## What the project leaves

**38. What the project leaves**

Part six, and a main reason the project was done: what it leaves behind that exists nowhere else, and what each piece is good for.

**39. Original work: five products, and who each is for**

What the project leaves that is not available anywhere else, and who each piece is for. The co-registered stack saves anyone working over ±60° the co-registration, which failed four times here on the global extent. The labels are a ready training and test set for landform classifiers, split by whole blocks. The scored candidates are a measured baseline for DEM-only detection. The Athabasca margins are a start on mapping the flood lava finely, though no analyst has checked them. And the models and scripts rebuild everything, a template for a course. Each tile names who it serves and where it is released. The source mosaics and standard derivatives such as slope are not original and are not claimed.

**40. The co-registered stack: the traps solved once**

The first original product, and the one that took longest. The four mosaics come in three coordinate frames; read at face value they put a window half a planet away. Here they sit on one grid, the thermal pair untouched, the DEM on its native cell. On the way, the DEM's last column at 180° turned out to be bad and was patched, and everything along it redone. Anyone working over ±60° can start from the stack instead of solving these again. Shown are two of its seven bands, slope and local relief.

**41. The training labels: a ready test set for landform classifiers**

The labels are the most reusable product. They grew in three sets: 512 polygons drawn by hand, 971 after review with seven classes, and 11,921 placed by written rules. They come with the block split, so anyone can train a landform classifier on the global mosaics and test it fairly, on blocks it never saw. The limit: the third set is made by rule from the second, and the classes describe terrain.

**42. Benchmarks for DEM-only crater and channel detection**

Two benchmarks. On the left, the detector's closed depressions against the Robbins catalogue: below about 5 km the patterns do not match, above it the detector finds about half the craters, at 63.2% precision. On the right, the routed drainage against the mapped valleys: almost no overlap, except in the southern highlands. Every candidate is released, so a new method can be scored on exactly the same terms.

**43. The review layers: what was accepted at Ius and Athabasca**

The automated candidates at the two type areas were reviewed one by one: 3,791 of 9,287, each accepted or rejected. Precision is about half for the best channel sets and one in ten for depressions. What was accepted became GIS layers: 202 channels, 381 crater rims, and at Athabasca 86 lava margins traced on CTX, graded by confidence. The geologic map draws that lava at 1:20 million, so the margins are the start of a finer lava map. They were traced and re-read by an automated process; no analyst has checked them, and that check is the first next step.

**44. Where to trust the lead maps: block scores, and where they agree**

A map is only as useful as knowing where it is right. At the top, each held-out block coloured by the U-Net's accuracy inside it: it holds across most, its weakest a northern block at 60–75°E and the Tharsis block; the SVM is reliable in only three. Below, where the two lead maps agree, 47.5% of the planet, mostly the plains. Trust the green blocks, and a boundary where both maps agree, since there it does not depend on the method.

**45. A finding: night IR ranks calibrated inertia within 10 km**

One finding has a positive side. Next to the USGS calibrated inertia mosaic, the night band ranks inertia well inside small tiles, about 10 km, at both type areas. Across a whole window it does less well, and the picture suggests why: the calibrated mosaic is built from strips offset from each other, and the night mosaic is stretched by region. That is an inference from the picture, not a measurement. So the night mosaic is usable as a local material contrast, not a regional one.

**46. A finding: terrain decides most of the landform map**

The second finding with a picture. Retrain the same classifier without each band set and map where its classes change. Without the thermal bands 17.1% of the planet changes; with slope and relief alone 28.9%, so terrain gives the map 71.1% of its classes. Yet the held-out scores barely move. The lesson for anyone testing a band's value: a held-out score is not enough, map the change.

**47. Get it, read it, check it**

How to get it and how to check it. The QR code opens the repository; the rasters are in the GitHub releases, and restore.py downloads, rejoins and checks them. Any GIS reads the files. The one trap is the coordinate frame: central meridian 180°. Data are CC BY, scripts MIT. Along the bottom, the record: nothing was made by hand; 274 scripts make every raster, map and chart, the paper and this deck. Every result sits in a numbered section of the knowledge base, every test's prediction was written before it ran, a script checks every number in the paper and the deck against the record, and the releases carry checksums. Anyone can check any number in this talk.

**48. What next**

Five next steps, each under the limit it answers, the first two cheapest: continue the review, and have an analyst check the traced margins and map rilles more finely. Then correct the seven-class maps, relabel the probability sample, and bring in calibrated thermal inertia. Every map, script and model is public in the release.

**51. Questions**

Questions. The data, maps, models and scripts are in the GitHub releases; the link and its QR code are on the slide 'Get it, read it, check it', the sources on the two slides before this one.
