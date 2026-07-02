export function SectionHeader({
  eyebrow,
  title,
  description
}: {
  eyebrow: string;
  title: string;
  description: string;
}) {
  return (
    <div className="space-y-3">
      <p className="text-xs uppercase tracking-[0.24em] text-accent">{eyebrow}</p>
      <h1 className="font-display text-4xl leading-tight text-ink md:text-5xl">{title}</h1>
      <p className="max-w-3xl text-sm leading-7 text-muted md:text-base">{description}</p>
    </div>
  );
}
