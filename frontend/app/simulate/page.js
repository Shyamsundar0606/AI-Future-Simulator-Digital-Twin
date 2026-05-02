"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { BookOpen, Sparkles } from "lucide-react";
import Navbar from "@/components/Navbar";
import LoadingState from "@/components/LoadingState";
import ScenarioCard from "@/components/ScenarioCard";
import { knowledgeApi, simulationApi } from "@/lib/api";

const paths = ["AI Engineer", "Data Scientist", "Startup Founder", "Product Manager", "Research Engineer", "Freelancer"];
const demoPaths = ["AI Security Engineer", "SOC Analyst / Detection Engineer", "Cybersecurity Startup Founder"];

export default function SimulatePage() {
  const router = useRouter();
  const [selected, setSelected] = useState(demoPaths);
  const [loading, setLoading] = useState(false);
  const [sourceCount, setSourceCount] = useState(0);
  const [error, setError] = useState("");

  useEffect(() => {
    knowledgeApi.documents().then((docs) => setSourceCount(docs.length)).catch(() => setSourceCount(0));
  }, []);

  function toggle(path) {
    setSelected((current) => (current.includes(path) ? current.filter((item) => item !== path) : [...current, path]));
  }

  async function run() {
    setLoading(true);
    setError("");
    try {
      const data = await simulationApi.run({ selected_paths: selected, custom_scenarios: [] });
      const first = data.results?.[0]?.id;
      router.push(first ? `/results/${first}` : "/dashboard");
    } catch (err) {
      setError(err.message);
      setLoading(false);
    }
  }

  return (
    <>
      <Navbar />
      <main className="mx-auto max-w-6xl px-4 py-8">
        <div className="mb-6 flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-sm font-semibold text-pine">Scenario lab</p>
            <h1 className="text-3xl font-semibold text-ink">Run a simulation</h1>
            <p className="mt-2 text-stone-600">Choose paths or use the defaults from your profile.</p>
            <p className="mt-2 inline-flex items-center gap-2 rounded-full bg-pine/10 px-3 py-1 text-sm font-semibold text-pine">
              <BookOpen className="h-4 w-4" />
              Using {sourceCount} knowledge source{sourceCount === 1 ? "" : "s"}
            </p>
          </div>
          <button className="btn-primary" disabled={loading || selected.length === 0} onClick={run}>
            <Sparkles className="h-4 w-4" />
            Simulate
          </button>
        </div>
        {loading && <LoadingState label="Running local agents and checking Ollama..." />}
        {error && <p className="mb-4 rounded-lg bg-coral/10 px-4 py-3 text-sm text-coral">{error}</p>}
        <section className="mb-6">
          <h2 className="mb-3 text-lg font-semibold">Demo cybersecurity paths</h2>
          <div className="grid gap-4 md:grid-cols-3">
            {demoPaths.map((path) => <ScenarioCard key={path} title={path} selected={selected.includes(path)} onToggle={toggle} />)}
          </div>
        </section>
        <section>
          <h2 className="mb-3 text-lg font-semibold">General paths</h2>
          <div className="grid gap-4 md:grid-cols-3">
            {paths.map((path) => <ScenarioCard key={path} title={path} selected={selected.includes(path)} onToggle={toggle} />)}
          </div>
        </section>
      </main>
    </>
  );
}
