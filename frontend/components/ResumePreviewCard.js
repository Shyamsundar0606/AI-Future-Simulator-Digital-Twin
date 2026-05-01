import ExtractionConfidenceBadge from "./ExtractionConfidenceBadge";
import MissingFieldsAlert from "./MissingFieldsAlert";

function Block({ title, value }) {
  return (
    <section className="rounded-lg border border-stone-200 bg-mist p-4">
      <h3 className="mb-2 text-sm font-semibold text-ink">{title}</h3>
      <p className="whitespace-pre-line text-sm leading-6 text-stone-700">{value || "Not detected"}</p>
    </section>
  );
}

export default function ResumePreviewCard({ preview }) {
  if (!preview) return null;
  const profile = preview.parsed_profile || {};

  return (
    <section className="panel p-5">
      <div className="mb-4 flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
        <div>
          <h2 className="text-lg font-semibold text-ink">Resume Preview</h2>
          <p className="mt-1 text-sm text-stone-600">{preview.filename}</p>
        </div>
        <ExtractionConfidenceBadge score={preview.confidence_score} />
      </div>
      <MissingFieldsAlert fields={preview.missing_fields || []} />
      <div className="mt-4 grid gap-3 md:grid-cols-2">
        <Block title="Education" value={profile.education} />
        <Block title="Skills" value={profile.skills} />
        <Block title="Projects" value={profile.projects} />
        <Block title="Experience" value={profile.experience} />
        <Block title="Interests" value={profile.interests} />
        <Block title="Career Focus" value={profile.career_focus || profile.career_interests} />
      </div>
    </section>
  );
}
