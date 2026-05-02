"use client";

import { useRef, useState } from "react";
import { FileUp } from "lucide-react";
import CategorySelector from "./CategorySelector";

export default function KnowledgeUploader({ categories, onUpload, uploading }) {
  const [file, setFile] = useState(null);
  const [category, setCategory] = useState(categories[0] || "General Career");
  const inputRef = useRef(null);

  return (
    <section className="panel p-5">
      <h2 className="text-lg font-semibold text-ink">Upload Career Knowledge</h2>
      <p className="mt-1 text-sm text-stone-600">PDF, TXT, and MD files stay local and become searchable career context.</p>
      <div className="mt-4 grid gap-4 md:grid-cols-[1fr_220px_auto] md:items-end">
        <div>
          <label className="mb-2 block text-sm font-medium text-stone-700">Document</label>
          <button type="button" className="btn-secondary w-full justify-start" onClick={() => inputRef.current?.click()}>
            <FileUp className="h-4 w-4" />
            {file?.name || "Choose file"}
          </button>
          <input ref={inputRef} className="hidden" type="file" accept=".pdf,.txt,.md,application/pdf,text/plain,text/markdown" onChange={(event) => setFile(event.target.files?.[0])} />
        </div>
        <label className="grid gap-2 text-sm font-medium text-stone-700">
          Category
          <CategorySelector categories={categories} value={category} onChange={setCategory} />
        </label>
        <button className="btn-primary" type="button" disabled={!file || uploading} onClick={() => onUpload(file, category)}>
          {uploading ? "Indexing..." : "Upload"}
        </button>
      </div>
    </section>
  );
}
