# Data Sources - Critical Minerals Risk

## Primary (synthetic)
| # | Source | Where | Notes |
|---|--------|-------|-------|
| 1 | Synthetic trade-flow + production panel | `src/minerals_risk/data.py::generate_panel` | 30k+ rows, seed=42 |

## Reference (cited, not loaded)
| Source | URL | Use |
|--------|-----|-----|
| USGS MCS 2023 | https://pubs.usgs.gov/periodicals/mcs2023/ | Calibration of production-share priors |
| IEA Critical Minerals | https://www.iea.org/topics/critical-minerals | Demand outlook |
| EU CRM list | https://single-market-economy.ec.europa.eu/sectors/raw-materials_en | Criticality framework |
| UN Comtrade | https://comtrade.un.org/ | Real trade-flow source for prod join |
| S&P Global | https://www.spglobal.com/ | Analyst commentary |

## Reproducing
```bash
python -m minerals_risk.data
# -> data/processed/minerals_panel.parquet
```
