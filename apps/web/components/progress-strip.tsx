export function ProgressStrip({
  value,
  label
}: {
  value: number;
  label: string;
}) {
  return (
    <div className="space-y-2">
      <div className="flex items-center justify-between text-sm">
        <span className="text-muted">{label}</span>
        <span className="font-medium text-ink">{value}%</span>
      </div>
      <div className="h-2 overflow-hidden rounded-full bg-slate">
        <div className="h-full rounded-full bg-accent" style={{ width: `${value}%` }} />
      </div>
    </div>
  );
}
