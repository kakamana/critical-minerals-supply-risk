"use client";

import { useState } from "react";

const API = process.env.NEXT_PUBLIC_API ?? "http://localhost:8000";

const MINERALS = ["Ga","Ge","In","Co","Li","Nd","Dy","Te","Pt","Pd","W","Mn"];

type Edge = { exporter: string; importer: string; value_usd: number };
type CentEntry = { country: string; value: number };
type RiskResult = {
  mineral: string;
  year: number;
  risk_score: number;
  hhi_prod: number;
  hhi_res: number;
  top_exporter_share: number;
  n_exporters_effective: number;
  dependency_graph: {
    n_nodes: number;
    n_edges: number;
    edges_top: Edge[];
    metrics: { in_degree_top: CentEntry[]; betweenness_top: CentEntry[]; pagerank_top: CentEntry[] };
  };
  alternative_paths: { target: string; path: string[]; cost: number }[];
  hhi_index: number;
};

export default function Home() {
  const [mineral, setMineral] = useState("Ga");
  const [res, setRes] = useState<RiskResult | null>(null);
  const [loading, setLoading] = useState(false);

  async function run() {
    setLoading(true);
    const r = await fetch(`${API}/risk`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mineral }),
    });
    setRes(await r.json());
    setLoading(false);
  }

  return (
    <main className="min-h-screen p-8 max-w-5xl mx-auto">
      <h1 className="text-3xl font-bold">Critical-Minerals Supply Risk</h1>
      <p className="opacity-70 mb-6">
        HHI concentration + country dependency graph + substitution paths.
      </p>

      <div className="grid grid-cols-2 gap-4 max-w-md">
        <Field label="Mineral">
          <select className="w-full rounded-lg border px-3 py-2" value={mineral}
                  onChange={(e) => setMineral(e.target.value)}>
            {MINERALS.map((m) => <option key={m}>{m}</option>)}
          </select>
        </Field>
        <button onClick={run} disabled={loading}
          className="self-end rounded-xl px-4 py-2 bg-black text-white disabled:opacity-50">
          {loading ? "Computing..." : "Score"}
        </button>
      </div>

      {res && (
        <>
          <div className="mt-8 grid grid-cols-3 gap-4">
            <Stat label="Risk score" value={(res.risk_score * 100).toFixed(1) + "%"} />
            <Stat label="HHI (prod)" value={res.hhi_prod.toFixed(3)} />
            <Stat label="Top exporter share" value={(res.top_exporter_share * 100).toFixed(1) + "%"} />
          </div>

          <div className="mt-6 rounded-2xl border p-4">
            <div className="text-xs uppercase opacity-60 mb-2">Risk gauge</div>
            <div className="w-full bg-gray-100 rounded-full h-3">
              <div className="h-3 rounded-full"
                   style={{
                     width: `${Math.max(0, Math.min(100, res.risk_score * 100))}%`,
                     background: res.risk_score > 0.66 ? '#dc2626' : res.risk_score > 0.4 ? '#f59e0b' : '#16a34a',
                   }}/>
            </div>
            <div className="mt-2 text-sm opacity-70">Effective exporters: {res.n_exporters_effective.toFixed(2)}</div>
          </div>

          <div className="mt-6 grid grid-cols-2 gap-4">
            <div className="rounded-2xl border p-4">
              <div className="text-xs uppercase opacity-60 mb-2">Dependency graph (top edges)</div>
              <ul className="text-sm space-y-1">
                {res.dependency_graph.edges_top.slice(0, 12).map((e, i) => (
                  <li key={i} className="flex justify-between">
                    <span>{e.exporter} -> {e.importer}</span>
                    <span className="font-mono">${(e.value_usd / 1e6).toFixed(1)}M</span>
                  </li>
                ))}
              </ul>
              <div className="mt-3 text-xs opacity-60">{res.dependency_graph.n_nodes} nodes / {res.dependency_graph.n_edges} edges</div>
            </div>
            <div className="rounded-2xl border p-4">
              <div className="text-xs uppercase opacity-60 mb-2">Alternative substitution paths</div>
              <ul className="text-sm space-y-1">
                {res.alternative_paths.map((p, i) => (
                  <li key={i} className="flex justify-between">
                    <span>{p.path.join(" -> ")}</span>
                    <span className="font-mono">cost {p.cost.toFixed(2)}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>

          <div className="mt-6 rounded-2xl border p-4">
            <div className="text-xs uppercase opacity-60 mb-2">Top by PageRank</div>
            <ul className="text-sm grid grid-cols-5 gap-2">
              {res.dependency_graph.metrics.pagerank_top.map((c) => (
                <li key={c.country} className="rounded-lg border px-2 py-1 text-center">
                  <div className="font-semibold">{c.country}</div>
                  <div className="font-mono text-xs opacity-70">{c.value.toFixed(3)}</div>
                </li>
              ))}
            </ul>
          </div>
        </>
      )}
    </main>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-2xl border p-4">
      <div className="text-xs uppercase tracking-wide opacity-60">{label}</div>
      <div className="text-2xl font-semibold mt-1">{value}</div>
    </div>
  );
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <label className="block">
      <div className="text-xs uppercase tracking-wide opacity-60 mb-1">{label}</div>
      {children}
    </label>
  );
}
