"""Risk classifier + dependency graph + substitution-path search."""
from __future__ import annotations

from pathlib import Path

import joblib
import networkx as nx
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import Pipeline

from .features import (
    NUMERIC_FEATURES,
    build_feature_pipeline,
)

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------- classifier


def train_risk_classifier(features: pd.DataFrame) -> Pipeline:
    pipe = Pipeline(
        steps=[
            ("preproc", build_feature_pipeline()),
            ("lr", LogisticRegression(max_iter=500, C=1.0)),
        ]
    )
    X = features[NUMERIC_FEATURES]
    y = features["is_high_risk"].values
    pipe.fit(X, y)
    return pipe


def evaluate_classifier(pipe: Pipeline, features: pd.DataFrame) -> dict:
    p = pipe.predict_proba(features[NUMERIC_FEATURES])[:, 1]
    yhat = (p >= 0.5).astype(int)
    y = features["is_high_risk"].values
    auc = float(roc_auc_score(y, p)) if len(set(y)) > 1 else float("nan")
    acc = float((yhat == y).mean())
    return {"auc": auc, "accuracy": acc, "n": int(len(y))}


# ---------------------------------------------------------------- dependency graph


def build_country_graph(panel: pd.DataFrame, mineral: str, year: int | None = None) -> nx.DiGraph:
    """Edges = exporter -> importer, weight = total trade value (USD)."""
    sub = panel[panel["mineral"] == mineral]
    if year is not None:
        sub = sub[sub["year"] == year]
    g = nx.DiGraph()
    agg = sub.groupby(["exporter", "importer"])["value_usd"].sum().reset_index()
    for _, row in agg.iterrows():
        g.add_edge(str(row["exporter"]), str(row["importer"]), weight=float(row["value_usd"]))
    return g


def network_metrics(g: nx.DiGraph) -> dict:
    if g.number_of_nodes() == 0:
        return {"in_degree_top": [], "betweenness_top": [], "pagerank_top": []}
    indeg = sorted(g.in_degree(weight="weight"), key=lambda kv: -kv[1])[:5]
    bet = sorted(nx.betweenness_centrality(g.to_undirected(), weight="weight").items(), key=lambda kv: -kv[1])[:5]
    pr = sorted(nx.pagerank(g, weight="weight").items(), key=lambda kv: -kv[1])[:5]
    return {
        "in_degree_top": [{"country": k, "value": float(v)} for k, v in indeg],
        "betweenness_top": [{"country": k, "value": float(v)} for k, v in bet],
        "pagerank_top": [{"country": k, "value": float(v)} for k, v in pr],
    }


# ---------------------------------------------------------------- substitution graph


# Curated similarity graph - 12 minerals + a few illustrative substitution edges.
_SUB_EDGES = [
    ("Ga", "In",  0.6),  # both compound semi
    ("In", "Sn",  0.5),  # ITO context
    ("Ga", "Si",  0.8),  # for some power-electronic uses
    ("Co", "Ni",  0.4),  # battery cathode partial sub
    ("Co", "Mn",  0.5),  # battery cathode partial sub
    ("Li", "Na",  0.6),  # Na-ion alt chemistry
    ("Nd", "Pr",  0.3),  # rare-earth magnet partial swap
    ("Nd", "Sm",  0.5),  # SmCo magnets
    ("Dy", "Tb",  0.3),  # heavy REE swap
    ("Pt", "Pd",  0.5),  # autocatalyst sub
    ("Pd", "Pt",  0.5),
    ("Te", "Se",  0.6),  # CdTe vs CIGS
    ("W",  "Mo",  0.6),  # carbide alt
    ("Mn", "Fe",  0.6),  # in some alloys
]


def substitution_graph() -> nx.Graph:
    g = nx.Graph()
    for a, b, w in _SUB_EDGES:
        # Lower weight = harder substitution => convert similarity to a path "cost".
        g.add_edge(a, b, weight=1.0 / max(w, 1e-3))
    return g


def substitution_paths(focal: str, k: int = 3) -> list[dict]:
    g = substitution_graph()
    if focal not in g:
        return []
    paths = []
    for tgt in g.nodes():
        if tgt == focal:
            continue
        try:
            p = nx.shortest_path(g, focal, tgt, weight="weight")
            cost = nx.shortest_path_length(g, focal, tgt, weight="weight")
            paths.append({"target": tgt, "path": p, "cost": round(cost, 3)})
        except nx.NetworkXNoPath:
            continue
    paths.sort(key=lambda r: r["cost"])
    return paths[:k]


def save(obj, name: str) -> Path:
    path = MODEL_DIR / name
    joblib.dump(obj, path)
    return path


def load(name: str):
    return joblib.load(MODEL_DIR / name)
