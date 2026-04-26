# Methodology - Critical-Minerals Supply-Chain Risk

Three layers:
1. **HHI concentration index** per mineral over production share.
2. **Dependency graph** of countries via trade flows.
3. **Risk classifier + substitution paths** for downstream-action support.

> Production model envisions a graph neural network for substitution-path
> learning. The notebook stays networkx + sklearn for Dataiku compatibility.

## 1. HHI

For mineral $m$ with producer-country shares $s_{c,m}$ summing to 1:

$$ \text{HHI}_m = \sum_{c} s_{c,m}^{2}. $$

A market with one producer at 100% has HHI = 1.0; with 10 equal producers, 0.1. We compute HHI on
production share *and* reserves share, then take the max as the conservative concentration signal.

## 2. Dependency graph

Build a `networkx.DiGraph` $G_m = (V, E)$ for each mineral, where edges are trade flows weighted by value.
Compute node-level metrics:
- in-degree centrality
- betweenness centrality (top transit countries)
- weighted PageRank (importer leverage)

For a focal mineral, the **fragility metric** is

$$ F_m = \alpha \cdot \text{HHI}_m^{\text{prod}} + \beta \cdot \text{HHI}_m^{\text{res}} + \gamma \cdot (1 - \text{div}_m), $$

with $\text{div}_m$ the effective number of suppliers $1 / \text{HHI}^{\text{prod}}_m$. We report this alongside the LR classifier score.

## 3. Risk classifier

Binary target: `is_high_risk` (synthetic ground truth tied to HHI bucket and import-dependency).

$$ p(\text{high\_risk} \mid x) = \sigma(\beta^\top x), $$

with features: HHI_prod, HHI_res, top_exporter_share, mean_importer_dependency, network_betweenness.

## 4. Substitution paths

Curated similarity graph over 12 minerals (e.g., Ga -> In, Nd -> Pr/Sm, Li -> Na for some battery chemistries). For a focal mineral, return the **k=3 shortest paths** to alternative minerals that meet a usability threshold.

## 5. Cross-validation
- Standard 5-fold for the LR classifier on the per-(mineral, year) panel.
- Leave-one-mineral-out: hold out a mineral entirely and check that HHI alone separates risk reasonably.

## 6. References
- USGS - *Mineral Commodity Summaries*, 2023.
- IEA - *The Role of Critical Minerals in Clean Energy Transitions*, 2021.
- European Commission - *Critical Raw Materials*, 2023.
- Hirschman - *The Paternity of an Index* (HHI), American Economic Review, 1964.
- Cordell, Drangert, White - *The story of phosphorus: global food security and food for thought*, 2009 (analogy for substitution-cost framing).
- Wood Mackenzie / S&P Global - public mineral-criticality assessments.
