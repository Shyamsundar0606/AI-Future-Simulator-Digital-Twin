import Link from "next/link";
import ScoreCard from "./ScoreCard";

function formatDate(value) {
  if (!value) return "";
  return new Intl.DateTimeFormat("en", { month: "short", day: "numeric", year: "numeric" }).format(new Date(value));
}

export default function SimulationHistory({ simulations = [] }) {
  if (!simulations.length) {
    return (
      <section className="panel p-5">
        <h2 className="mb-2 text-lg font-semibold text-ink">Simulation History</h2>
        <p className="text-sm text-stone-600">No simulations yet. Run your first future simulation.</p>
      </section>
    );
  }

  return (
    <section className="panel p-5">
      <div className="mb-4 flex items-center justify-between">
        <h2 className="text-lg font-semibold text-ink">Simulation History</h2>
        <Link className="text-sm font-semibold text-pine" href="/results">View all</Link>
      </div>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {simulations.map((item) => (
          <article key={item.id} className="rounded-lg border border-stone-200 p-4">
            <div className="mb-3 flex items-start justify-between gap-3">
              <div>
                <h3 className="font-semibold text-ink">{item.scenario.title}</h3>
                <p className="mt-1 text-xs text-stone-500">{formatDate(item.created_at)}</p>
              </div>
              <Link className="btn-secondary !px-3 !py-1" href={`/results/${item.id}`}>View</Link>
            </div>
            <p className="mb-3 line-clamp-2 text-sm leading-6 text-stone-600">{item.summary}</p>
            <ScoreCard score={item.score} />
          </article>
        ))}
      </div>
    </section>
  );
}
