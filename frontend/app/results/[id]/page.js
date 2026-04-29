"use client";

import { use, useEffect, useState } from "react";
import Link from "next/link";
import Navbar from "@/components/Navbar";
import LoadingState from "@/components/LoadingState";
import SimulationResultCard from "@/components/SimulationResultCard";
import { simulationApi } from "@/lib/api";

export default function ResultDetailPage({ params }) {
  const { id } = use(params);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    simulationApi.get(id).then(setResult).catch(() => null).finally(() => setLoading(false));
  }, [id]);

  return (
    <>
      <Navbar />
      <main className="mx-auto max-w-6xl px-4 py-8">
        <div className="mb-6 flex items-end justify-between">
          <div>
            <p className="text-sm font-semibold text-pine">Detailed future</p>
            <h1 className="text-3xl font-semibold text-ink">Result</h1>
          </div>
          <Link className="btn-secondary" href="/results">All Results</Link>
        </div>
        {loading ? <LoadingState /> : result ? <SimulationResultCard result={result} /> : <p>Result not found.</p>}
      </main>
    </>
  );
}
