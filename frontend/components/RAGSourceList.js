import SourceReferenceCard from "./SourceReferenceCard";

export default function RAGSourceList({ sources = [] }) {
  if (!sources.length) return null;
  return (
    <section className="mt-5">
      <h4 className="mb-3 text-sm font-semibold text-ink">Sources Used</h4>
      <div className="grid gap-3 md:grid-cols-2">
        {sources.map((source) => (
          <SourceReferenceCard key={source.id || `${source.filename}-${source.chunk_text}`} source={source} />
        ))}
      </div>
    </section>
  );
}
