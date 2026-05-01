"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { FileUp } from "lucide-react";
import Navbar from "@/components/Navbar";
import LoadingState from "@/components/LoadingState";
import ProfileForm from "@/components/ProfileForm";
import { profileApi } from "@/lib/api";

export default function ProfilePage() {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState("");

  useEffect(() => {
    profileApi.get().then(setProfile).catch(() => null).finally(() => setLoading(false));
  }, []);

  async function save(payload) {
    setSaving(true);
    setMessage("");
    try {
      const saved = profile ? await profileApi.update(payload) : await profileApi.create(payload);
      setProfile(saved);
      setMessage("Profile saved.");
    } catch (err) {
      setMessage(err.message);
    } finally {
      setSaving(false);
    }
  }

  return (
    <>
      <Navbar />
      <main className="mx-auto max-w-4xl px-4 py-8">
        <div className="mb-6 flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-sm font-semibold text-pine">Personal model</p>
            <h1 className="text-3xl font-semibold text-ink">Profile Builder</h1>
            <p className="mt-2 text-stone-600">Describe the inputs that shape your future simulations.</p>
          </div>
          <Link className="btn-secondary" href="/resume-upload">
            <FileUp className="h-4 w-4" />
            Rebuild profile from resume
          </Link>
        </div>
        {loading ? <LoadingState /> : <ProfileForm initial={profile || {}} saving={saving} onSubmit={save} />}
        {message && <p className="mt-4 rounded-lg bg-white px-4 py-3 text-sm text-stone-700">{message}</p>}
      </main>
    </>
  );
}
