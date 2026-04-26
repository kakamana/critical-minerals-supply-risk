# Data Card - Critical Minerals Risk

## Dataset
| Layer | Source | Rows x cols | Purpose |
|-------|--------|-------------|---------|
| Trade-flow + production panel | Synthetic via `src/minerals_risk/data.py` | >= 30,000 x 8 | HHI + graph + classifier |

## Schema
- `mineral` (categorical, 12 minerals)
- `exporter` (str, country code)
- `importer` (str, country code)
- `year` (int)
- `tons` (float)
- `value_usd` (float)
- `production_share` (float, share of global mining for that mineral-year)
- `reserves_share` (float, share of global reserves for that mineral)

## Known limits
- Synthetic; magnitudes are illustrative.
- Substitution similarity graph is curated, not learned.
- Trade flows do not model midstream processing (e.g., rare-earth refining concentrated in one country).

## PII
None.

## Splits
- 80% train / 20% test by mineral-year row.

## Reproducing
```bash
python -m minerals_risk.data
```
Deterministic seed = 42.
