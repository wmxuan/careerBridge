import { cn } from "@/lib/utils";

type CardProps = {
  className?: string;
  children: React.ReactNode;
};

export function Card({ className, children }: CardProps) {
  return (
    <div className={cn("rounded-[28px] border border-line bg-panel shadow-panel", className)}>
      {children}
    </div>
  );
}
