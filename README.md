# Sleep and reaction speed

Does a single night without sleep reduce the speed of attention-related responses?

![Paired sleep and reaction-speed results](sleep-and-reaction-speed.png)

Secondary analysis of open research data, not a new clinical experiment.

## Data

Elmenhorst et al. (2026), PLOS Biology. [Paper](https://doi.org/10.1371/journal.pbio.3003816), [S4 participant-level cognitive data](https://doi.org/10.1371/journal.pbio.3003816.s007), [S3 published summary](https://doi.org/10.1371/journal.pbio.3003816.s003).

The parent study randomized 40 participants, but S4 contains only 20 people in the sleep-deprivation group, with two observations per person. All 40 rows were complete and unique by participant and session. No control PVT records are present in S4. The source data contain participant-level reaction *speed* summaries (reciprocal seconds), not raw response times.

## Results

- Mean reaction speed fell from 4.3573 to 4.09675 reciprocal seconds (-5.98%); 15/20 participants' mean speed declined.
- The speed of the slowest 10% of responses fell from 3.52625 to 3.21775 reciprocal seconds (-8.75%); 14/20 participants declined on that measure.
- Paired mean differences and uncertainty estimates are in results.json. The exploratory difference between percentage changes in the two metrics is not clearly different from zero (95% CI includes zero). Do not infer that slowest reactions were significantly more affected.
- The descriptive means and standard deviations match the published S3 table to its reported precision. The paired tests here are secondary analyses, not replications of the paper's stated between-group comparison.

## Reproduce

Install Python dependencies from requirements.txt. Run python analysis.py (automatically downloads public S4 data from PLOS if not already present), then python visual.py.

## Limitations

Acute total deprivation is not representative of typical daily variations in sleep hours. The cognitive outcome is sustained attention, not general intelligence or all cognitive functions. S4 does not include control-group cognitive measures or raw individual trial data, so this reanalysis cannot estimate the original control-adjusted effect or lapse rates. Small sample limits generalization. Group-relative changes are not mean individual percentage changes.

Broader context: [Wüst et al. (2024), systematic review of one night of partial sleep restriction](https://doi.org/10.1016/j.smrv.2024.101940), which reported evidence of poorer sustained attention, not consistent impairment across every cognitive domain.
