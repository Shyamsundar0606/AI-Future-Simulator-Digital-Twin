export default function SourceReferenceCard({ source }) {
  return (
    <article className="rounded-lg border border-stone-200 bg-mist p-4">
      <div className="mb-2 flex items-start justify-between gap-3">
        <div>
          <h4 className="font-semibold text-ink">{source.filename}</h4>
          <p className="text-xs text-stone-500">{source.category}</p>
        </div>
        <span className="rounded-full bg-pine/10 px-2 py-1 text-xs font-semibold text-pine">
          {Math.round((source.relevance || 0) * 100)}%
        </span>
      </div>
      <p className="line-clamp-4 text-sm leading-6 text-stone-700">{source.chunk_text}</p>
    </article>
  );
}
