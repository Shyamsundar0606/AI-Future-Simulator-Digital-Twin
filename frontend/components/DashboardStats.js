import { Activity, BarChart3, Trophy } from "lucide-react";
import ScoreCard from "./ScoreCard";

function StatCard({ icon: Icon, label, value, detail }) {
  return (
    <section className="panel p-5">
      <div className="mb-3 flex items-center justify-between">
        <span className="text-sm font-medium text-stone-600">{label}</span>
        <Icon className="h-5 w-5 text-pine" />
      </div>
      <p className="text-2xl font-semibold text-ink">{value}</p>
      {detail && <p className="mt-2 text-sm text-stone-600">{detail}</p>}
    </section>
  );
}

export default function DashboardStats({ summary }) {
  const total = summary?.total_simulations || 0;
  const average = summary?.average_score || 0;
  const best = summary?.best_scoring_path;
  const latest = summary?.latest_simulation;

  return (
    <div className="grid gap-4 md:grid-cols-3">
      <StatCard icon={Activity} label="Total simulations" value={total} detail={latest ? `Latest: ${latest.scenario.title}` : "No runs yet"} />
      <section className="panel p-5">
        <div className="mb-3 flex items-center justify-between">
          <span className="text-sm font-medium text-stone-600">Best path</span>
          <Trophy className="h-5 w-5 text-saffron" />
        </div>
        <p className="text-lg font-semibold text-ink">{best?.scenario?.title || "No simulations yet"}</p>
        {best && <div className="mt-3"><ScoreCard score={best.score} /></div>}
      </section>
      <StatCard icon={BarChart3} label="Average score" value={`${Math.round(average)}/100`} detail="Across saved simulations" />
    </div>
  );
}
