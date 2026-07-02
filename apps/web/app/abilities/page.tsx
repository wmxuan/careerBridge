import { demoDashboard } from "@careerbridge/shared";

import { AbilityMap } from "@/components/ability-map";
import { SectionHeader } from "@/components/section-header";

export default function AbilitiesPage() {
  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="阶段 4"
        title="能力迁移地图"
        description="页面按能力对象展示当前等级、目标等级、迁移状态、置信度和证据依据，不使用单一总分掩盖关键差距。"
      />
      <AbilityMap abilities={demoDashboard.topGaps} />
    </div>
  );
}
