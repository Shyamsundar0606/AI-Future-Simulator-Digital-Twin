"use client";

import { use, useEffect, useState } from "react";
import Link from "next/link";
import AgentActivityTimeline from "@/components/AgentActivityTimeline";
import Navbar from "@/components/Navbar";
import LoadingState from "@/components/LoadingState";
import SimulationResultCard from "@/components/SimulationResultCard";
import { simulationApi } from "@/lib/api";

export default function ResultDetailPage({ params }) {
  const { id } = use(params);
  const [result, setResult] = useState(null);
  const [activities, setActivities] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([
      simulationApi.get(id).catch(() => null),
      simulationApi.activities(id).catch(() => []),
    ]).then(([resultData, activityData]) => {
      setResult(resultData);
      setActivities(activityData);
      setLoading(false);
    });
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
        {loading ? (
          <LoadingState />
        ) : result ? (
          <div className="grid gap-5">
            <SimulationResultCard result={result} />
            <AgentActivityTimeline activities={activities} />
          </div>
        ) : (
          <p>Result not found.</p>
        )}
      </main>
    </>
  );
}
