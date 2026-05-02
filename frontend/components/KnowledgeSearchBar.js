"use client";

import { Search } from "lucide-react";
import { useState } from "react";

export default function KnowledgeSearchBar({ onSearch, searching }) {
  const [question, setQuestion] = useState("");
  return (
    <section className="panel p-5">
      <h2 className="text-lg font-semibold text-ink">Search Knowledge</h2>
      <div className="mt-4 flex flex-col gap-3 md:flex-row">
        <input className="field" value={question} onChange={(event) => setQuestion(event.target.value)} placeholder="Ask about AI engineer roadmaps, SOC skills, startup validation..." />
        <button className="btn-primary" type="button" disabled={!question || searching} onClick={() => onSearch(question)}>
          <Search className="h-4 w-4" />
          {searching ? "Searching..." : "Search"}
        </button>
      </div>
    </section>
  );
}
