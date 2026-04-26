# Business Requirements - Critical Minerals Supply-Chain Risk

## 1. Problem Statement
Semi-fab buildout depends on a small basket of critical minerals (Ga, Ge, In, Co, Li, Nd, Dy, Te, ...). Concentration in single producer countries creates fragility that doesn't show up in commodity-price dashboards. Procurement and policy teams need a tool that scores each mineral's **supply-chain risk**, draws the **dependency graph**, and surfaces **substitution paths**.

## 2. Stakeholders
| Role | Interest | Success criterion |
|------|----------|-------------------|
| Procurement | Diversify suppliers | Top-3 alternative-source paths per mineral |
| Policy / Trade | Tariff + sanctions exposure | Per-country dependency view |
| Sustainability | Lifecycle / mining footprint | Source-cited intensity flags (future) |
| Strategy | Where to invest in alt materials | Substitution-path ranking |

## 3. Business Objectives
1. Compute an HHI per mineral over the production-share distribution.
2. Build a country-dependency directed graph from trade flows.
3. Train a binary LR classifier for "high-risk mineral" using HHI + reserves concentration + import-dependency features.
4. Surface 3+ substitution paths per mineral via shortest-path search on a mineral-similarity graph.

## 4. KPIs
| KPI | Definition | Target |
|-----|-----------|--------|
| AUC | risk classifier on synthetic-truth label | >= 0.85 |
| Substitution paths | # paths per mineral | >= 3 |
| /risk p95 latency | wall time | < 250 ms |
| Domain match | top-3 risky minerals match consensus | 3/3 |

## 5. Scope
**In scope:** 12 critical minerals; HHI + dependency graph + substitution.
**Out of scope:** mining ESG ratings; price-forecast back-test; chemical-substitution feasibility.

## 6. Constraints & Assumptions
- Synthetic trade flows aligned to plausible 2022 USGS Mineral Commodities Summaries shape.
- Substitution paths are heuristic over a curated similarity graph - not material-science feasibility studies.
