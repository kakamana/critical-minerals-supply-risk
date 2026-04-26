"""FastAPI for Critical-Minerals Supply-Chain Risk."""
from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Critical Minerals Risk", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class RiskRequest(BaseModel):
    mineral: str = Field(min_length=1, max_length=8)
    year: int | None = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/risk")
def risk(req: RiskRequest):
    try:
        from minerals_risk.serve import risk as _risk
        return _risk(req.mineral, req.year)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=f"panel not built yet: {exc}")
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc))
