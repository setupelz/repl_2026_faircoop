# Citation, Data Sources and Licensing

## The paper

Pelz, S., Fricko, O., Riahi, K., Pachauri, S., Brutschin, E., Rogelj, J.,
Krey, V., Johnstone, I., Vinca, A., Schleussner, C.-F., Kikstra, J. and
Gidden, M.J. (2026). Equitable cooperation deepens the solution space for high
ambition pathways. *Environmental Research Letters*.
https://doi.org/10.1088/1748-9326/aea34d

## This archive

Cite the archive by its Zenodo concept DOI, https://doi.org/10.5281/zenodo.22686495,
which resolves to the latest release, or via `CITATION.cff`. The version
published with the paper is v1.0.0 (https://doi.org/10.5281/zenodo.22686496).

## MESSAGEix-GLOBIOM-GAINS Scenario Data

The scenario data used in this replication archive is derived from the
MESSAGEix-GLOBIOM-GAINS integrated assessment model developed at the
International Institute for Applied Systems Analysis (IIASA).

## Data Access

The per-scenario reporting workbooks (`Data/*.xlsx`) and the assembled dataset
(`Data/scenario_set_reporting.csv`) are too large to track in git and are
attached to the `v1.0.0` release instead:
https://github.com/setupelz/repl_2026_faircoop/releases/tag/v1.0.0

Contact: Dr. Setu Pelz, Energy, Climate, and Environment Program, IIASA,
pelz@iiasa.ac.at

The small derived input `Data/fairshare_allocations.csv` is tracked in the
repository.

## Fair-Share Allocations

Regional fair-share budget allocations are computed with the
[fair-shares](https://github.com/setupelz/fair-shares) library
(`Code/tools/compute_fairshares.py`), reproducing the allocation method used
inside the model.

## Licensing

- Code: MIT License
- Processed data: CC-BY 4.0
- Scenario data (the 32 reporting workbooks `Data/*.xlsx` and the assembled
  dataset `Data/scenario_set_reporting.csv`): CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/)
- ScenarioMIP-CMIP7 extracts (`Data/scenariomip_cmip7_message_ssp2_low*.csv`):
  ScenarioMIP Explorer licence, CC BY 4.0 adapted to exclude reproducing a
  substantial portion of the database
  (https://scenariomip.apps.ece.iiasa.ac.at/license); see `Data/README.md`
