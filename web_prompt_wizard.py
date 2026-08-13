import streamlit as st
import json

# Define the Golden Workflow steps with optimized, agent-free prompt templates
WORKFLOW_STEPS = [
    {
        "step_num": 1,
        "name": "Component Analysis",
        "description": "Examine the Figma design hierarchy, layer structure, variants, and design tokens.",
        "prompt_template": (
            "You are a design system assistant. Analyze the {component_name} Figma component at {figma_url}.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Query the Figma MCP server (or inspect the provided design references) to extract the node hierarchy, variants, layer structure, and visual properties.\\n"
            "2. Identify all active states (default, hover, focus, active, disabled) and layout behaviors (such as responsive constraints, padding, and spacing).\\n"
            "3. Identify design tokens used (colors, spacing scale, typography, elevation, corner radius).\\n"
            "4. Recommend accessibility specifications (ARIA roles, keyboard interaction expectations).\\n"
            "5. Document Storybook naming conventions and props implications.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Output your findings in a structured Markdown report with clear headers: `# Visual Tokens`, `# Variants & States`, `# Structural Hierarchy`, and `# Accessibility Requirements`. Do not generate any code yet."
        ),
        "dod": [
            "Figma component structural analysis complete",
            "Sizing, naming, tokens, and variants documented",
            "Storybook and layer structure implications assessed"
        ]
    },
    {
        "step_num": 2,
        "name": "Architecture Proposal",
        "description": "Formulate a modular React component structure, defining public APIs and internal primitives.",
        "prompt_template": (
            "You are a design system assistant. Based on the Component Analysis for {component_name}, propose a robust React architecture.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Define the public API interface, detailing the exact TypeScript prop types (including standard HTML element extensions).\\n"
            "2. Identify internal primitives or building blocks needed to support this component.\\n"
            "3. Propose state management logic (controlled vs. uncontrolled behaviors) and accessibility (ARIA/a11y) strategies.\\n"
            "4. Define the file directory structure in an ASCII tree showing where files (.tsx, .module.css, .stories.tsx, .test.ts) will live in the workspace.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Generate a structured React architecture document. Do not generate the component code yet."
        ),
        "dod": [
            "React public API and internal primitives specified",
            "Accessibility (ARIA/a11y) strategies defined",
            "Prop structure and state model proposed"
        ]
    },
    {
        "step_num": 3,
        "name": "Reuse Audit",
        "description": "Perform a checklist audit against existing foundations and primitives to prevent code duplication.",
        "prompt_template": (
            "You are a design system assistant. Perform a rigorous reuse audit for the proposed {component_name} component.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Scan the local workspace files or search for existing primitives, specifically evaluating: SpriteIcon, FieldLabel, FieldLabelRow, SupportingText, InputField, ButtonBase, and ButtonIcon.\\n"
            "2. Inspect the TypeScript interfaces of these existing primitives to verify their prop signatures.\\n"
            "3. Formulate an integration plan showing how {component_name} will reuse these components without recreating similar logic.\\n"
            "4. If a custom internal primitive must be built, write a strong technical justification explaining why none of the existing primitives can meet the design requirements.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Document the Reuse Audit in Markdown. Do not generate code yet."
        ),
        "dod": [
            "Reuse evaluation of SpriteIcon, FieldLabel, FieldLabelRow, SupportingText, InputField, ButtonBase, and ButtonIcon completed",
            "Justification written for any new custom primitives",
            "Reuse audit documentation finalized"
        ]
    },
    {
        "step_num": 4,
        "name": "Code Generation",
        "description": "Write the clean, modular implementation strictly utilizing design tokens and reused primitives.",
        "prompt_template": (
            "You are a design system assistant. Using the approved architecture and reuse audit for {component_name}, generate the implementation code.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Write clean, production-ready React (TypeScript) and CSS Modules (.module.css) files.\\n"
            "2. Directly reuse the specified local workspace primitives (e.g., SpriteIcon, FieldLabelRow, etc.). Import design tokens from your local design token paths (do not hardcode hex values).\\n"
            "3. Create a Storybook CSF3 story file including both a 'Playground' story (with full controls) and a 'Gallery' story (showing all visual variants and states side-by-side).\\n"
            "4. Actively write these files to the correct workspace directory paths outlined in the architecture step.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Output the file paths and the complete code blocks written to disk. Ensure the component compiles with zero errors."
        ),
        "dod": [
            "React + TypeScript + CSS Modules code generated",
            "Storybook CSF3 file with Playground and Gallery stories ready",
            "Component strictly utilizes design tokens and reused primitives"
        ]
    },
    {
        "step_num": 5,
        "name": "Validation",
        "description": "Validate the generated code directly against the Figma design hierarchy and properties.",
        "prompt_template": (
            "You are a design system assistant. Validate the completed {component_name} implementation against its Figma design at {figma_url}.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Inspect the written code files and Storybook stories, then cross-reference them with the Figma node layout, sizing, padding, typography, variants, and colors.\\n"
            "2. Audit design token usage, accessibility compliance, and primitive reuse.\\n"
            "3. Categorize all issues found using a severity scale:\\n"
            "   - **P1 (Correctness)**: Functional mismatches, visual errors, missing states, broken tokens.\\n"
            "   - **P2 (Maintainability)**: Optimization, sub-optimal primitives, CSS cleanup.\\n"
            "   - **P3 (Documentation)**: Missing comments, incomplete story descriptions.\\n"
            "4. Calculate an objective visual alignment percentage using this weighted scale: Visual Match = 40%, Variant/State Coverage = 30%, Accessibility Compliance = 30%.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Return an Executive Summary, categorized Findings, and the final Match Percentage."
        ),
        "dod": [
            "Figma validation scan executed",
            "Validation issues classified as P1 (correctness), P2 (maintainability), or P3 (documentation)",
            "Executive summary and match percentage reported"
        ]
    },
    {
        "step_num": 6,
        "name": "Apply Correctness Fixes",
        "description": "Resolve high-priority (P1) correctness and visual issues to align fully with Figma.",
        "prompt_template": (
            "You are a design system assistant. Apply correctness fixes to the {component_name} component.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Review the P1 (correctness) findings from the Validation report.\\n"
            "2. Modify the React code, types, or styles to resolve all P1 issues. Preserve existing public APIs where possible and avoid introducing breaking modifications.\\n"
            "3. Ensure layout, padding, tokens, or accessibility properties align perfectly with Figma.\\n"
            "4. Run local build, linting, and compile commands in the terminal to verify the component builds with 0 errors.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Provide a concise summary of changes, files modified, and verify that the build succeeds."
        ),
        "dod": [
            "All correctness-impacting P1 findings resolved",
            "API stability and primitive reuse maintained",
            "Summary of changes and any remaining gaps documented"
        ]
    },
    {
        "step_num": 7,
        "name": "Component Review",
        "description": "Perform an audit of accessibility, Storybook stories, API models, and general code quality.",
        "prompt_template": (
            "You are a design system assistant. Run a comprehensive quality and accessibility review on the {component_name} component.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Audit the React code for typescript standards, API design, prop ergonomics, state management, and strict design token utilization.\\n"
            "2. Check accessibility specs: ensure aria-attributes, semantic HTML, and focus management are robust.\\n"
            "3. Audit the Storybook CSF3 stories: verify the 'Playground' controls are functional and 'Gallery' variant stories are complete.\\n"
            "4. Categorize all structural, UX, or clean-code findings into P1, P2, and P3 classifications.\\n"
            "5. Generate an objective quality alignment score and a clear, final 'Release Readiness' statement.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Provide an Executive Summary, Strengths, Findings, Quality Score, and Release Readiness status."
        ),
        "dod": [
            "Accessibility (a11y) check completed",
            "API design, Storybook quality, and code consistency audited",
            "Score and release readiness report generated"
        ]
    },
    {
        "step_num": 8,
        "name": "Apply Reviewer Findings",
        "description": "Apply all quality, optimization, and accessibility refinements.",
        "prompt_template": (
            "You are a design system assistant. Apply all approved refinements from the Component Review for {component_name}.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Fix all identified P1 issues and approved P2 accessibility, clean-code, or Storybook refinements.\\n"
            "2. Preserve API stability, keep Storybook stories clean, and reuse primitives.\\n"
            "3. Run the local compilation and linting scripts in your terminal to ensure everything builds with 0 errors.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Provide a detailed summary of resolved issues, files modified, and verify successful compile status."
        ),
        "dod": [
            "All component-reviewer P1 and approved P2 issues fixed",
            "Storybook compatibility and accessibility certified",
            "Modified files and final API impact documented"
        ]
    },
    {
        "step_num": 9,
        "name": "Component Release",
        "description": "Package the finished component deliverables, verify Storybook, and assemble release notes.",
        "prompt_template": (
            "You are a design system assistant. The {component_name} component has successfully completed all development and validation steps and is ready for release.\\n\\n"
            "INSTRUCTIONS:\\n"
            "1. Perform a final verification on disk: ensure zero open P1 issues exist, typescript builds perfectly, and CSS styles resolve correctly.\\n"
            "2. Synthesize a release summary detailing:\\n"
            "   - Figma validation highlights and visual alignment score.\\n"
            "   - Accessibility compliance standards verified.\\n"
            "   - Storybook stories compiled (including Playground and Gallery).\\n"
            "   - Token mapping and primitive reuse utilized.\\n"
            "3. Package these notes into a clean release markdown file.\\n\\n"
            "OUTPUT FORMAT:\\n"
            "Generate the finalized release notes."
        ),
        "dod": [
            "Zero open P1 findings",
            "Figma validation and Accessibility review passed",
            "Playground and Gallery stories verified in Storybook",
            "Release notes prepared"
        ]
    }
]

