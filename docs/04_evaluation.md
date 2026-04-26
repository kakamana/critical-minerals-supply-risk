# Evaluation Plan - Critical Minerals Risk

## 1. Headline scorecard
| Method | AUC | F1 | Recall@top-25% |
|--------|-----|----|----------------|
| HHI threshold (baseline) | - | - | - |
| LR classifier | - | - | - |

## 2. Substitution quality
- Each mineral surfaces >= 3 distinct paths.
- Top-1 path matches a domain-known substitution where possible.

## 3. Slice analysis
- By mineral category (battery / magnet / semiconductor / catalyst).
- By year (HHI drift).

## 4. Robustness
- Drop the top exporter for a focal mineral; recompute HHI; report shift.
- Inject 10% noise on trade values; LR AUC shift <= 2 pts.

## 5. Deployment readiness
- [ ] AUC >= 0.85 on synthetic test
- [ ] /risk p95 latency < 250 ms
- [ ] Top-3 risky minerals match domain consensus
- [ ] Substitution paths >= 3 per focal mineral
- [ ] Country-labels framed as concentration, not blame
