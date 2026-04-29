"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { BrainCircuit } from "lucide-react";
import { authApi, setSession } from "@/lib/api";

export default function LoginPage() {
  const router = useRouter();
  const [form, setForm] = useState({ email: "shyamsundar@example.com", password: "Password123!" });
  const [error, setError] = useState("");

  async function submit(event) {
    event.preventDefault();
    setError("");
    try {
      const data = await authApi.login(form);
      setSession(data);
      router.push("/dashboard");
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <main className="grid min-h-screen place-items-center px-4">
      <form className="panel w-full max-w-md p-6" onSubmit={submit}>
        <BrainCircuit className="mb-4 h-9 w-9 text-pine" />
        <h1 className="text-2xl font-semibold text-ink">Welcome back</h1>
        <p className="mt-2 text-sm text-stone-600">Sign in to continue simulating future paths locally.</p>
        <div className="mt-6 grid gap-4">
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
          Log in
        </button>
        <p className="mt-4 text-center text-sm text-stone-600">
          New here?{" "}
          <Link className="font-semibold text-pine" href="/register">
            Create an account
          </Link>
        </p>
      </form>
    </main>
  );
}
