export type AbilityPriority = "P0" | "P1" | "P2" | "DEFERRED";

export type MigrationStatus =
  | "HAS_ABILITY"
  | "DIRECT_TRANSFER"
  | "TRANSLATED_TRANSFER"
  | "NEEDS_STRENGTHENING"
  | "MISSING"
  | "INSUFFICIENT_EVIDENCE"
  | "DEFERRED";

export type AssistanceLevel = "A1" | "A2" | "A3" | "A4";

export interface AbilityView {
  id: string;
  code: string;
  name: string;
  category: string;
  currentLevel: number;
  targetLevel: number;
  confidence: number;
  priority: AbilityPriority;
  migrationStatus: MigrationStatus;
  evidenceSummary: string[];
  recommendation: string;
}

export interface TaskStepView {
  id: string;
  title: string;
  description: string;
  output: string;
  knowledge: string[];
  commonMistakes: string[];
  done: boolean;
}

export interface ExampleArtifactView {
  id: string;
  title: string;
  scenario: string;
  summary: string;
  annotations: string[];
}

export interface ReviewDimensionView {
  code: string;
  name: string;
  score: number;
  maxScore: number;
  evidence: string;
  issue: string;
  action: string;
}

export interface ReviewView {
  id: string;
  totalScore: number;
  passThreshold: number;
  passed: boolean;
  targetLevelReached: boolean;
  criticalIssues: string[];
  nextRequirements: string[];
  dimensions: ReviewDimensionView[];
}

export interface GeneratedTaskView {
  id: string;
  title: string;
  templateCode: string;
  scenario: string;
  recommendationReason: string[];
  estimatedHours: number;
  assistanceLevel: AssistanceLevel;
  targetAbilities: string[];
  deliverables: string[];
  steps: TaskStepView[];
  examples: ExampleArtifactView[];
  rubricSummary: string[];
}

export interface RoadmapItemView {
  id: string;
  title: string;
  phase: string;
  priority: AbilityPriority;
  rationale: string[];
  estimatedHours: number;
  outcome: string;
}

export interface DashboardView {
  goalTitle: string;
  currentRole: string;
  targetRole: string;
  weeklyHours: number;
  deadline: string;
  nextAction: string;
  topGaps: AbilityView[];
  roadmap: RoadmapItemView[];
  activeTask: GeneratedTaskView;
  latestReview: ReviewView;
}
