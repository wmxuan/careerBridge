import type { ReviewView } from "@careerbridge/shared";

import { Card } from "@/components/ui/card";
import { StatusPill } from "@/components/status-pill";

export function ReviewPanel({ review }: { review: ReviewView }) {
  return (
    <div className="space-y-5">
      <Card className="p-6">
        <div className="flex flex-wrap items-center gap-3">
          <StatusPill label={review.passed ? "已达标" : "需修改"} tone={review.passed ? "accent" : "warn"} />
          <StatusPill label={`总分 ${review.totalScore}/${100}`} tone="dark" />
          <StatusPill label={`目标阈值 ${review.passThreshold}`} />
        </div>

        <h2 className="mt-4 font-display text-3xl">
          {review.targetLevelReached ? "已达到目标等级" : "尚未达到目标等级"}
        </h2>

        <div className="mt-6 grid gap-4 md:grid-cols-2">
          <div className="rounded-[22px] bg-[#f9e2d7] p-5">
            <p className="text-sm font-semibold text-warn">严重问题</p>
            <ul className="mt-3 space-y-2 text-sm text-[#7f3f1e]">
              {review.criticalIssues.map((item) => (
                <li key={item}>• {item}</li>
              ))}
            </ul>
          </div>
          <div className="rounded-[22px] bg-accentSoft p-5">
            <p className="text-sm font-semibold text-accent">下次提交必须补齐</p>
            <ul className="mt-3 space-y-2 text-sm text-[#145550]">
              {review.nextRequirements.map((item) => (
                <li key={item}>• {item}</li>
              ))}
            </ul>
          </div>
        </div>
      </Card>

      <div className="grid gap-4 lg:grid-cols-2">
        {review.dimensions.map((dimension) => (
          <Card key={dimension.code} className="p-5">
            <div className="flex items-center justify-between gap-3">
              <h3 className="text-lg font-semibold">{dimension.name}</h3>
              <StatusPill label={`${dimension.score}/${dimension.maxScore}`} tone="dark" />
            </div>
            <p className="mt-4 text-sm leading-6 text-muted">{dimension.evidence}</p>
            <div className="mt-4 rounded-[20px] bg-slate p-4">
              <p className="text-xs uppercase tracking-[0.18em] text-muted">关键问题</p>
              <p className="mt-2 text-sm text-ink">{dimension.issue}</p>
            </div>
            <div className="mt-4 rounded-[20px] border border-line p-4">
              <p className="text-xs uppercase tracking-[0.18em] text-muted">修改动作</p>
              <p className="mt-2 text-sm text-ink">{dimension.action}</p>
            </div>
          </Card>
        ))}
      </div>
    </div>
  );
}
