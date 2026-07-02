import type { AbilityView } from "@careerbridge/shared";

import { Card } from "@/components/ui/card";
import { StatusPill } from "@/components/status-pill";

const statusMap: Record<AbilityView["migrationStatus"], string> = {
  HAS_ABILITY: "已具备",
  DIRECT_TRANSFER: "直接可迁移",
  TRANSLATED_TRANSFER: "转译后可迁移",
  NEEDS_STRENGTHENING: "需补强",
  MISSING: "完全缺失",
  INSUFFICIENT_EVIDENCE: "证据不足",
  DEFERRED: "暂不学习"
};

const toneMap: Record<AbilityView["priority"], "accent" | "warn" | "neutral" | "dark"> = {
  P0: "warn",
  P1: "accent",
  P2: "neutral",
  DEFERRED: "dark"
};

export function AbilityMap({ abilities }: { abilities: AbilityView[] }) {
  return (
    <div className="grid gap-4 lg:grid-cols-3">
      {abilities.map((ability) => (
        <Card key={ability.id} className="p-5">
          <div className="flex items-start justify-between gap-3">
            <div>
              <p className="text-xs uppercase tracking-[0.18em] text-muted">{ability.category}</p>
              <h3 className="mt-2 text-lg font-semibold">{ability.name}</h3>
            </div>
            <StatusPill label={ability.priority} tone={toneMap[ability.priority]} />
          </div>

          <div className="mt-4 flex flex-wrap gap-2">
            <StatusPill label={statusMap[ability.migrationStatus]} />
            <StatusPill label={`置信度 ${Math.round(ability.confidence * 100)}%`} tone="accent" />
          </div>

          <div className="mt-5 grid grid-cols-2 gap-3 rounded-[22px] bg-slate p-4">
            <div>
              <p className="text-xs text-muted">当前等级</p>
              <p className="mt-1 text-2xl font-semibold">L{ability.currentLevel}</p>
            </div>
            <div>
              <p className="text-xs text-muted">目标等级</p>
              <p className="mt-1 text-2xl font-semibold">L{ability.targetLevel}</p>
            </div>
          </div>

          <ul className="mt-5 space-y-2 text-sm text-muted">
            {ability.evidenceSummary.map((summary) => (
              <li key={summary}>• {summary}</li>
            ))}
          </ul>

          <p className="mt-4 text-sm leading-6 text-ink">{ability.recommendation}</p>
        </Card>
      ))}
    </div>
  );
}
