"""Pull the ScenarioMIP-CMIP7 Low marker run (MESSAGEix-GLOBIOM-GAINS 2.1-M-R12,
"Low - SSP2 (Marker)") at native R12 resolution from the public IIASA
ScenarioMIP-CMIP7 release (ixmp4 platform `scenariomip-cmip7`,
https://scenariomip.apps.ece.iiasa.ac.at/), for the explorer's reference-run
overlay. No login or VPN needed.

Writes Data/scenariomip_cmip7_message_ssp2_low_regional.csv: the variables
the site cards use, World plus the 12 MESSAGE regions mapped to this archive's
region codes, on the 2020 to 2100 grid, plus a small manifest. Values are the
model's native reporting as served by the release (the World emissions in the
non-regional file are the release's harmonised series; the two differ
slightly). The extract is a small part of the release, shared under the
ScenarioMIP Explorer licence (CC BY 4.0 adapted to exclude reproducing a
substantial portion; https://scenariomip.apps.ece.iiasa.ac.at/license).

The first version of this file (7 Sept 2026) was pulled from the pre-release
submission database (IXSE_SSP_SUBMISSION, run version 27, scenario
"SSP2 - Low Emissions"); its values equal the public release's to machine
precision (checked 10 Dec 2026).

    uv run --no-project --python 3.12 --with pyam-iamc python Code/tools/pull_scenariomip_regional.py
"""
from __future__ import annotations

import json
import sys
import warnings
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "Data" / "scenariomip_cmip7_message_ssp2_low_regional.csv"
MANIFEST = ROOT / "Data" / "scenariomip_cmip7_message_ssp2_low_regional.manifest.json"

DB = "scenariomip-cmip7"
MODEL = "MESSAGEix-GLOBIOM-GAINS 2.1-M-R12"
SCENARIO = "Low - SSP2 (Marker)"
REGION_PREFIX = "MESSAGEix-GLOBIOM-GAINS 2.1-R12|"
REGIONS = {  # explorer native name -> this archive's code
    "North America": "NAM", "Western Europe": "WEU", "China": "CHN", "Eastern Europe": "EEU",
    "Former Soviet Union": "FSU", "Middle East and North Africa": "MEA",
    "Rest of Centrally Planned Asia": "RCPA", "Pacific OECD": "PAO",
    "Latin America and the Caribbean": "LAM", "Other Pacific Asia": "PAS",
    "South Asia": "SAS", "Sub-Saharan Africa": "AFR",
}
YEARS = [2020, 2025, 2030, 2035, 2040, 2045, 2050, 2055, 2060, 2070, 2080, 2090, 2100]
VARIABLES = [
    "Secondary Energy|Electricity|Solar", "Secondary Energy|Electricity|Wind",
    "Secondary Energy|Electricity|Hydro", "Secondary Energy|Electricity|Biomass",
    "Secondary Energy|Electricity|Geothermal",
    "Primary Energy|Coal", "Primary Energy|Oil", "Primary Energy|Gas",
    "Emissions|CO2", "Emissions|CO2|Energy and Industrial Processes",
    "Emissions|CH4", "Emissions|N2O", "Emissions|Kyoto Gases",
    "Carbon Removal|Geological Storage", "Carbon Capture|Geological Storage",
    "Carbon Sequestration|CCS|Fossil", "Carbon Sequestration|CCS|Industrial Processes",
]


def main() -> None:
    warnings.filterwarnings("ignore")
    import pyam
    regions = ["World"] + [REGION_PREFIX + r for r in REGIONS]
    df = pyam.read_iiasa(DB, model=MODEL, scenario=SCENARIO, variable=VARIABLES, region=regions)
    if df.empty:
        sys.exit("query returned no rows")
    long = df.as_pandas() if hasattr(df, "as_pandas") else df.data
    long = long[long["year"].isin(YEARS)].copy()
    long["region"] = long["region"].map(lambda r: "World" if r == "World" else REGIONS.get(r.replace(REGION_PREFIX, ""), r))
    wide = (long.pivot_table(index=["model", "scenario", "region", "variable", "unit"],
                             columns="year", values="value", aggfunc="first").reset_index())
    wide.columns = [str(c) for c in wide.columns]
    wide = wide.sort_values(["region", "variable"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wide.to_csv(OUT, index=False)
    missing = sorted(set(VARIABLES) - set(wide["variable"]))
    MANIFEST.write_text(json.dumps({
        "pulled": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "platform": DB, "source": "https://scenariomip.apps.ece.iiasa.ac.at/",
        "licence": "https://scenariomip.apps.ece.iiasa.ac.at/license",
        "model": MODEL, "scenario": SCENARIO,
        "regions": sorted(wide["region"].unique().tolist()),
        "n_variables": int(wide["variable"].nunique()), "variables_missing": missing,
    }, indent=2))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(wide)} rows, {wide['region'].nunique()} regions, "
          f"{wide['variable'].nunique()} variables; missing {missing}")


if __name__ == "__main__":
    main()
