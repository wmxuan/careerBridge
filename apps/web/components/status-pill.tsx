import { cn } from "@/lib/utils";

export function StatusPill({
  label,
  tone = "neutral"
}: {
  label: string;
  tone?: "neutral" | "accent" | "warn" | "dark";
}) {
  return (
    <span
      className={cn(
        "inline-flex rounded-full px-3 py-1 text-xs font-medium",
        tone === "accent" && "bg-accentSoft text-accent",
        tone === "warn" && "bg-[#f9e2d7] text-warn",
        tone === "dark" && "bg-ink text-panel",
        tone === "neutral" && "bg-slate text-ink"
      )}
    >
      {label}
    </span>
  );
}
