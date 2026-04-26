# Model Card - Critical Minerals Risk

## Intended use
Decision aid for procurement, policy, and strategy teams to score critical-mineral supply-chain risk and surface substitution paths.

## Inputs
30,000+ row synthetic trade-flow + production panel (`data/processed/minerals_panel.parquet`).

## Algorithm
- HHI per mineral (production + reserves).
- networkx country-dependency DiGraph + centrality metrics.
- sklearn LogisticRegression risk classifier on HHI-derived features.
- networkx shortest-path on a curated 12-mineral substitution graph.

## Limitations
- Synthetic; not a substitute for USGS / Comtrade.
- Substitution graph is a heuristic, not a material-science endorsement.
- Country labels are concentration metrics, not geopolitical judgements.

## Ethical considerations
- Country shares are reported as concentration metrics, not blame.
- Substitution suggestions are engineering hints; final material choices need lab + supply tests.