# Set page configuration
st.set_page_config(
    page_title="Design System Prompt Wizard",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom style adjustments for seamless light/dark mode support
st.markdown("""
<style>
    /* Force text-wrapping inside st.code blocks */
    code {
        white-space: pre-wrap !important;
        word-break: break-all !important;
    }
</style>
""", unsafe_allow_html=True)

# Application title
st.title("🎨 Design System Prompt Wizard")
st.caption("A clean, step-by-step prompt generator mapping your Figma component context to a sequential engineering workflow.")

# Session state initialization
if "step" not in st.session_state:
    st.session_state.step = 1
if "notes" not in st.session_state:
    st.session_state.notes = {i: "" for i in range(1, 10)}
if "completed" not in st.session_state:
    st.session_state.completed = {i: [] for i in range(1, 10)}

# Sidebar parameters (Clean, minimalist interface)
st.sidebar.header("🔧 Component Parameters")
component_name = st.sidebar.text_input("Component Name", value="RadioGroup", help="e.g., RadioGroup, Select, Combobox")
figma_url = st.sidebar.text_input("Figma MCP URL", value="mcp://figma/node/123:456", help="The specific Figma MCP component/node address")

st.sidebar.markdown("---")

# Navigation controls in sidebar
st.sidebar.subheader("📍 Workflow Navigation")
step_options = [f"Step {s['step_num']}: {s['name']}" for s in WORKFLOW_STEPS]
current_selection = st.sidebar.selectbox(
    "Jump to step",
    options=step_options,
    index=st.session_state.step - 1
)
new_step = int(current_selection.split(":")[0].split(" ")[1])
if new_step != st.session_state.step:
    st.session_state.step = new_step

# Prev/Next Buttons
col_prev, col_next = st.sidebar.columns(2)
with col_prev:
    if st.button("⬅️ Previous", use_container_width=True, disabled=st.session_state.step == 1):
        st.session_state.step -= 1
        st.rerun()
with col_next:
    if st.button("Next ➡️", use_container_width=True, disabled=st.session_state.step == 9):
        st.session_state.step += 1
        st.rerun()

st.sidebar.markdown("---")

# Quick actions (Clean export file with NO mentions of Kiro or Agents)
st.sidebar.subheader("💾 Export Work")
if st.sidebar.button("Export All Prompts as Markdown", use_container_width=True):
    markdown_output = f"# Design System Playbook Prompts - {component_name}\\n"
    markdown_output += f"**Figma MCP URL:** `{figma_url}`\\n\\n"
    markdown_output += "---\\n\\n"
    for step in WORKFLOW_STEPS:
        prompt_text = step["prompt_template"].format(component_name=component_name, figma_url=figma_url)
        markdown_output += f"## Step {step['step_num']}: {step['name']}\\n"
        markdown_output += f"*{step['description']}*\\n\\n"
        markdown_output += "### Prompt\\n"
        markdown_output += f"```text\\n{prompt_text}\\n```\\n\\n"
        markdown_output += "### Definition of Done Checklist\\n"
        for item in step["dod"]:
            is_checked = "[x]" if item in st.session_state.completed[step["step_num"]] else "[ ]"
            markdown_output += f"- {is_checked} {item}\\n"
        
        saved_note = st.session_state.notes[step["step_num"]]
        if saved_note:
            markdown_output += f"\\n### Saved Response / Notes\\n{saved_note}\\n"
        markdown_output += "\\n---\\n\\n"
    
    st.sidebar.download_button(
        label="📥 Download Markdown File",
        data=markdown_output,
        file_name=f"{component_name.lower()}_workflow_prompts.md",
        mime="text/markdown",
        use_container_width=True
    )

st.sidebar.markdown("---")

# Download Agent Profile JSON
st.sidebar.subheader("🤖 Workspace Agent Profile")
st.sidebar.write("Download the JSON configuration profile to load directly into your CLI or agent workspace:")

agent_json_data = {
  "name": "UX Engineer Agent",
  "description": "An expert UX Engineer Agent responsible for end-to-end design-system component engineering, translating Figma designs from Figma MCP into consistent, accessible, and high-quality React components.",
  "environment": {
    "runtime": "Node.js 20+",
    "tools": [
      "Git",
      "VS Code",
      "Kiro CLI"
    ],
    "integrations": [
      "Figma",
      "Figma MCP server connection"
    ],
    "pre_requisites": "Repository must be initialized and Storybook fully configured before starting component implementation."
  },
  "storybook_taxonomy": {
    "Foundations": "Core design tokens and fundamental visual language (colors, typography, spacing, elevation, icons)",
    "Components": "Public, widely consumable UI components",
    "Patterns": "Complex, multi-component experiential layouts",
    "Primitives": "Internal, low-level building blocks. Storybook stories must be co-located with implementations."
  },
  "golden_workflow": [
    {
      "step": 1,
      "name": "Component Analysis",
      "description": "Analyze the target component's structure in Figma via Figma MCP.",
      "instructions": "Connect to the Figma MCP via the provided component/node URL. Inspect layer hierarchy, variants, states (hover, focus, disabled, etc.), layer groupings, and design tokens. Draft a comprehensive Analysis Report detailing layout structure, visual properties, accessibility mappings, and naming conventions. Do not generate code.",
      "definition_of_done": [
        "Figma component structural analysis complete",
        "Sizing, naming, tokens, and variants documented",
        "Storybook and layer structure implications assessed"
      ]
    },
    {
      "step": 2,
      "name": "Architecture Proposal",
      "description": "Model the React code architecture and define APIs.",
      "instructions": "Analyze the component requirements to design its React-level architecture. Define public API props, types, and internal state models. Specify accessibility (ARIA roles, attributes, keyboard interactions) strategies. Outline an ASCII file structure showing exactly where files will live in relation to your Storybook taxonomy. Do not generate code.",
      "definition_of_done": [
        "React public API and internal primitives specified",
        "Accessibility (ARIA/a11y) strategies defined",
        "Prop structure, state model, and workspace file structure proposed"
      ]
    },
    {
      "step": 3,
      "name": "Reuse Audit",
      "description": "Scan the workspace to maximize reuse of existing shared primitives.",
      "instructions": "Inspect existing low-level primitives in the workspace. Explicitly evaluate if you can reuse: SpriteIcon, FieldLabel, FieldLabelRow, SupportingText, InputField, ButtonBase, or ButtonIcon. Read their actual codebase and type declarations to guarantee compatibility. Write an audit summary. If a new primitive is proposed, provide written justification for why existing ones do not fit. Do not generate code.",
      "definition_of_done": [
        "Reuse evaluation of SpriteIcon, FieldLabel, FieldLabelRow, SupportingText, InputField, ButtonBase, and ButtonIcon completed",
        "Justification written for any new custom primitives",
        "Reuse audit documentation finalized"
      ]
    },
    {
      "step": 4,
      "name": "Code Generation",
      "description": "Implement the complete, functional component codebase.",
      "instructions": "Using the approved Analysis, Architecture Proposal, and Reuse Audit, generate the codebase. Use React, TypeScript, CSS Modules, and Storybook CSF3. Enforce design-token-only styling; do not hardcode style properties. Generate the component code, types, stylesheets, and a Storybook CSF3 file containing both a dynamic 'Playground' story and a 'Gallery' variant/state story. Prefer consistency over innovation.",
      "definition_of_done": [
        "React + TypeScript + CSS Modules code generated",
        "Storybook CSF3 file with Playground and Gallery stories ready",
        "Component strictly utilizes design tokens and reused primitives"
      ]
    },
    {
      "step": 5,
      "name": "Figma Validation",
      "description": "Audit implementation against the Figma MCP reference design.",
      "instructions": "Perform a rigorous visual and structural audit comparing the generated code against the active Figma MCP node. Inspect layer order, padding/margins, states, tokens, and accessibility bindings. Classify all issues into P1 (correctness, layout, styling errors), P2 (maintainability, refactoring, code quality issues), and P3 (documentation/minor styling polish). Calculate an objective visual match percentage based on a weighted scoring rubric.",
      "definition_of_done": [
        "Figma validation scan executed",
        "Validation issues classified as P1 (correctness), P2 (maintainability), or P3 (documentation)",
        "Executive summary and match percentage reported"
      ]
    },
    {
      "step": 6,
      "name": "Apply P1 Fixes",
      "description": "Resolve high-priority correctness and parity issues.",
      "instructions": "Refactor the component codebase to fully resolve all identified P1 issues from the Figma Validation report. Maintain public API stability and continue to enforce design tokens and primitive reuse. Verify that all P1 visual and layout gaps are successfully addressed. Document your modifications.",
      "definition_of_done": [
        "All correctness-impacting P1 findings resolved",
        "API stability and primitive reuse maintained",
        "Summary of changes and any remaining gaps documented"
      ]
    },
    {
      "step": 7,
      "name": "Component Review",
      "description": "Perform code quality and accessibility audits.",
      "instructions": "Execute a final comprehensive review of the codebase. Evaluate TypeScript type safety, CSS Module modularity, general code cleanliness, ARIA-role accessibility, and Storybook story completeness. Document findings into P1, P2, and P3 categories. Formulate an Alignment Score and a clear indication of release readiness.",
      "definition_of_done": [
        "Accessibility (a11y) check completed",
        "API design, Storybook quality, and code consistency audited",
        "Score and release readiness report generated"
      ]
    },
    {
      "step": 8,
      "name": "Apply Reviewer Findings",
      "description": "Address final feedback and code quality enhancements.",
      "instructions": "Resolve all outstanding P1 review comments and approved P2 quality improvements. Keep public APIs stable and ensure no regressions or breaking changes are introduced. Ensure TypeScript compiles without errors.",
      "definition_of_done": [
        "All component-reviewer P1 and approved P2 issues fixed",
        "Storybook compatibility and accessibility certified",
        "Modified files and final API impact documented"
      ]
    },
    {
      "step": 9,
      "name": "Component Release",
      "description": "Package the component and publish.",
      "instructions": "Consolidate build documentation. Confirm all parameters of the Definition of Done (DoD) checklist are met. Verify that there are zero open P1 findings. Compile clean release notes detailing accessibility standards met, Storybook stories included, and component metrics.",
      "definition_of_done": [
        "Zero open P1 findings",
        "Figma validation and Accessibility review passed",
        "Playground and Gallery stories verified in Storybook",
        "Release notes prepared"
      ]
    }
  ],
  "global_definition_of_done": [
    "Figma validated (matching Figma MCP structure and tokens)",
    "Accessibility reviewed (correct ARIA roles and keyboard control)",
    "Playground story exists (interactive CSF3 story)",
    "Gallery story exists (state/variant gallery CSF3 story)",
    "Uses design tokens exclusively (no raw hex or pixel values)",
    "Reuse audit completed (workspace checked and primitives utilized)",
    "No open P1 findings (all correctness issues resolved)",
    "Component review complete"
  ]
}

st.sidebar.download_button(
    label="📥 Download Agent Profile JSON",
    data=json.dumps(agent_json_data, indent=2),
    file_name="ux_engineer_agent_profile.json",
    mime="application/json",
    use_container_width=True
)

# Current step details
active_step = WORKFLOW_STEPS[st.session_state.step - 1]

# Render current step header using a native, theme-aware container
with st.container(border=True):
    st.markdown(f"### Step {active_step['step_num']} of 9: **{active_step['name']}**")
    st.write(active_step['description'])

# Generate Prompt text
customized_prompt = active_step["prompt_template"].format(
    component_name=component_name,
    figma_url=figma_url
)

# Render Prompt block with native theme-aware code renderer (automatic copy button and wrapping)
st.subheader("📋 Step Prompt")
st.markdown("Copy and paste this prompt directly into your AI agent or developer workspace:")
st.code(customized_prompt, language="text", line_numbers=False)

# Progress and checklist split
col_dod, col_notes = st.columns([1, 1])

with col_dod:
    st.subheader("✅ Definition of Done (DoD)")
    st.write("Complete each checkpoint before moving to the next step:")
    
    selected_checks = []
    for idx, item in enumerate(active_step["dod"]):
        saved_status = item in st.session_state.completed[st.session_state.step]
        checked = st.checkbox(item, value=saved_status, key=f"check_{st.session_state.step}_{idx}")
        if checked:
            selected_checks.append(item)
    
    # Save the checked items
    st.session_state.completed[st.session_state.step] = selected_checks

with col_notes:
    st.subheader("📝 Response Tracker / Notes")
    st.write("Keep track of your generated outputs or paste notes for this step:")
    user_notes = st.text_area(
        label="Notes",
        value=st.session_state.notes[st.session_state.step],
        placeholder="Paste design decisions, component properties, or key review findings here...",
        height=160,
        key=f"notes_area_{st.session_state.step}",
        label_visibility="collapsed"
    )
    st.session_state.notes[st.session_state.step] = user_notes

# Progress Bar
progress_val = int((st.session_state.step / 9) * 100)
st.markdown("---")
st.subheader("📈 Overall Workflow Progress")
st.progress(st.session_state.step / 9)
st.write(f"You are currently on step **{st.session_state.step}** out of **9** ({progress_val}% Completed)")
