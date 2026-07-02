import { SectionHeader } from "@/components/section-header";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export default function GoalsPage() {
  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="阶段 1"
        title="创建转型目标"
        description="用户先定义目标角色、方向、求职时间和可投入时间。这里先用静态 MVP 预填示例演示完整流程，下一阶段会接入真实表单和持久化。"
      />

      <Card className="p-6">
        <div className="grid gap-5 md:grid-cols-2">
          <label className="space-y-2 text-sm">
            <span className="text-muted">当前角色</span>
            <input className="w-full rounded-2xl border border-line bg-slate px-4 py-3" defaultValue="IoT 交付项目经理" />
          </label>
          <label className="space-y-2 text-sm">
            <span className="text-muted">目标角色</span>
            <input className="w-full rounded-2xl border border-line bg-slate px-4 py-3" defaultValue="AI 产品经理" />
          </label>
          <label className="space-y-2 text-sm">
            <span className="text-muted">细分方向</span>
            <input className="w-full rounded-2xl border border-line bg-slate px-4 py-3" defaultValue="AI 应用产品 / B2B 场景" />
          </label>
          <label className="space-y-2 text-sm">
            <span className="text-muted">求职目标日期</span>
            <input className="w-full rounded-2xl border border-line bg-slate px-4 py-3" defaultValue="2026-10-15" />
          </label>
          <label className="space-y-2 text-sm">
            <span className="text-muted">每周可投入时间</span>
            <input className="w-full rounded-2xl border border-line bg-slate px-4 py-3" defaultValue="12 小时" />
          </label>
          <label className="space-y-2 text-sm">
            <span className="text-muted">当前最主要困难</span>
            <input className="w-full rounded-2xl border border-line bg-slate px-4 py-3" defaultValue="不知道哪些经验能迁移，也不知道该先做什么成果" />
          </label>
        </div>

        <div className="mt-6 flex gap-3">
          <Button>保存目标</Button>
          <Button variant="outline">继续到材料输入</Button>
        </div>
      </Card>
    </div>
  );
}
