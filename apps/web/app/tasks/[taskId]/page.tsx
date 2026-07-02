import { demoDashboard } from "@careerbridge/shared";

import { SectionHeader } from "@/components/section-header";
import { TaskWorkspace } from "@/components/task-workspace";

export default function TaskPage() {
  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="阶段 6"
        title="个性化成果任务工作台"
        description="任务从高优先级能力缺口出发，经模板筛选后再做场景个性化。示例只帮助用户理解成果形态，不能等同于真实任务。"
      />
      <TaskWorkspace task={demoDashboard.activeTask} />
    </div>
  );
}
