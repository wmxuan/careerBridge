import { demoDashboard } from "@careerbridge/shared";

import { SectionHeader } from "@/components/section-header";
import { Card } from "@/components/ui/card";
import { StatusPill } from "@/components/status-pill";

export default function RoadmapPage() {
  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="阶段 5"
        title="个性化转型路线"
        description="路线根据能力差距、前置依赖、时间预算和求职紧迫度动态生成。系统一次只强调当前阶段和下一阶段，避免信息过载。"
      />

      <div className="space-y-4">
        {demoDashboard.roadmap.map((item) => (
          <Card key={item.id} className="p-6">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <p className="text-xs uppercase tracking-[0.18em] text-muted">{item.phase}</p>
                <h2 className="mt-2 text-2xl font-semibold">{item.title}</h2>
              </div>
              <div className="flex gap-2">
                <StatusPill label={item.priority} tone={item.priority === "P0" ? "warn" : "accent"} />
                <StatusPill label={`${item.estimatedHours} 小时`} />
              </div>
            </div>
            <div className="mt-5 grid gap-4 md:grid-cols-[1fr_0.8fr]">
              <ul className="space-y-2 text-sm text-muted">
                {item.rationale.map((reason) => (
                  <li key={reason}>• {reason}</li>
                ))}
              </ul>
              <div className="rounded-[24px] bg-slate p-5">
                <p className="text-xs uppercase tracking-[0.18em] text-muted">最小完成结果</p>
                <p className="mt-2 text-sm leading-6 text-ink">{item.outcome}</p>
              </div>
            </div>
          </Card>
        ))}
      </div>
    </div>
  );
}
