import { CheckCircle2 } from "lucide-react";

export default function ScenarioCard({ title, selected, onToggle }) {
  return (
    <button
      type="button"
      onClick={() => onToggle(title)}
      className={`flex min-h-28 flex-col justify-between rounded-lg border p-4 text-left transition ${
        selected ? "border-pine bg-pine/10" : "border-stone-200 bg-white hover:border-pine"
      }`}
    >
      <div className="flex items-start justify-between gap-3">
        <h3 className="font-semibold text-ink">{title}</h3>
        {selected && <CheckCircle2 className="h-5 w-5 shrink-0 text-pine" />}
      </div>
      <p className="mt-3 text-sm text-stone-600">Compare this future against your skills, goals, time, and risk.</p>
    </button>
  );
}
