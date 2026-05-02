"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { BrainCircuit, LogOut } from "lucide-react";
import { clearSession } from "@/lib/api";

export default function Navbar() {
  const router = useRouter();

  function logout() {
    clearSession();
    router.push("/login");
  }

  return (
    <header className="border-b border-stone-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-3">
        <Link href="/dashboard" className="flex items-center gap-2 font-semibold text-ink">
          <BrainCircuit className="h-5 w-5 text-pine" />
          AI Future Simulator
        </Link>
        <nav className="flex items-center gap-2 text-sm">
          <Link className="rounded-lg px-3 py-2 hover:bg-stone-100" href="/dashboard">
            Dashboard
          </Link>
          <Link className="rounded-lg px-3 py-2 hover:bg-stone-100" href="/profile">
            Profile
          </Link>
          <Link className="rounded-lg px-3 py-2 hover:bg-stone-100" href="/resume-upload">
            Resume
          </Link>
          <Link className="rounded-lg px-3 py-2 hover:bg-stone-100" href="/knowledge-base">
            Knowledge
          </Link>
          <Link className="rounded-lg px-3 py-2 hover:bg-stone-100" href="/simulate">
            Simulate
          </Link>
          <button aria-label="Log out" className="btn-secondary !px-3" onClick={logout}>
            <LogOut className="h-4 w-4" />
          </button>
        </nav>
      </div>
    </header>
  );
}
