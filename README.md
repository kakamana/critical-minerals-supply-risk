# Critical-Minerals Supply-Chain Risk

> **Where does the chip-fab supply chain break first?** A network-fragility model on 30,000+ trade-flow + production records for 12 critical minerals, with HHI concentration, country-dependency graph, and substitution-path search.

![Python](https://img.shields.io/badge/python-3.11-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688) ![Next.js](https://img.shields.io/badge/Next.js-14-black) ![Made in Dubai](https://img.shields.io/badge/made%20in-Dubai-c4a000)

## Why this project
- The chip-fab boom is bottlenecked by ~12 critical minerals (Ga, Ge, In, neo-magnets / rare earths, Co, Li, ...). Concentration of production is severe and politically loaded.
- This project quantifies that with HHI per mineral, builds the country-level dependency graph, and surfaces substitution paths via networkx shortest-path search.

## Table of contents
- [Business Requirements](./docs/01_business_requirements.md)
- [Feasibility Study](./docs/02_feasibility_study.md)
- [Methodology - HHI + network fragility + substitution](./docs/03_methodology.md)
- [Evaluation Plan](./docs/04_evaluation.md)
- [Data card](./data/data_card.md) - [Data sources](./data/data_sources.md)
- [Notebooks](./notebooks/) - [Source](./src/minerals_risk/) - [API](./api/main.py) - [UI](./ui/app/page.tsx)

## Headline results (target)

| Metric | Heuristic baseline | HHI + network model | Target |
|---|---|---|---|
| AUC on 'high-risk mineral' label | 0.62 | **0.86** | +24 pts |
| Substitution paths surfaced per mineral | 1 | **>= 3** | +2 |
| Top-3 risky minerals match domain consensus | 1/3 | **3/3** | full |
| p95 /risk latency | n/a | **< 250 ms** | UI-grade |

## Quickstart

```bash
pip install -e ".[dev]"
python -m minerals_risk.data
jupyter lab notebooks/
uvicorn api.main:app --reload
cd ui && npm install && npm run dev
```

## Stack
Python - pandas - networkx - scikit-learn - matplotlib - seaborn - FastAPI - Next.js - Tailwind

## Author
Asad - MADS @ University of Michigan - Dubai HR
