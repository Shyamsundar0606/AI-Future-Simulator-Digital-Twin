"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { BookOpen, FileUp, Rocket, UserRound, WandSparkles } from "lucide-react";
import AgentActivityTimeline from "@/components/AgentActivityTimeline";
import DashboardStats from "@/components/DashboardStats";
import Navbar from "@/components/Navbar";
import LoadingState from "@/components/LoadingState";
import SimulationHistory from "@/components/SimulationHistory";
import { getUser, profileApi, simulationApi } from "@/lib/api";

export default function DashboardPage() {
  const [user, setUser] = useState(null);
  const [profile, setProfile] = useState(null);
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setUser(getUser());
    Promise.all([
      profileApi.get().catch(() => null),
      simulationApi.dashboardSummary().catch(() => null),
    ]).then(([profileData, summaryData]) => {
      setProfile(profileData);
      setSummary(summaryData);
      setLoading(false);
    });
  }, []);

  const recommended = profile?.career_interests?.split(",").map((item) => item.trim()).filter(Boolean).slice(0, 3) || [
    "AI Engineer",
    "Data Scientist",
    "Product Manager",
  ];

  return (
    <>
      <Navbar />
      <main className="mx-auto max-w-6xl px-4 py-8">
        <div className="mb-8 flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div>
            <p className="text-sm font-semibold text-pine">Local digital twin</p>
            <h1 className="text-3xl font-semibold text-ink">Dashboard</h1>
            <p className="mt-2 text-stone-600">{user ? `Signed in as ${user.name}` : "Plan, simulate, and compare paths."}</p>
          </div>
          <Link className="btn-primary" href="/simulate">
            <Rocket className="h-4 w-4" />
            Run New Simulation
          </Link>
          <Link className="btn-secondary" href="/resume-upload">
            <FileUp className="h-4 w-4" />
            Build Profile from Resume
          </Link>
          <Link className="btn-secondary" href="/knowledge-base">
            <BookOpen className="h-4 w-4" />
            Knowledge Base
          </Link>
        </div>
        {loading ? (
          <LoadingState label="Loading your local profile..." />
        ) : (
          <div className="grid gap-5 lg:grid-cols-3">
            <div className="lg:col-span-3">
              <DashboardStats summary={summary} />
            </div>
            <section className="panel p-5 lg:col-span-2">
              <div className="mb-4 flex items-center gap-2">
                <UserRound className="h-5 w-5 text-pine" />
                <h2 className="text-lg font-semibold">Profile summary</h2>
              </div>
              {profile ? (
                <div className="grid gap-3 text-sm text-stone-700">
                  <p><strong>Education:</strong> {profile.education}</p>
                  <p><strong>Skills:</strong> {profile.skills}</p>
                  <p><strong>Goals:</strong> {profile.goals}</p>
                  <p><strong>Risk:</strong> {profile.risk_tolerance} | <strong>Time:</strong> {profile.time_availability}</p>
                </div>
              ) : (
                <div>
                  <p className="text-sm text-stone-600">No profile yet.</p>
                  <Link className="btn-secondary mt-4" href="/profile">Build Profile</Link>
                </div>
              )}
            </section>
            <section className="panel p-5">
              <div className="mb-4 flex items-center gap-2">
                <WandSparkles className="h-5 w-5 text-coral" />
                <h2 className="text-lg font-semibold">Recommended paths</h2>
              </div>
              <div className="grid gap-2">
                {recommended.map((path) => (
                  <span key={path} className="rounded-lg bg-mist px-3 py-2 text-sm font-medium text-stone-700">{path}</span>
                ))}
              </div>
            </section>
            <div className="lg:col-span-3">
              <SimulationHistory simulations={summary?.recent_simulations || []} />
            </div>
            <div className="lg:col-span-3">
              <AgentActivityTimeline compact activities={summary?.recent_agent_activities || []} />
            </div>
          </div>
        )}
      </main>
    </>
  );
}
