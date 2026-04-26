"""Inference: build a risk + dependency-graph + substitution payload for one mineral."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import pandas as pd

from . import models
from .features import (
    add_synthetic_label,
    hhi,
    per_mineral_features,
)

PROCESSED = Path(__file__).resolve().parents[2] / "data" / "processed"


@lru_cache(maxsize=1)
def _load_panel() -> pd.DataFrame:
    return pd.read_parquet(PROCESSED / "minerals_panel.parquet")


@lru_cache(maxsize=1)
def _features_with_label() -> pd.DataFrame:
    panel = _load_panel()
    feats = per_mineral_features(panel)
    return add_synthetic_label(feats)


@lru_cache(maxsize=1)
def _classifier():
    feats = _features_with_label()
    try:
        return models.load("risk_classifier.pkl")
    except FileNotFoundError:
        return models.train_risk_classifier(feats)


def risk(mineral: str, year: int | None = None) -> dict:
    panel = _load_panel()
    if mineral not in set(panel["mineral"]):
        raise ValueError(f"unknown mineral '{mineral}'")
    if year is None:
        year = int(panel["year"].max())

    feats = _features_with_label()
    row = feats[(feats["mineral"] == mineral) & (feats["year"] == year)].iloc[0]
    clf = _classifier()
    p = float(clf.predict_proba(row[["hhi_prod","hhi_res","top_exporter_share","mean_importer_dependency","n_exporters_effective"]].to_frame().T)[:, 1][0])

    g = models.build_country_graph(panel, mineral=mineral, year=year)
    net = models.network_metrics(g)
    edges = [
        {"exporter": u, "importer": v, "value_usd": float(d.get("weight", 0.0))}
        for u, v, d in g.edges(data=True)
    ]
    edges.sort(key=lambda e: -e["value_usd"])
    paths = models.substitution_paths(mineral, k=3)

    return {
        "mineral": mineral,
        "year": year,
        "risk_score": p,
        "hhi_prod": float(row["hhi_prod"]),
        "hhi_res": float(row["hhi_res"]),
        "top_exporter_share": float(row["top_exporter_share"]),
        "n_exporters_effective": float(row["n_exporters_effective"]),
        "dependency_graph": {
            "n_nodes": g.number_of_nodes(),
            "n_edges": g.number_of_edges(),
            "edges_top": edges[:25],
            "metrics": net,
        },
        "alternative_paths": paths,
        "hhi_index": float(row["hhi_prod"]),
    }
