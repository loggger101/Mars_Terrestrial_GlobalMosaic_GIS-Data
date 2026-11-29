# Deliverables

What was handed in for OCN 4704 Remote Sensing, Fall 2026, newest first. The prospectus and
Presentation 1 are in [`../Earlier deliverables/`](../Earlier%20deliverables).

| Deliverable | File | Date |
|---|---|---|
| Final paper (AASTeX, 51 pages, 47 figures) | [`Final/paper/mars_global_mosaic.pdf`](Final/paper/mars_global_mosaic.pdf); its source `mars_global_mosaic.tex`, `references.bib` and `figures/` beside it | final, 8 Dec 2026 |
| Final presentation (69 slides: a 51-slide talk with speaker notes, closing on the project's original work; a two-slide bibliography; an appendix of 14 backup slides) | [`Final/Mars Global Mosaic - Final Presentation.pptx`](Final/Mars%20Global%20Mosaic%20-%20Final%20Presentation.pptx) | final, 8 Dec 2026 |
| Final presentation as PDF (the same 69 slides, for a machine without PowerPoint) | [`Final/Mars Global Mosaic - Final Presentation.pdf`](Final/Mars%20Global%20Mosaic%20-%20Final%20Presentation.pdf) | final, 8 Dec 2026 |
| Rehearsal script of the talk (speaker notes slide by slide, minutes per part) | [`Final/Mars Global Mosaic - Final Presentation - Speaker Notes.md`](Final/Mars%20Global%20Mosaic%20-%20Final%20Presentation%20-%20Speaker%20Notes.md) | final, 8 Dec 2026 |
| Interim report | [`Mars Mosaic - Interim Report.pdf`](Mars%20Mosaic%20-%20Interim%20Report.pdf) and [`.docx`](Mars%20Mosaic%20-%20Interim%20Report.docx) | submitted 5 Nov 2026 |
| Interim presentation | [`Mars Global Mosaic - Interim Presentation.pptx`](Mars%20Global%20Mosaic%20-%20Interim%20Presentation.pptx), with a [PDF copy](Mars%20Global%20Mosaic%20-%20Interim%20Presentation.pdf) (the same 32 slides, exported 29 Nov) | presented 10 Nov 2026 |

`2 Interim Presentation Template.pptx` is the course's template the interim deck follows; it is
not a deliverable, and stays here because the interim deck's build scripts read it from this folder.

Each file is built by a script in [`../build/`](../build), never edited by hand: the paper by
`build_final_paper.py`, the final deck by `build_final_deck.py` from `final.py`, the interim
deck and report by `build_interim_live.py` and `build_interim_report_live.py` from `interim.py`.
Every number in them is checked against the knowledge base by `verify_interim.py`.
