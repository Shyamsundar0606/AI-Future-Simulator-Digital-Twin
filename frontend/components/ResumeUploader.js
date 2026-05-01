"use client";

import { useRef, useState } from "react";
import { FileUp, Upload } from "lucide-react";

export default function ResumeUploader({ onUpload, uploading }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);
  const [file, setFile] = useState(null);

  function selectFile(nextFile) {
    if (nextFile) setFile(nextFile);
  }

  function drop(event) {
    event.preventDefault();
    setDragging(false);
    selectFile(event.dataTransfer.files?.[0]);
  }

  return (
    <section className="panel p-5">
      <div
        className={`grid min-h-52 place-items-center rounded-lg border-2 border-dashed p-6 text-center transition ${
          dragging ? "border-pine bg-pine/10" : "border-stone-300 bg-white"
        }`}
        onDragOver={(event) => {
          event.preventDefault();
          setDragging(true);
        }}
        onDragLeave={() => setDragging(false)}
        onDrop={drop}
      >
        <div>
          <FileUp className="mx-auto h-10 w-10 text-pine" />
          <h2 className="mt-3 text-lg font-semibold text-ink">Upload Resume PDF</h2>
          <p className="mt-2 text-sm text-stone-600">Drag and drop a PDF resume, or choose one from your computer.</p>
          {file && <p className="mt-3 text-sm font-medium text-ink">{file.name}</p>}
          <div className="mt-5 flex flex-col justify-center gap-3 sm:flex-row">
            <button type="button" className="btn-secondary" onClick={() => inputRef.current?.click()}>
              Choose PDF
            </button>
            <button type="button" className="btn-primary" disabled={!file || uploading} onClick={() => onUpload(file)}>
              <Upload className="h-4 w-4" />
              {uploading ? "Extracting..." : "Upload & Parse"}
            </button>
          </div>
          <input
            ref={inputRef}
            className="hidden"
            type="file"
            accept="application/pdf,.pdf"
            onChange={(event) => selectFile(event.target.files?.[0])}
          />
        </div>
      </div>
    </section>
  );
}
