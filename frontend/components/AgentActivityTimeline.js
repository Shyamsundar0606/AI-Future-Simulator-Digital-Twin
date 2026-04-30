function formatTime(value) {
  if (!value) return "";
  return new Intl.DateTimeFormat("en", {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(value));
}

function statusClass(status) {
  if (status === "completed") return "bg-pine/10 text-pine";
  if (status === "failed") return "bg-coral/10 text-coral";
  if (status === "running") return "bg-saffron/20 text-stone-800";
  return "bg-stone-100 text-stone-600";
}

export default function AgentActivityTimeline({ activities = [], compact = false }) {
  if (!activities.length) {
    return (
      <section className="panel p-5">
        <h2 className="mb-2 text-lg font-semibold text-ink">Agent Activity Timeline</h2>
        <p className="text-sm text-stone-600">No agent activities recorded for this simulation.</p>
      </section>
    );
  }

  return (
    <section className="panel p-5">
      <h2 className="mb-5 text-lg font-semibold text-ink">Agent Activity Timeline</h2>
      <div className="relative grid gap-4">
        {activities.map((activity) => (
          <article key={activity.id} className="relative grid gap-3 rounded-lg border border-stone-200 bg-white p-4 md:grid-cols-[64px_1fr]">
            <div className="flex items-center gap-3 md:block">
              <span className="grid h-9 w-9 place-items-center rounded-full bg-ink text-sm font-semibold text-white">
                {activity.step_order}
              </span>
              <span className={`inline-flex rounded-full px-2 py-1 text-xs font-semibold md:mt-3 ${statusClass(activity.status)}`}>
                {activity.status}
              </span>
            </div>
            <div>
              <div className="flex flex-col gap-1 md:flex-row md:items-center md:justify-between">
                <h3 className="font-semibold text-ink">{activity.agent_name}</h3>
                <time className="text-xs text-stone-500">{formatTime(activity.completed_at || activity.created_at)}</time>
              </div>
              <p className="mt-2 text-sm font-medium text-stone-800">{activity.action}</p>
              {!compact && <p className="mt-2 text-xs text-stone-500">Input: {activity.input_summary}</p>}
              <p className="mt-2 text-sm leading-6 text-stone-600">{activity.output_summary}</p>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
