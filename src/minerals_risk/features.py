"""Feature engineering for the minerals risk classifier."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

NUMERIC_FEATURES = [
    "hhi_prod",
    "hhi_res",
    "top_exporter_share",
    "mean_importer_dependency",
    "n_exporters_effective",
]


def hhi(shares: pd.Series) -> float:
    """Closed-form Herfindahl-Hirschman index from a normalized share series."""
    s = shares.astype(float).clip(lower=0).values
    tot = s.sum()
    if tot <= 0:
        return 0.0
    s = s / tot
    return float((s ** 2).sum())


def per_mineral_features(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate the trade-flow panel into one row per (mineral, year)."""
    rows = []
    for (mineral, year), sub in df.groupby(["mineral", "year"]):
        prod_share_by_exp = sub.groupby("exporter")["production_share"].first()
        res_share_by_exp  = sub.groupby("exporter")["reserves_share"].first()
        h_prod = hhi(prod_share_by_exp)
        h_res  = hhi(res_share_by_exp)
        top_exp_share = float(prod_share_by_exp.max()) if len(prod_share_by_exp) else 0.0
        # Importer dependency: for each importer, what fraction of value comes from the top exporter for that mineral?
        deps = []
        for _, isub in sub.groupby("importer"):
            tot_v = float(isub["value_usd"].sum())
            if tot_v <= 0:
                continue
            per_exp = isub.groupby("exporter")["value_usd"].sum() / tot_v
            deps.append(float(per_exp.max()))
        mean_imp_dep = float(np.mean(deps)) if deps else 0.0
        rows.append(dict(
            mineral=mineral,
            year=year,
            hhi_prod=h_prod,
            hhi_res=h_res,
            top_exporter_share=top_exp_share,
            mean_importer_dependency=mean_imp_dep,
            n_exporters_effective=1.0 / max(h_prod, 1e-6),
        ))
    return pd.DataFrame(rows)


def add_synthetic_label(features: pd.DataFrame) -> pd.DataFrame:
    """Synthetic 'is_high_risk' label tied to a noisy combination of features.

    We use this to validate the LR classifier in the absence of ground truth.
    """
    rng = np.random.default_rng(123)
    score = (
        0.45 * features["hhi_prod"]
        + 0.25 * features["hhi_res"]
        + 0.20 * features["top_exporter_share"]
        + 0.10 * features["mean_importer_dependency"]
    )
    noise = rng.normal(0, 0.05, size=len(features))
    out = features.copy()
    out["is_high_risk"] = (score + noise > 0.55).astype(int)
    out["risk_score_truth"] = score
    return out


def build_feature_pipeline() -> Pipeline:
    numeric = Pipeline(steps=[("scaler", StandardScaler())])
    pre = ColumnTransformer(transformers=[("num", numeric, NUMERIC_FEATURES)])
    return Pipeline(steps=[("pre", pre)])
