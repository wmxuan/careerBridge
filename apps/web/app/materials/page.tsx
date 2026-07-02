import { SectionHeader } from "@/components/section-header";
import { Card } from "@/components/ui/card";
import { StatusPill } from "@/components/status-pill";

export default function MaterialsPage() {
  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="阶段 2"
        title="输入简历与目标 JD"
        description="MVP 支持粘贴文本和文件上传双路径。这里先展示静态流程与确认位，后续会接入解析、置信度和用户修订。"
      />

      <div className="grid gap-5 xl:grid-cols-[1fr_1fr]">
        <Card className="p-6">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-semibold">个人简历</h2>
            <StatusPill label="待解析" tone="warn" />
          </div>
          <textarea
            className="mt-4 min-h-[320px] w-full rounded-[24px] border border-line bg-slate p-4 text-sm leading-7"
            defaultValue="2019-2024 年负责 IoT 售后交付与项目推进，协调研发、测试和客服团队，优化故障工单流程，推动内部知识库建设和标准化问题分流。"
          />
          <div className="mt-4 rounded-[20px] bg-slate p-4 text-sm text-muted">
            文件解析失败时，系统允许直接粘贴文本继续，不阻断整体流程。
          </div>
        </Card>

        <Card className="p-6">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-semibold">目标岗位 JD（至少 3 份）</h2>
            <StatusPill label="3 份已录入" tone="accent" />
          </div>
          <div className="mt-4 space-y-4">
            {[
              "需要负责 AI 助手类产品需求分析、方案设计、效果评测与跨团队推进。",
              "要求熟悉 Prompt、RAG 或 Agent 类 AI 应用产品的边界与评估方法。",
              "需要具备较强的问题拆解、用户场景分析和异常处理设计能力。"
            ].map((jd, index) => (
              <textarea
                key={jd}
                className="min-h-[96px] w-full rounded-[24px] border border-line bg-slate p-4 text-sm leading-7"
                defaultValue={`JD ${index + 1}：${jd}`}
              />
            ))}
          </div>
        </Card>
      </div>
    </div>
  );
}
