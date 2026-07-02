import { demoDashboard } from "@careerbridge/shared";

import { ReviewPanel } from "@/components/review-panel";
import { SectionHeader } from "@/components/section-header";

export default function ReviewPage() {
  return (
    <div className="space-y-6">
      <SectionHeader
        eyebrow="阶段 7"
        title="结构化评审结果"
        description="评审结果必须逐维度给出分数、证据、问题与修改动作，不能只给模糊鼓励语。能力更新要等规则检查与复评通过后才会发生。"
      />
      <ReviewPanel review={demoDashboard.latestReview} />
    </div>
  );
}
