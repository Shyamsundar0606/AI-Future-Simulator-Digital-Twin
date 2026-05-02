import ScoreCard from "./ScoreCard";
import RoadmapTimeline from "./RoadmapTimeline";
import RAGSourceList from "./RAGSourceList";

function TextBlock({ title, value }) {
  return (
    <div>
      <h4 className="mb-1 text-sm font-semibold text-ink">{title}</h4>
      <p className="whitespace-pre-line text-sm leading-6 text-stone-700">{value}</p>
    </div>
  );
}

export default function SimulationResultCard({ result }) {
  return (
    <article className="panel p-5">
      <div className="mb-4 flex flex-col gap-3 md:flex-row md:items-start md:justify-between">
        <div>
          <span className="rounded-full bg-saffron/20 px-3 py-1 text-xs font-semibold text-stone-800">
            {result.scenario?.category || "Career"}
          </span>
          <h3 className="mt-3 text-xl font-semibold text-ink">{result.scenario?.title}</h3>
          <p className="mt-2 text-sm leading-6 text-stone-700">{result.summary}</p>
        </div>
        <div className="w-full md:w-48">
          <ScoreCard score={result.score} />
        </div>
      </div>
      <div className="grid gap-4 md:grid-cols-2">
        <TextBlock title="Strengths" value={result.strengths} />
        <TextBlock title="Weaknesses" value={result.weaknesses} />
        <TextBlock title="Opportunities" value={result.opportunities} />
        <TextBlock title="Risks" value={result.risks} />
        <TextBlock title="Skill gaps" value={result.skill_gaps} />
      </div>
      <div className="mt-5">
        <RoadmapTimeline result={result} />
      </div>
      <RAGSourceList sources={result.rag_sources || []} />
    </article>
  );
}
