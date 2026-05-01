export default function ExtractionConfidenceBadge({ score = 0 }) {
  const value = Math.round(score);
  const tone = value >= 80 ? "bg-pine/10 text-pine" : value >= 55 ? "bg-saffron/20 text-stone-800" : "bg-coral/10 text-coral";

  return (
    <span className={`inline-flex rounded-full px-3 py-1 text-xs font-semibold ${tone}`}>
      {value}% confidence
    </span>
  );
}
