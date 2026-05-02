import SourceReferenceCard from "./SourceReferenceCard";

export default function KnowledgeSearchResults({ result }) {
  if (!result) return null;
  return (
    <section className="panel p-5">
      <h2 className="text-lg font-semibold text-ink">Search Results</h2>
      <p className="mt-3 whitespace-pre-line text-sm leading-6 text-stone-700">{result.answer}</p>
      <div className="mt-4 grid gap-3 md:grid-cols-2">
        {(result.sources || []).map((source, index) => (
          <SourceReferenceCard key={`${source.filename}-${source.chunk_index}-${index}`} source={source} />
        ))}
      </div>
    </section>
  );
}
