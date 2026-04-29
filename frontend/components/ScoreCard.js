export default function ScoreCard({ score }) {
  const value = Math.round(score || 0);
  return (
    <div>
      <div className="mb-2 flex items-center justify-between text-sm">
        <span className="font-medium text-stone-700">Fit score</span>
        <span className="font-semibold text-ink">{value}/100</span>
      </div>
      <div className="h-2 overflow-hidden rounded-full bg-stone-200">
        <div className="h-full rounded-full bg-pine" style={{ width: `${Math.min(100, value)}%` }} />
      </div>
    </div>
  );
}
