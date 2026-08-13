# Restructured Design System Playbook & Workflow Guide

Welcome to the restructured, fully actionable version of the **Design System Engineering Playbook v2** [1]. This document has been optimized to serve as a fast reference while you implement high-quality, spec-aligned design system components using Kiro agents.

---

## 🛠️ 1. Environment Setup & Taxonomy

### Prerequisites
Before any component work begins, ensure your workspace is fully set up with the following [1]:
*   **Version Control:** Git [1]
*   **Runtime:** Node.js 20+ [1]
*   **IDE:** VS Code [1]
*   **Agents:** Kiro installed [1]
*   **Access:** Figma access and Figma MCP access configured [1]
*   **Repository Init:** Ensure you create the repository and initialize Storybook prior to starting any component work [1].

### Storybook Taxonomy
We categorize UI artifacts using a strict 4-tier taxonomy [1]:
1.  **Foundations:** Tokens and visual language [1].
2.  **Components:** Publicly consumable APIs [1].
3.  **Patterns:** Multi-component experiences [1].
4.  **Primitives:** Internal building blocks (primitive stories **must** be co-located with implementation files) [1].

---

## 🤖 2. Kiro Agents & Mapping

We employ three specialized Kiro agents, each mapped to specific phases of the implementation cycle [2]:
*   **`design-system-architect`:** Responsible for initial analysis, React architecture proposals, and reuse audits [2].
*   **`figma-validator`:** Validates component implementations against Figma designs using Figma MCP [2].
*   **`component-reviewer`:** Performs standard checks across accessibility (A11y), API, Storybook, and code maintainability [2].

---

## 🔄 3. The Golden Workflow (Step-by-Step)

Follow these 9 steps sequentially to go from design spec to a released component [2]:

### Step 1: Component Analysis
*   **Agent:** `design-system-architect` [2]
*   **Objective:** Create a complete analysis report before writing code [2, 3].
*   **Prompt:** 
    > *"Using the attached [Component Name] Figma MCP component ([Figma Node URL]): Create a complete analysis report. Include hierarchy, variants, states, accessibility, layer structure, design tokens, Storybook implications, sizing, naming conventions and design-system recommendations. Do not generate code."* [2, 3]

### Step 2: Architecture Design
*   **Agent:** `design-system-architect` [2]
*   **Objective:** Formulate prop models, state structures, and identify public vs. internal boundaries [3].
*   **Prompt:**
    > *"Using the analysis report: propose React architecture. Identify public components, internal primitives, accessibility requirements, Storybook structure, prop model, state model and reuse opportunities. Do not generate code."* [3]

### Step 3: Reuse Audit
*   **Agent:** `design-system-architect` [2]
*   **Objective:** Ensure standard primitive building blocks are reused instead of inventing duplicate elements [3, 4].
*   **Prompt:**
    > *"Review existing primitives before creating new ones. Evaluate reuse of SpriteIcon, FieldLabel, FieldLabelRow, SupportingText, InputField, ButtonBase and ButtonIcon. Explain why any new primitive is required. Do not generate code."* [3, 4]

### Step 4: Component Generation
*   **Agent:** `design-system-architect` / Developer [2]
*   **Objective:** Generate all required source code, types, CSS styles, and CSF3 stories [4].
*   **Prompt:**
    > *"Using the approved Figma analysis, architecture proposal and reuse audit: Generate implementation. React, TypeScript, CSS Modules, Storybook CSF3. Reuse primitives. Use design tokens only. Generate component, types, styles, stories, Playground and Gallery. Prefer consistency over innovation."* [4]

### Step 5: Figma Validation
*   **Agent:** `figma-validator` [2]
*   **Objective:** Check visual and token alignment against Figma designs via Figma MCP [4, 5].
*   **Prompt:**
    > *"Validate this component against Figma MCP. Review hierarchy, variants, states, tokens, accessibility, Storybook coverage and primitive reuse. Categorize findings as P1 correctness, P2 maintainability and P3 documentation. Do not regenerate code. Return Executive Summary, Findings and Match Percentage."* [4, 5]

### Step 6: Fix P1/P2 Correctness
*   **Agent:** `figma-validator` [2]
*   **Objective:** Apply P1 and P2 findings to align the implementation completely with Figma design [5].
*   **Prompt:**
    > *"Apply all approved P1 and P2 findings. Preserve API stability. Maintain accessibility and Storybook compatibility. Reuse primitives. Return resolved findings, modified files, API changes and release readiness."* [5]

### Step 7: Accessibility & Code Quality Review
*   **Agent:** `component-reviewer` [2]
*   **Objective:** Conduct deep-dive audit of accessibility, Storybook structure, API design, and best practices [6].
*   **Prompt:**
    > *"Review the completed component implementation. Evaluate accessibility, design-system consistency, primitive reuse, Storybook quality, API design and code quality. Categorize findings into P1, P2 and P3. Return Executive Summary, Strengths, Findings, Alignment Score and Release Readiness."* [6]

### Step 8: Apply Reviewer Findings
*   **Agent:** `component-reviewer` [2]
*   **Objective:** Fix any remaining standard or accessibility gaps [6, 7].
*   **Prompt:**
    > *"Apply all approved findings from the Component Reviewer report. Fix all P1 findings and approved P2 findings. Preserve APIs, maintain accessibility, maintain Storybook standards and reuse primitives. Return findings resolved, files modified, API changes and release readiness."* [6, 7]

### Step 9: Release Component
*   **Objective:** Publish the finalized, verified component to consumers [2, 7].

---

## ✅ 4. Definition of Done (DoD) Checklist

A component is considered officially finished and ready for release **only** when all of the following criteria are completed [7]:
- [ ] **Figma validated:** Component aligns with the Figma design [7].
- [ ] **Accessibility reviewed:** Evaluated and approved for accessibility standards [7].
- [ ] **Playground story exists:** A sandbox-style Storybook story is available for public experimentation [7].
- [ ] **Gallery story exists:** Storybook contains a visual showcase of variants and states [7].
- [ ] **Uses design tokens:** Implementation relies strictly on authorized design tokens [7].
- [ ] **Reuse audit completed:** Potential to use existing primitives evaluated and documented [7].
- [ ] **No open P1 findings:** Every critical/correctness bug has been resolved [7].
- [ ] **Component review complete:** Quality reviewed and approved by the reviewer agent [7].

---

## 🗺️ 5. Recommended Component Roadmap

When scheduling work, prioritize components in the following chronological sequence [7, 8]:
1.  **RadioGroup** [7]
2.  **Select** [8]
3.  **Combobox** [8]
4.  **Foundations** *(Colors, Typography, Spacing, Elevation, Icons)* [8]
5.  **Tooltip** [8]
6.  **Popover** [8]
7.  **Modal** [8]
8.  **DataTable** [8]
