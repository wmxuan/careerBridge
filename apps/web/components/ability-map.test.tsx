import React from "react";
import { describe, expect, it } from "vitest";
import { renderToStaticMarkup } from "react-dom/server";
import { demoDashboard } from "@careerbridge/shared";

import { AbilityMap } from "./ability-map";

describe("AbilityMap", () => {
  it("renders ability cards with migration statuses", () => {
    const html = renderToStaticMarkup(<AbilityMap abilities={demoDashboard.topGaps} />);

    expect(html).toContain("AI 评测");
    expect(html).toContain("需补强");
  });
});
