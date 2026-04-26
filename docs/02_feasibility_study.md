# Feasibility Study - Critical Minerals Risk

## 1. Data feasibility
- **Synthetic corpus:** `src/minerals_risk/data.py` generates >= 30,000 mineral x exporter x importer x year rows. Production share + reserves share are anchored to plausible 2022 USGS shapes (e.g., China dominates rare-earth processing).
- **Production extension:** swap in real UN Comtrade + USGS MCS + EIA / IEA strategic-metals reports.

## 2. Technical feasibility
- **Algorithmic shortlist**
  - HHI: closed form per mineral.
  - Dependency graph: networkx DiGraph weighted by trade value.
  - Risk classifier: sklearn `LogisticRegression` on (HHI, reserves HHI, top-exporter share, import dependency).
  - Substitution: shortest-path / k-shortest-paths over a curated similarity graph (12 nodes, ~30 edges).
- **Compute:** trivial; <1 s for the demo.

## 3. Economic feasibility
| Line item | Monthly cost |
|-----------|--------------|
| 1x small container | ~$8 |
| Storage | ~$1 |
| **Total** | **~$9 / mo** |

## 4. Operational feasibility
- **Refresh:** annually when USGS MCS publishes.
- **Monitoring:** simple drift on HHI shifts year over year.

## 5. Ethical feasibility
- Country labels are sensitive; output frames concentration, not blame.
- Substitution paths are **engineering heuristics**, not material-science verdicts.

## 6. Recommendation
**Go.** Public USGS data exists; the synthetic corpus matches its shape and the network/HHI panel is uncommon in public dashboards.
