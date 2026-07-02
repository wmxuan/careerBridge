import Link from "next/link";
import { demoDashboard } from "@careerbridge/shared";

import { AbilityMap } from "@/components/ability-map";
import { SectionHeader } from "@/components/section-header";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export default function HomePage() {
  return (
    <div className="space-y-6">
      <Card className="overflow-hidden p-8">
        <div className="grid gap-6 xl:grid-cols-[1.15fr_0.85fr]">
          <SectionHeader
            eyebrow="CareerBridge MVP"
            title="把过去经验翻译成 AI 产品经理可验证的能力证据"
            description="这不是一个固定项目列表，而是一条以目标岗位要求、用户已有经验、能力缺口和结构化评审为核心的转型闭环。当前演示基于 IoT 项目经理转型 AI 产品经理的 MVP 样例。"
          />

          <div className="rounded-[28px] border border-line bg-[#f0ece2] p-6">
            <p className="text-xs uppercase tracking-[0.18em] text-muted">当前目标</p>
            <h2 className="mt-3 font-display text-3xl">{demoDashboard.goalTitle}</h2>
            <div className="mt-6 grid gap-3 md:grid-cols-2">
              <div>
                <p className="text-xs text-muted">当前角色</p>
                <p className="mt-1 text-sm text-ink">{demoDashboard.currentRole}</p>
              </div>
              <div>
                <p className="text-xs text-muted">目标角色</p>
                <p className="mt-1 text-sm text-ink">{demoDashboard.targetRole}</p>
              </div>
              <div>
                <p className="text-xs text-muted">每周投入</p>
                <p className="mt-1 text-sm text-ink">{demoDashboard.weeklyHours} 小时</p>
              </div>
              <div>
                <p className="text-xs text-muted">求职时间</p>
                <p className="mt-1 text-sm text-ink">{demoDashboard.deadline}</p>
              </div>
            </div>
            <p className="mt-6 text-sm leading-7 text-muted">{demoDashboard.nextAction}</p>
            <div className="mt-6 flex flex-wrap gap-3">
              <Link href="/goals">
                <Button>开始目标创建</Button>
              </Link>
              <Link href="/tasks/task-1">
                <Button variant="outline">查看当前任务</Button>
              </Link>
            </div>
          </div>
        </div>
      </Card>

      <div className="grid gap-5 xl:grid-cols-[1fr_0.9fr]">
        <Card className="p-6">
          <p className="text-xs uppercase tracking-[0.18em] text-muted">前三项关键能力缺口</p>
          <div className="mt-5">
            <AbilityMap abilities={demoDashboard.topGaps} />
          </div>
        </Card>

        <Card className="p-6">
          <p className="text-xs uppercase tracking-[0.18em] text-muted">路线概览</p>
          <div className="mt-4 space-y-4">
            {demoDashboard.roadmap.map((item) => (
              <div key={item.id} className="rounded-[24px] border border-line p-5">
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <p className="text-xs text-muted">{item.phase}</p>
                    <h3 className="mt-2 text-lg font-semibold">{item.title}</h3>
                  </div>
                  <p className="rounded-full bg-slate px-3 py-1 text-xs">{item.priority}</p>
                </div>
                <ul className="mt-3 space-y-2 text-sm text-muted">
                  {item.rationale.map((reason) => (
                    <li key={reason}>• {reason}</li>
                  ))}
                </ul>
                <p className="mt-4 text-sm text-ink">完成结果：{item.outcome}</p>
              </div>
            ))}
          </div>
        </Card>
      </div>
    </div>
  );
}
