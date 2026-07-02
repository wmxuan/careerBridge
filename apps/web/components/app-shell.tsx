"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import { navigation } from "@/lib/navigation";
import { cn } from "@/lib/utils";

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="min-h-screen">
      <div className="mx-auto flex min-h-screen max-w-[1480px] flex-col gap-6 px-4 py-6 lg:flex-row lg:px-6">
        <aside className="rounded-[32px] border border-line bg-[#f0ece2]/85 p-5 shadow-panel lg:sticky lg:top-6 lg:h-[calc(100vh-48px)] lg:w-[300px]">
          <div className="mb-8">
            <p className="font-display text-3xl leading-none">CareerBridge</p>
            <p className="mt-3 text-sm text-muted">
              用能力证据驱动转型，而不是用固定项目清单制造焦虑。
            </p>
          </div>

          <nav className="space-y-2">
            {navigation.map((item) => {
              const active =
                item.href === "/" ? pathname === item.href : pathname.startsWith(item.href);
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={cn(
                    "block rounded-2xl px-4 py-3 text-sm transition",
                    active
                      ? "bg-ink text-panel"
                      : "bg-transparent text-muted hover:bg-panel hover:text-ink"
                  )}
                >
                  {item.label}
                </Link>
              );
            })}
          </nav>

          <div className="mt-8 rounded-[24px] border border-line bg-panel/80 p-4">
            <p className="text-xs uppercase tracking-[0.18em] text-muted">MVP 原则</p>
            <ul className="mt-3 space-y-2 text-sm text-ink">
              <li>不默认 RAG</li>
              <li>示例与真实任务分离</li>
              <li>规则负责判断，AI 负责解释与生成</li>
            </ul>
          </div>
        </aside>

        <main className="flex-1">{children}</main>
      </div>
    </div>
  );
}
