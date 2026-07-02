import type { GeneratedTaskView } from "@careerbridge/shared";

import { Card } from "@/components/ui/card";
import { ProgressStrip } from "@/components/progress-strip";
import { StatusPill } from "@/components/status-pill";

export function TaskWorkspace({ task }: { task: GeneratedTaskView }) {
  const completed = task.steps.filter((step) => step.done).length;
  const progress = Math.round((completed / task.steps.length) * 100);

  return (
    <div className="grid gap-5 xl:grid-cols-[1.25fr_0.75fr]">
      <Card className="p-6">
        <div className="flex flex-wrap items-center gap-2">
          <StatusPill label={`辅助级别 ${task.assistanceLevel}`} tone="accent" />
          <StatusPill label={`${task.estimatedHours} 小时`} />
          <StatusPill label={task.templateCode} />
        </div>

        <h2 className="mt-4 font-display text-3xl leading-tight">{task.title}</h2>
        <p className="mt-4 max-w-3xl text-sm leading-7 text-muted">{task.scenario}</p>

        <div className="mt-6 rounded-[24px] bg-slate p-5">
          <p className="text-sm font-semibold">为什么推荐这个任务</p>
          <ul className="mt-3 space-y-2 text-sm text-muted">
            {task.recommendationReason.map((reason) => (
              <li key={reason}>• {reason}</li>
            ))}
          </ul>
        </div>

        <div className="mt-6">
          <ProgressStrip value={progress} label="当前完成进度" />
        </div>

        <div className="mt-8 space-y-4">
          {task.steps.map((step, index) => (
            <div key={step.id} className="rounded-[24px] border border-line p-5">
              <div className="flex items-center justify-between gap-3">
                <div>
                  <p className="text-xs uppercase tracking-[0.18em] text-muted">
                    Step {index + 1}
                  </p>
                  <h3 className="mt-1 text-xl font-semibold">{step.title}</h3>
                </div>
                <StatusPill
                  label={step.done ? "已完成" : "当前步骤"}
                  tone={step.done ? "dark" : "accent"}
                />
              </div>
              <p className="mt-3 text-sm leading-7 text-muted">{step.description}</p>
              <div className="mt-4 rounded-[20px] bg-slate p-4">
                <p className="text-xs uppercase tracking-[0.18em] text-muted">最小产出</p>
                <p className="mt-2 text-sm text-ink">{step.output}</p>
              </div>
              <div className="mt-4 grid gap-4 md:grid-cols-2">
                <div>
                  <p className="text-sm font-semibold">当前需要的微型知识</p>
                  <ul className="mt-2 space-y-2 text-sm text-muted">
                    {step.knowledge.map((item) => (
                      <li key={item}>• {item}</li>
                    ))}
                  </ul>
                </div>
                <div>
                  <p className="text-sm font-semibold">常见错误</p>
                  <ul className="mt-2 space-y-2 text-sm text-muted">
                    {step.commonMistakes.map((item) => (
                      <li key={item}>• {item}</li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
          ))}
        </div>
      </Card>

      <div className="space-y-5">
        <Card className="p-6">
          <p className="text-sm font-semibold">最终成果清单</p>
          <ul className="mt-4 space-y-2 text-sm text-muted">
            {task.deliverables.map((deliverable) => (
              <li key={deliverable}>• {deliverable}</li>
            ))}
          </ul>
        </Card>

        <Card className="p-6">
          <p className="text-sm font-semibold">参考示例</p>
          <div className="mt-4 space-y-4">
            {task.examples.map((example) => (
              <div key={example.id} className="rounded-[22px] bg-slate p-4">
                <p className="text-base font-semibold">{example.title}</p>
                <p className="mt-2 text-sm text-muted">{example.scenario}</p>
                <p className="mt-3 text-sm leading-6 text-ink">{example.summary}</p>
                <ul className="mt-3 space-y-2 text-sm text-muted">
                  {example.annotations.map((annotation) => (
                    <li key={annotation}>• {annotation}</li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        </Card>

        <Card className="p-6">
          <p className="text-sm font-semibold">评分规则</p>
          <ul className="mt-4 space-y-2 text-sm text-muted">
            {task.rubricSummary.map((rubric) => (
              <li key={rubric}>• {rubric}</li>
            ))}
          </ul>
        </Card>
      </div>
    </div>
  );
}
