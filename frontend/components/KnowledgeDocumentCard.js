export default function KnowledgeDocumentCard({ document, onDelete }) {
  return (
    <article className="rounded-lg border border-stone-200 bg-white p-4">
      <div className="mb-3 flex items-start justify-between gap-3">
        <div>
          <h3 className="font-semibold text-ink">{document.filename}</h3>
          <p className="mt-1 text-xs text-stone-500">{document.file_type.toUpperCase()} | {document.total_chunks} chunks</p>
        </div>
        <span className="rounded-full bg-pine/10 px-3 py-1 text-xs font-semibold text-pine">{document.category}</span>
      </div>
      <button className="btn-secondary !px-3 !py-1" type="button" onClick={() => onDelete(document.id)}>Delete</button>
    </article>
  );
}
