"use client";

import { useEffect, useState } from "react";
import Navbar from "@/components/Navbar";
import LoadingState from "@/components/LoadingState";
import SimulationResultCard from "@/components/SimulationResultCard";
import { simulationApi } from "@/lib/api";

export default function ResultsPage() {
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    simulationApi.list().then(setResults).catch(() => []).finally(() => setLoading(false));
  }, []);

  const best = [...results].sort((a, b) => b.score - a.score)[0];

  return (
    <>
      <Navbar />
      <main className="mx-auto max-w-6xl px-4 py-8">
        <div className="mb-6">
          <p className="text-sm font-semibold text-pine">Comparison</p>
          <h1 className="text-3xl font-semibold text-ink">Simulation Results</h1>
          {best && <p className="mt-2 text-stone-600">Overall recommendation: start with {best.scenario.title}.</p>}
        </div>
        {loading ? <LoadingState /> : <div className="grid gap-5">{results.map((item) => <SimulationResultCard key={item.id} result={item} />)}</div>}
      </main>
    </>
  );
}
