import { SectionHeader } from "@/components/section-header";
import { Card } from "@/components/ui/card";
import { StatusPill } from "@/components/status-pill";

export default function SubmitPage() {
  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="阶段 7"
        title="提交成果"
        description="MVP 支持文本、Markdown、PDF、Word 和图片等提交形式。每次正式提交都会形成不可变版本，避免覆盖历史证据。"
      />

      <Card className="p-6">
        <div className="flex items-center justify-between">
          <h2 className="text-xl font-semibold">当前提交版本 v2</h2>
          <StatusPill label="待评审" tone="warn" />
        </div>

        <textarea
          className="mt-5 min-h-[320px] w-full rounded-[24px] border border-line bg-slate p-4 text-sm leading-7"
          defaultValue="问题定义：IoT 售后工程师在排障时需要快速定位标准处理方案，但当前知识分散、工单升级路径不清晰。第一版 AI 协助产品聚焦常见故障问答、引用来源展示和高风险问题转人工。"
        />

        <div className="mt-5 grid gap-4 md:grid-cols-3">
          <div className="rounded-[22px] bg-slate p-4 text-sm">
            <p className="font-semibold">要求 1</p>
            <p className="mt-2 text-muted">补齐完整评测问题集</p>
          </div>
          <div className="rounded-[22px] bg-slate p-4 text-sm">
            <p className="font-semibold">要求 2</p>
            <p className="mt-2 text-muted">解释异常兜底触发条件</p>
          </div>
          <div className="rounded-[22px] bg-slate p-4 text-sm">
            <p className="font-semibold">要求 3</p>
            <p className="mt-2 text-muted">标明范围内 / 范围外能力边界</p>
          </div>
        </div>
      </Card>
    </div>
  );
}
