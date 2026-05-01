"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowRight, RotateCcw } from "lucide-react";
import EditableProfilePreview from "@/components/EditableProfilePreview";
import LoadingState from "@/components/LoadingState";
import Navbar from "@/components/Navbar";
import ResumePreviewCard from "@/components/ResumePreviewCard";
import ResumeUploader from "@/components/ResumeUploader";
import { profileApi } from "@/lib/api";

export default function ResumeUploadPage() {
  const [preview, setPreview] = useState(null);
  const [loadingPreview, setLoadingPreview] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    profileApi.resumePreview().then(setPreview).catch(() => null).finally(() => setLoadingPreview(false));
  }, []);

  async function upload(file) {
    setUploading(true);
    setError("");
    setMessage("");
    try {
      const data = await profileApi.uploadResume(file);
      setPreview(data);
      setMessage("Resume extracted. Review the profile before saving.");
    } catch (err) {
      setError(err.message);
    } finally {
      setUploading(false);
    }
  }

  async function save(payload) {
    setSaving(true);
    setError("");
    setMessage("");
    try {
      await profileApi.saveFromResume(payload);
      setMessage("Profile saved from resume.");
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  }

  return (
    <>
      <Navbar />
      <main className="mx-auto max-w-6xl px-4 py-8">
        <div className="mb-6 flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-sm font-semibold text-pine">Resume intelligence</p>
            <h1 className="text-3xl font-semibold text-ink">Build Profile from Resume</h1>
            <p className="mt-2 text-stone-600">Upload a PDF, review extracted fields, and save them into your digital twin.</p>
          </div>
          <Link className="btn-secondary" href="/simulate">
            Run Simulation
            <ArrowRight className="h-4 w-4" />
          </Link>
        </div>
        <div className="grid gap-5">
          <ResumeUploader uploading={uploading} onUpload={upload} />
          {uploading && <LoadingState label="Extracting PDF text and parsing resume locally..." />}
          {loadingPreview && <LoadingState label="Checking for the latest resume preview..." />}
          {message && <p className="rounded-lg bg-pine/10 px-4 py-3 text-sm text-pine">{message}</p>}
          {error && <p className="rounded-lg bg-coral/10 px-4 py-3 text-sm text-coral">{error}</p>}
          {preview && (
            <>
              <div className="flex justify-end">
                <button type="button" className="btn-secondary" onClick={() => setPreview(null)}>
                  <RotateCcw className="h-4 w-4" />
                  Re-upload
                </button>
              </div>
              <ResumePreviewCard preview={preview} />
              <EditableProfilePreview initial={preview.parsed_profile} saving={saving} onSave={save} />
            </>
          )}
        </div>
      </main>
    </>
  );
}
