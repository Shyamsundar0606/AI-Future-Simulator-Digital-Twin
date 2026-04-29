"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { BrainCircuit } from "lucide-react";
import { authApi, setSession } from "@/lib/api";

export default function RegisterPage() {
  const router = useRouter();
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const [error, setError] = useState("");

  async function submit(event) {
    event.preventDefault();
    setError("");
    try {
      const data = await authApi.register(form);
      setSession(data);
      router.push("/profile");
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <main className="grid min-h-screen place-items-center px-4">
      <form className="panel w-full max-w-md p-6" onSubmit={submit}>
        <BrainCircuit className="mb-4 h-9 w-9 text-pine" />
        <h1 className="text-2xl font-semibold text-ink">Create your digital twin</h1>
        <p className="mt-2 text-sm text-stone-600">Your data stays in your local SQLite database.</p>
        <div className="mt-6 grid gap-4">
          <label className="grid gap-2 text-sm font-medium">
            Name
            <input className="field" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} />
          </label>
          <label className="grid gap-2 text-sm font-medium">
            Email
            <input className="field" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} />
          </label>
          <label className="grid gap-2 text-sm font-medium">
            Password
            <input
              className="field"
              type="password"
              value={form.password}
              onChange={(e) => setForm({ ...form, password: e.target.value })}
            />
          </label>
        </div>
        {error && <p className="mt-4 rounded-lg bg-coral/10 px-3 py-2 text-sm text-coral">{error}</p>}
        <button className="btn-primary mt-6 w-full" type="submit">
          Register
        </button>
        <p className="mt-4 text-center text-sm text-stone-600">
          Already have an account?{" "}
          <Link className="font-semibold text-pine" href="/login">
            Log in
          </Link>
        </p>
      </form>
    </main>
  );
}
