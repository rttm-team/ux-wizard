import streamlit as st
import json

# Define the highly optimized, agent-ready Golden Workflow steps with metadata
# Optimized to instruct tool-using agents (e.g., Claude Code) with local workspace and MCP access
WORKFLOW_STEPS = [
    {
        "step_num": 1,
        "name": "Component Analysis",
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Using your Figma MCP connection, query and deeply inspect the Figma node for the "
            "'{component_name}' component at reference URL: {figma_url}.\n\n"
            "Perform a rigorous structural scan. Query the component's nested children, visual tokens, "
            "layout properties, and available design variants/states.\n\n"
            "Generate a structured Markdown analysis report in your terminal containing the following exact sections:\n"
            "1. # Component Hierarchy & Layer Structure\n"
            "2. # Layout & Sizing Tokens (padding, gap, radius, sizing constraints)\n"
            "3. # Variants & States (states mapped to CSS selectors/attributes)\n"
            "4. # Accessibility Intent (implicit roles, focus rules, labels)\n"
            "5. # Storybook & Design System Recommendations (naming conventions, potential layout limitations)\n\n"
            "Do not generate any implementation code yet."
        ),
        "dod": [
            "Figma component structural analysis complete via MCP inspection",
            "Sizing, naming, tokens, and variants fully documented in Markdown",
            "Storybook and layout-level implications assessed"
        ]
    },
    {
        "step_num": 2,
        "name": "Architecture Proposal",
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Based on the completed Component Analysis for '{component_name}', formulate a "
            "comprehensive React + TypeScript component architecture proposal.\n\n"
            "Your architecture proposal must define:\n"
            "1. Public Component APIs (Props interfaces, public-facing subcomponents, and compound components)\n"
            "2. Internal Primitives (internal helper components and layout blocks)\n"
            "3. State & Event Model (uncontrolled/controlled props, callback signatures, and internal React states)\n"
            "4. Keyboard Navigation & ARIA Compliance strategies (roles, attributes, screen reader behavior)\n"
            "5. Workspace File Placement Map: Output an ASCII directory tree representing exactly where all files "
            "(.tsx, .module.css, .stories.tsx, .test.ts) will reside relative to the project root directory.\n\n"
            "Do not write final implementation code yet."
        ),
        "dod": [
            "React public API and internal helper primitives specified",
            "Keyboard navigation and ARIA strategies outlined",
            "Prop interfaces, state patterns, and complete ASCII file structure proposed"
        ]
    },
    {
        "step_num": 3,
        "name": "Reuse Audit",
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Perform a workspace-wide reuse audit to verify which existing UI primitives can be reused "
            "for '{component_name}' rather than creating brand new ones from scratch.\n\n"
            "First, search the local workspace for implementations of the following standard primitives:\n"
            "  - SpriteIcon\n"
            "  - FieldLabel\n"
            "  - FieldLabelRow\n"
            "  - SupportingText\n"
            "  - InputField\n"
            "  - ButtonBase\n"
            "  - ButtonIcon\n\n"
            "Locate and read their TypeScript definition files (.ts/.tsx) to inspect their actual prop signatures. "
            "Provide an explicit evaluation of which primitives you will leverage and how they map to the prop definitions "
            "needed for '{component_name}'. If a new primitive is absolutely necessary, write a formal justification "
            "explaining why existing workspace primitives cannot fulfill the requirements. Do not write implementation code."
        ),
        "dod": [
            "Reused primitives' prop types inspected locally in workspace files",
            "Mapping of SpriteIcon, FieldLabelRow, etc. to current component verified",
            "Technical justification provided for any custom primitive additions"
        ]
    },
    {
        "step_num": 4,
        "name": "Code Generation",
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Now, implement the '{component_name}' component by generating the complete codebase. "
            "Write the files directly to your workspace using your file-writing tools based on the ASCII file structure approved in Step 2.\n\n"
            "Adhere strictly to these design-system engineering standards:\n"
            "- Core Stack: React, TypeScript, CSS Modules (.module.css), Storybook CSF3, and testing-library.\n"
            "- Primitive Reuse: Reuse local workspace primitives (e.g., SpriteIcon, FieldLabelRow) as audited in Step 3.\n"
            "- Token-First styling: Use exclusively system design tokens. Do not hardcode any CSS pixel heights, widths, margins, colors, or transitions.\n"
            "- Storybook: Generate a `.stories.tsx` file containing at least a 'Playground' story (with full controls) and a 'Gallery' story showcasing every variant and state side-by-side.\n"
            "- Consistency: Prioritize system alignment over code innovation."
        ),
        "dod": [
            "React components, types, and CSS Modules written directly to the filesystem",
            "Storybook CSF3 stories created with functional 'Playground' and 'Gallery' modes",
            "No hardcoded CSS visual styling; strictly uses design system tokens"
        ]
    },
    {
        "step_num": 5,
        "name": "Figma Validation",
        "agent": "figma-validator",
        "agent_desc": "Validates the implementation against the Figma MCP reference",
        "prompt_template": (
            "Validate your implemented '{component_name}' code against the Figma MCP node ({figma_url}).\n\n"
            "Run a comparative inspection of the written styles, layers, DOM output, state variants, "
            "and tokens against the Figma reference. Compile your findings and group them by severity:\n"
            "- P1: Correctness (broken states, missing layers, incorrect HTML structure, non-functional transitions)\n"
            "- P2: Maintainability (poor naming conventions, missed token mappings, suboptimal primitive reuse)\n"
            "- P3: Documentation (missing Storybook variations, poor prop comments)\n\n"
            "Provide an objective weighted Match Percentage based on: Visual/Layout Match (40%), State/Variant Coverage (30%), "
            "and Token & Primitive Compliance (30%). Do not modify or regenerate any code during this validation step."
        ),
        "dod": [
            "Complete comparison between local implementation and Figma node executed",
            "Discrepancies cataloged and classified strictly by severity (P1, P2, P3)",
            "Match score computed via weighted compliance formula"
        ]
    },
    {
        "step_num": 6,
        "name": "Apply P1 Fixes",
        "agent": "figma-validator",
        "agent_desc": "Validates the implementation against the Figma MCP reference",
        "prompt_template": (
            "Modify the implemented files to resolve all P1 correctness findings identified in the Figma Validation "
            "report for '{component_name}'.\n\n"
            "While applying fixes:\n"
            "- Prioritize stability: Preserve public-facing component APIs to prevent downstream breaks.\n"
            "- Align closely: Ensure layout hierarchies and visual tokens precisely match the Figma MCP specification.\n"
            "- Maintain clean reuse: Do not bypass local primitives to make quick visual overrides.\n"
            "- Safety gate: Once files are modified, execute the workspace compilation, build, and linter commands. "
            "Confirm that the build succeeds with 0 errors before reporting completion."
        ),
        "dod": [
            "All correctness-impacting P1 findings modified and corrected in code",
            "API stability and design tokens preserved",
            "Local test, linter, and compilation checks run successfully with zero errors"
        ]
    },
    {
        "step_num": 7,
        "name": "Component Review",
        "agent": "component-reviewer",
        "agent_desc": "Evaluates accessibility, APIs, Storybook, and overall code quality",
        "prompt_template": (
            "Conduct a comprehensive, objective code review of the finished '{component_name}' component codebase.\n\n"
            "Evaluate across these dimensions:\n"
            "1. Accessibility (aria-* attributes, tab order, focus indicators, keyboard handlers, assistive tech compatibility)\n"
            "2. Design-System Alignment (proper imports of tokens, correct usage of CSS classes, strict primitive usage)\n"
            "3. API Ergonomics (prop names, simplicity, predictability, handling of ref forwarding)\n"
            "4. Code Quality (typescript typing rigor, CSS Module modularity, file separation)\n"
            "5. Storybook Depth (interactive Playground controls, thoroughness of states represented in Gallery)\n\n"
            "Categorize your findings as P1, P2, or P3. Assign an Alignment Score and assess the release readiness."
        ),
        "dod": [
            "A11y patterns and screen reader compatibility verified",
            "API ergonomics, type safety, and Storybook coverage reviewed",
            "Formal score and comprehensive code review report generated"
        ]
    },
    {
        "step_num": 8,
        "name": "Apply Reviewer Findings",
        "agent": "component-reviewer",
        "agent_desc": "Evaluates accessibility, APIs, Storybook, and overall code quality",
        "prompt_template": (
            "Apply all approved reviewer findings from the Component Reviewer report for '{component_name}'.\n\n"
            "Address all outstanding P1 issues and any approved P2 code quality or UX recommendations. "
            "Ensure that typescript typing, documentation, keyboard navigation, and file styles are updated accordingly.\n\n"
            "Safety check: Once modifications are complete, execute local workspace build, lint, and testing suites. "
            "Verify that everything compiles cleanly and 100% of unit tests pass with zero warnings or errors."
        ),
        "dod": [
            "All reviewer-identified P1 and approved P2 quality concerns resolved",
            "Full unit testing suite, type checks, and lint configurations passing",
            "Release readiness score validated"
        ]
    },
    {
        "step_num": 9,
        "name": "Component Release",
        "agent": "design-system-architect",
        "agent_desc": "Finalizes the component for deployment",
        "prompt_template": (
            "The '{component_name}' component is fully implemented, verified, and reviewed. "
            "Summarize the completed deliverables to prepare for final release packaging.\n\n"
            "Compile the final documentation including:\n"
            "- Figma Match Percentage and final design audit summaries\n"
            "- Storybook layout paths and accessibility standards verified\n"
            "- Primitives reused and tokens utilized\n"
            "- Public API signatures and usage instructions\n\n"
            "Generate the release notes and update the workspace index configuration files so the component is ready for consumers."
        ),
        "dod": [
            "Zero open P1 findings remaining in code or structure",
            "Storybook Playground and Gallery stories validated in production build",
            "Figma validation and accessibility compliance certified",
            "Complete release notes written and component registered in export index files"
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

# Apply global CSS to enable text-wrapping in streamlit's code rendering blocks
# This forces long strings to wrap naturally instead of creating a horizontal scrollbar.
st.markdown("""
<style>
    div[data-testid="stMarkdownContainer"] pre, 
    div[data-testid="stCodeBlock"] pre, 
    code {
        white-space: pre-wrap !important;
        word-break: break-all !important;
    }
</style>
""", unsafe_allow_html=True)

# Application title & description
st.title("🎨 Design System Prompt Wizard")
st.caption("Step-by-step interactive workflow prompt generator for building consistent, Figma-validated Design System components.")

# Session state initialization
if "step" not in st.session_state:
    st.session_state.step = 1
if "notes" not in st.session_state:
    st.session_state.notes = {i: "" for i in range(1, 10)}
if "completed" not in st.session_state:
    st.session_state.completed = {i: [] for i in range(1, 10)}

# Sidebar parameters (Stripped down to clean, unbranded text inputs as requested)
st.sidebar.header("🔧 Component Parameters")
component_name = st.sidebar.text_input(
    "Component Name", 
    value="RadioGroup", 
    help="e.g., RadioGroup, Select, Combobox"
)
figma_url = st.sidebar.text_input(
    "Figma MCP URL", 
    value="mcp://figma/node/123:456", 
    help="The specific Figma MCP component/node address"
)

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

# Quick actions (Stripped of "Kiro" branding)
st.sidebar.subheader("💾 Export Work")
if st.sidebar.button("Export All Prompts as Markdown", use_container_width=True):
    markdown_output = f"# Design System Playbook Prompts - {component_name}\n"
    markdown_output += f"**Figma MCP URL:** `{figma_url}`\n\n"
    markdown_output += "---\n\n"
    for step in WORKFLOW_STEPS:
        prompt_text = step["prompt_template"].format(component_name=component_name, figma_url=figma_url)
        markdown_output += f"## Step {step['step_num']}: {step['name']}\n"
        markdown_output += f"**Assigned Agent:** `{step['agent']}`\n\n"
        markdown_output += "### Prompt\n"
        markdown_output += f"```text\n{prompt_text}\n```\n\n"
        markdown_output += "### Definition of Done Checklist\n"
        for item in step["dod"]:
            is_checked = "[x]" if item in st.session_state.completed[step["step_num"]] else "[ ]"
            markdown_output += f"- {is_checked} {item}\n"
        
        saved_note = st.session_state.notes[step["step_num"]]
        if saved_note:
            markdown_output += f"\n### Saved Response / Notes\n{saved_note}\n"
        markdown_output += "\n---\n\n"
    
    st.sidebar.download_button(
        label="📥 Download Markdown File",
        data=markdown_output,
        file_name=f"{component_name.lower()}_workflow_prompts.md",
        mime="text/markdown",
        use_container_width=True
    )

# Current step details
active_step = WORKFLOW_STEPS[st.session_state.step - 1]

# Dynamic agent emojis
agent_emojis = {
    "design-system-architect": "📐",
    "figma-validator": "🔍",
    "component-reviewer": "🛡️"
}
emoji = agent_emojis.get(active_step["agent"], "🤖")

# Beautiful, 100% theme-aware native container (supports light & dark mode perfectly, no hardcoded colors)
with st.container(border=True):
    st.markdown(f"### Step {active_step['step_num']} of 9: **{active_step['name']}**")
    st.markdown(f"{emoji} **Assigned Agent Role:** `{active_step['agent']}`")
    st.caption(active_step['agent_desc'])

# Generate Prompt text
customized_prompt = active_step["prompt_template"].format(
    component_name=component_name,
    figma_url=figma_url
)

# Render Prompt block with native theme-aware code renderer (automatic copy button!)
st.subheader("📋 Step Prompt")
st.markdown("Copy and paste this prompt directly into your AI agent:")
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
    st.write("Keep track of your Agent's output or write notes for this step:")
    user_notes = st.text_area(
        label="Notes",
        value=st.session_state.notes[st.session_state.step],
        placeholder="Paste critical decisions, component properties, or key review findings here...",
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
