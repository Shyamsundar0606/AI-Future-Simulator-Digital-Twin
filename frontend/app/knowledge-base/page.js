"use client";

import { useEffect, useState } from "react";
import Navbar from "@/components/Navbar";
import KnowledgeDocumentCard from "@/components/KnowledgeDocumentCard";
import KnowledgeSearchBar from "@/components/KnowledgeSearchBar";
import KnowledgeSearchResults from "@/components/KnowledgeSearchResults";
import KnowledgeUploader from "@/components/KnowledgeUploader";
import LoadingState from "@/components/LoadingState";
import { knowledgeApi } from "@/lib/api";

export default function KnowledgeBasePage() {
  const [categories, setCategories] = useState(["General Career"]);
  const [documents, setDocuments] = useState([]);
  const [searchResult, setSearchResult] = useState(null);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [searching, setSearching] = useState(false);
  const [message, setMessage] = useState("");

  useEffect(() => {
    Promise.all([
      knowledgeApi.categories().catch(() => ["General Career"]),
      knowledgeApi.documents().catch(() => []),
    ]).then(([categoryData, documentData]) => {
      setCategories(categoryData);
      setDocuments(documentData);
      setLoading(false);
    });
  }, []);

  async function refreshDocuments() {
    setDocuments(await knowledgeApi.documents());
  }

  async function upload(file, category) {
    setUploading(true);
    setMessage("");
    try {
      const result = await knowledgeApi.upload(file, category);
      setMessage(`${result.filename} indexed with ${result.chunks_created} chunks.`);
      await refreshDocuments();
    } catch (err) {
      setMessage(err.message);
    } finally {
      setUploading(false);
    }
  }

  async function remove(id) {
    await knowledgeApi.deleteDocument(id);
    await refreshDocuments();
  }

  async function search(question) {
    setSearching(true);
    try {
      setSearchResult(await knowledgeApi.query(question));
    } finally {
      setSearching(false);
    }
  }

  return (
    <>
      <Navbar />
      <main className="mx-auto max-w-6xl px-4 py-8">
        <div className="mb-6">
          <p className="text-sm font-semibold text-pine">Local RAG</p>
          <h1 className="text-3xl font-semibold text-ink">Knowledge Base</h1>
          <p className="mt-2 text-stone-600">Upload career documents and use them during simulations.</p>
        </div>
        {loading ? (
          <LoadingState label="Loading local career knowledge..." />
        ) : (
          <div className="grid gap-5">
            <KnowledgeUploader categories={categories} uploading={uploading} onUpload={upload} />
            {message && <p className="rounded-lg bg-white px-4 py-3 text-sm text-stone-700">{message}</p>}
            <section className="panel p-5">
              <h2 className="mb-4 text-lg font-semibold text-ink">Uploaded Documents</h2>
              {documents.length ? (
                <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
                  {documents.map((document) => (
                    <KnowledgeDocumentCard key={document.id} document={document} onDelete={remove} />
                  ))}
                </div>
              ) : (
                <p className="text-sm text-stone-600">No career knowledge uploaded yet.</p>
              )}
            </section>
            <KnowledgeSearchBar searching={searching} onSearch={search} />
            <KnowledgeSearchResults result={searchResult} />
          </div>
        )}
      </main>
    </>
  );
}
