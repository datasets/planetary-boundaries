Seven of the nine planetary boundaries, the limits within which the Earth system has stayed stable for the past 10,000 years, are now crossed, according to the Planetary Health Check 2026 from the Potsdam Institute for Climate Impact Research. In the 2023 assessment it was six; ocean acidification was first classed as crossed in the 2025 Planetary Health Check, and the 2026 report keeps it there. Only the ozone layer and the global aerosol load are within safe limits. This dataset gives the 14 measures (control variables) behind the nine boundaries, with each one's current value, reference baseline, boundary and high-risk level, in the 2026 assessment and in Richardson et al. (2023).

## What stands out

- **Seven crossed: climate, biosphere, land, freshwater, nitrogen and phosphorus, novel chemicals and, since the 2025 report, ocean acidification.** The ocean's aragonite saturation, a measure of how acidic seawater has become, is 2.85 against a boundary of 2.86, just past it. In 2023 it was 2.81 against a boundary of 2.75: the change in status comes from revised estimates and a revised boundary, not from a measured reversal.
- **Water and nutrients are far past their limits.** Human disturbance of river flows (22.6% of land area) and soil moisture (22.0%) is about 12 points above its reference level, nearly five times the 2.6 points the boundary allows. Nitrogen fixed for farming (165 million tonnes a year) is more than twice the boundary of 62, and phosphorus spread on cropland (18 million tonnes) nearly three times the boundary of 6.2.
- **CO2 is 426 ppm against a boundary of 350**, twice as far above the pre-industrial 280 ppm as the boundary allows; radiative forcing (3.10 watts per square metre against a boundary of 1) is in the high-risk zone.
- **Extinctions run at 100 to 1,000 per million species a year**, against a boundary of fewer than 10.
- **The ozone layer is the success story.** At 285.7 Dobson units it is within its boundary of 277, after the Montreal Protocol phased out ozone-depleting chemicals.

## Data

- `data/control-variables.csv`: one row per control variable and assessment (29 rows: 14 measures in PHC 2026 and in Richardson et al. 2023, plus the proposed South Asian aerosol boundary). Current value (as given, and as low and high numbers where it is a range), reference value, boundary, high-risk value, whether higher or lower is worse, the status computed from those numbers, and a summary measure: the current value's departure from its reference baseline as a multiple of the departure the boundary allows (1 = at the boundary).
- `data/boundaries.csv`: the nine boundaries, transgressed or within in 2023 and 2026.

## Caveats

- **Boundaries are scientific judgements, not measured thresholds.** Each is set conservatively below where scientists think the risk of large, possibly irreversible change rises, and some current values are uncertain ranges.
- **Measures were revised between the assessments.** The 2026 report changed methods for several variables: forest cover rose from about 59% to 64% because of better classification, not regrowth, and the forest boundary moved from 75% to 78%; the global phosphorus flow to the ocean is 4.4 million tonnes a year in 2026 against 22.6 in 2023, now within its boundary of 11. Compare 2023 and 2026 values with care.
- **Status here is computed from the table's numbers.** For untested synthetic chemicals (novel entities) the table sets no high-risk value; the report itself places novel entities and biosphere integrity in the high-risk zone.
- **The summary measure is DataHub's**, not the report's: it puts different variables on one scale, using the least bad end of a range, but equal multiples do not mean equal risk.
- **The report is not fully consistent on phosphorus.** Its summary (p.17) says the global phosphorus flow to the ocean is beyond the safe level, while its Table 7.1 gives 4.4 million tonnes a year against a boundary of 11. This dataset follows the table, so the global phosphorus variable is within; the process is transgressed through cropland phosphorus and nitrogen either way.

## Source and licence

Caesar, L., Sakschewski, B., et al. (2026), [Planetary Health Check 2026: A Scientific Assessment of the State of the Planet](https://publications.pik-potsdam.de/pubman/item/item_35009/component/file_35022/PlanetaryHealthCheck2026.pdf), Potsdam Institute for Climate Impact Research (PIK), doi:10.48485/pik.2026.25. Values transcribed from its Table 7.1 (page 107 of the report), which also gives the values of Richardson, K., et al. (2023), Earth beyond six of nine planetary boundaries, Science Advances 9, eadh2458. That ocean acidification was first classed as crossed in 2025 is from the [Planetary Health Check 2025 executive summary](https://www.planetaryhealthcheck.org/wp-content/uploads/PlanetaryHealthCheck2025_ExecutiveSummary.pdf). Retrieved 12 December 2026; the table page, licence page and summary pages are archived as text in `archive/`.

Licence: the report states "This work is licensed under a CC BY 4.0 license unless otherwise credited". Credit: PBScience, Potsdam Institute for Climate Impact Research, Planetary Health Check 2026.

## Upkeep

Frozen snapshot of the 2026 assessment, retrieved on 12 December 2026. The Planetary Health Check is published each September; a new edition means a new transcription of its summary table. `scripts/build.py` rebuilds both CSVs from `archive/table-7-1-transcribed.csv` with checks.
