# Provenance

Retrieved 2026-12-12. No key or login. Request header `User-Agent: datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)`.

The source is the Planetary Health Check 2026 report (PDF, 124 pages, 27.8 MB): https://publications.pik-potsdam.de/pubman/item/item_35009/component/file_35022/PlanetaryHealthCheck2026.pdf (linked from https://www.planetaryhealthcheck.org/), sha256 `180a6c59731a8805c0956241223395dacf4b3e6edbd1e9cd547a7efaa90814a3`, PDF created 21 Sep 2026. The PDF is not stored here (size); the pages used are archived as text extracted with `pdftotext -layout`:

| File here | PDF page (file index) | Content |
|---|---|---|
| `phc2026-p109-table-7-1.txt` | 109 (printed 107) | Table 7.1, "Latest Planetary Boundaries assessments in numbers": PHC 2026 and Richardson et al. (2023) values |
| `phc2026-p18-20-summary.txt` | 18-20 | "Seven of the nine PBs have been breached", which ones, and which are in the High-Risk Zone |
| `phc2026-p23-table-1-1-whats-new.txt` | 23 | Table 1.1: what changed in 2026 (forest cover reclassification 59% to 64%, forest boundary 75% to 78%) |
| `phc2026-p32-ozone.txt` | 32 | Montreal Protocol mention |
| `phc2026-p122-credits-licence.txt` | 122 | Authors, DOI 10.48485/pik.2026.25, licence statement (CC BY 4.0 unless otherwise credited) |
| `table-7-1-transcribed.csv` | 109 | Hand transcription of Table 7.1 into one row per control variable and assessment |

## What the build does

`scripts/build.py` reads the transcription, splits ranges and bounds into low and high numbers, computes each variable's status and a summary "pressure vs boundary" multiple, and rolls the variables up to the nine processes. Checks (the build stops if any fails): nine processes; seven transgressed in 2026 and six in 2023, as the reports state; aerosols and ozone the two within in 2026; 14 non-proposed control variables in the 2026 table.

## Licence

CC BY 4.0, as stated on page 122 ("This work is licensed under a CC BY 4.0 license unless otherwise credited"). The numbers in Table 7.1 for Richardson et al. (2023) are as the PHC report gives them.
