import { LoaderCircle } from "lucide-react";

export default function LoadingState({ label = "Thinking through futures..." }) {
  return (
    <div className="flex items-center gap-3 rounded-lg border border-stone-200 bg-white px-4 py-3 text-sm text-stone-600">
      <LoaderCircle className="h-4 w-4 animate-spin text-pine" />
      {label}
    </div>
  );
}
