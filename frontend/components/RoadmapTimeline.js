const periods = [
  ["7 days", "roadmap_7_days"],
  ["30 days", "roadmap_30_days"],
  ["6 months", "roadmap_6_months"],
  ["2 years", "roadmap_2_years"],
];

export default function RoadmapTimeline({ result }) {
  return (
    <div className="grid gap-3 md:grid-cols-2">
      {periods.map(([label, key]) => (
        <section key={key} className="rounded-lg border border-stone-200 bg-mist p-4">
          <h4 className="mb-2 text-sm font-semibold text-ink">{label}</h4>
          <p className="whitespace-pre-line text-sm leading-6 text-stone-700">{result[key]}</p>
        </section>
      ))}
    </div>
  );
}
