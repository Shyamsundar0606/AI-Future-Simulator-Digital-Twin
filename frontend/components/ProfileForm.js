"use client";

import { useState } from "react";
import { ArrowLeft, ArrowRight, Save } from "lucide-react";

const steps = [
  { title: "Education", fields: [["education", "Education/background", "textarea"]] },
  {
    title: "Skills",
    fields: [
      ["skills", "Skills", "textarea"],
      ["interests", "Interests", "textarea"],
    ],
  },
  {
    title: "Goals",
    fields: [
      ["goals", "Goals", "textarea"],
      ["career_interests", "Career interests", "textarea"],
      ["preferred_countries", "Preferred countries", "input"],
    ],
  },
  {
    title: "Execution",
    fields: [
      ["habits", "Habits", "textarea"],
      ["time_availability", "Time availability", "input"],
      ["risk_tolerance", "Risk tolerance", "select"],
    ],
  },
];

export default function ProfileForm({ initial = {}, onSubmit, saving }) {
  const [step, setStep] = useState(0);
  const [form, setForm] = useState({
    education: "",
    skills: "",
    interests: "",
    goals: "",
    habits: "",
    time_availability: "",
    preferred_countries: "",
    career_interests: "",
    risk_tolerance: "Medium",
    ...initial,
  });

  function update(key, value) {
    setForm((current) => ({ ...current, [key]: value }));
  }

  const current = steps[step];

  return (
    <form className="panel p-5" onSubmit={(event) => event.preventDefault()}>
      <div className="mb-5 flex items-center justify-between">
        <div>
          <p className="text-xs font-semibold uppercase text-pine">Step {step + 1} of {steps.length}</p>
          <h2 className="text-xl font-semibold text-ink">{current.title}</h2>
        </div>
        <div className="flex gap-1">
          {steps.map((item, index) => (
            <span key={item.title} className={`h-2 w-8 rounded-full ${index <= step ? "bg-pine" : "bg-stone-200"}`} />
          ))}
        </div>
      </div>
      <div className="grid gap-4">
        {current.fields.map(([key, label, type]) => (
          <label key={key} className="grid gap-2 text-sm font-medium text-stone-700">
            {label}
            {type === "textarea" ? (
              <textarea className="field min-h-28" value={form[key]} onChange={(e) => update(key, e.target.value)} />
            ) : type === "select" ? (
              <select className="field" value={form[key]} onChange={(e) => update(key, e.target.value)}>
                <option>Low</option>
                <option>Medium</option>
                <option>High</option>
              </select>
            ) : (
              <input className="field" value={form[key]} onChange={(e) => update(key, e.target.value)} />
            )}
          </label>
        ))}
      </div>
      <div className="mt-6 flex justify-between">
        <button type="button" className="btn-secondary" disabled={step === 0} onClick={() => setStep(step - 1)}>
          <ArrowLeft className="h-4 w-4" />
          Back
        </button>
        {step < steps.length - 1 ? (
          <button type="button" className="btn-primary" onClick={() => setStep(step + 1)}>
            Next
            <ArrowRight className="h-4 w-4" />
          </button>
        ) : (
          <button type="button" className="btn-primary" disabled={saving} onClick={() => onSubmit(form)}>
            <Save className="h-4 w-4" />
            Save Profile
          </button>
        )}
      </div>
    </form>
  );
}
