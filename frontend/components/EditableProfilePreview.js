"use client";

import { useEffect, useState } from "react";
import { Save } from "lucide-react";

const fields = [
  ["education", "Education", "textarea"],
  ["skills", "Skills", "textarea"],
  ["interests", "Interests", "textarea"],
  ["goals", "Goals", "textarea"],
  ["career_interests", "Career interests", "textarea"],
  ["preferred_countries", "Preferred countries", "input"],
  ["habits", "Habits", "textarea"],
  ["time_availability", "Time availability", "input"],
  ["risk_tolerance", "Risk tolerance", "select"],
];

export default function EditableProfilePreview({ initial, onSave, saving }) {
  const [form, setForm] = useState({});

  useEffect(() => {
    setForm({
      education: "",
      skills: "",
      interests: "",
      goals: "",
      habits: "Project-based learning and consistent portfolio building",
      time_availability: "Medium",
      preferred_countries: "",
      career_interests: "",
      risk_tolerance: "Medium",
      ...(initial || {}),
    });
  }, [initial]);

  function update(key, value) {
    setForm((current) => ({ ...current, [key]: value }));
  }

  if (!initial) return null;

  return (
    <section className="panel p-5">
      <div className="mb-4">
        <h2 className="text-lg font-semibold text-ink">Review & Save Profile</h2>
        <p className="mt-1 text-sm text-stone-600">Edit the extracted fields before saving them to your digital twin.</p>
      </div>
      <div className="grid gap-4 md:grid-cols-2">
        {fields.map(([key, label, type]) => (
          <label key={key} className="grid gap-2 text-sm font-medium text-stone-700">
            {label}
            {type === "textarea" ? (
              <textarea className="field min-h-24" value={form[key] || ""} onChange={(event) => update(key, event.target.value)} />
            ) : type === "select" ? (
              <select className="field" value={form[key] || "Medium"} onChange={(event) => update(key, event.target.value)}>
                <option>Low</option>
                <option>Medium</option>
                <option>High</option>
              </select>
            ) : (
              <input className="field" value={form[key] || ""} onChange={(event) => update(key, event.target.value)} />
            )}
          </label>
        ))}
      </div>
      <button className="btn-primary mt-5" type="button" disabled={saving} onClick={() => onSave(form)}>
        <Save className="h-4 w-4" />
        {saving ? "Saving..." : "Approve & Save Profile"}
      </button>
    </section>
  );
}
