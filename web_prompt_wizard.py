import streamlit as st
import json

# Define the Golden Workflow steps with metadata
WORKFLOW_STEPS = [
    {
        "step_num": 1,
        "name": "Component Analysis",
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Using the attached {component_name} Figma MCP component ({figma_url}): "
            "Create a complete analysis report. Include hierarchy, variants, states, "
            "accessibility, layer structure, design tokens, Storybook implications, sizing, "
            "naming conventions and design-system recommendations. Do not generate code."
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
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Using the analysis report for {component_name}: propose React architecture. "
            "Identify public components, internal primitives, accessibility requirements, "
            "Storybook structure, prop model, state model and reuse opportunities. Do not generate code."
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
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Review existing primitives before creating new ones for {component_name}. "
            "Evaluate reuse of SpriteIcon, FieldLabel, FieldLabelRow, SupportingText, InputField, "
            "ButtonBase and ButtonIcon. Explain why any new primitive is required. Do not generate code."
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
        "agent": "design-system-architect",
        "agent_desc": "Handles analysis, architecture, and reuse audits",
        "prompt_template": (
            "Using the approved Figma analysis, architecture proposal and reuse audit for {component_name}: "
            "Generate implementation. React, TypeScript, CSS Modules, Storybook CSF3. Reuse primitives. "
            "Use design tokens only. Generate component, types, styles, stories, Playground and Gallery. "
            "Prefer consistency over innovation."
        ),
        "dod": [
            "React + TypeScript + CSS Modules code generated",
            "Storybook CSF3 file with Playground and Gallery stories ready",
            "Component strictly utilizes design tokens and reused primitives"
        ]
    },
    {
        "step_num": 5,
        "name": "Figma Validation",
        "agent": "figma-validator",
        "agent_desc": "Validates the implementation against the Figma MCP reference",
        "prompt_template": (
            "Validate this {component_name} component against Figma MCP ({figma_url}). "
            "Review hierarchy, variants, states, tokens, accessibility, Storybook coverage and primitive reuse. "
            "Categorize findings as P1 correctness, P2 maintainability and P3 documentation. "
            "Do not regenerate code. Return Executive Summary, Findings and Match Percentage."
        ),
        "dod": [
            "Figma validation scan executed",
            "Validation issues classified as P1 (correctness), P2 (maintainability), or P3 (documentation)",
            "Executive summary and match percentage reported"
        ]
    },
    {
        "step_num": 6,
        "name": "Apply P1 Fixes",
        "agent": "figma-validator",
        "agent_desc": "Validates the implementation against the Figma MCP reference",
        "prompt_template": (
            "Apply all P1 findings from the Figma Validation report for {component_name}. "
            "Preserve public APIs where possible. Minimize breaking changes. Align implementation with Figma. "
            "Reuse primitives. Provide summary of changes, files modified, API impacts and remaining gaps."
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
        "agent": "component-reviewer",
        "agent_desc": "Evaluates accessibility, APIs, Storybook, and overall code quality",
        "prompt_template": (
            "Review the completed {component_name} component implementation. "
            "Evaluate accessibility, design-system consistency, primitive reuse, Storybook quality, API design "
            "and code quality. Categorize findings into P1, P2 and P3. Return Executive Summary, Strengths, "
            "Findings, Alignment Score and Release Readiness."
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
        "agent": "component-reviewer",
        "agent_desc": "Evaluates accessibility, APIs, Storybook, and overall code quality",
        "prompt_template": (
            "Apply all approved findings from the Component Reviewer report for {component_name}. "
            "Fix all P1 findings and approved P2 findings. Preserve APIs, maintain accessibility, "
            "maintain Storybook standards and reuse primitives. Return findings resolved, files modified, "
            "API changes and release readiness."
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
        "agent": "design-system-architect",
        "agent_desc": "Finalizes the component for deployment",
        "prompt_template": (
            "The {component_name} component is ready for final packaging. Summarize the completed deliverables: "
            "Figma validation results, Accessibility standards met, Storybook stories included (Playground and Gallery), "
            "Primitives reused, and design tokens applied. Package the release notes and close out the build."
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
    page_title="UX Prompt Wizard",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styles to look extremely slick
st.markdown("""
<style>
    .agent-badge {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 4px;
        font-weight: bold;
        font-size: 0.85em;
        margin-bottom: 10px;
    }
    .badge-architect {
        background-color: #E3F2FD;
        color: #0D47A1;
        border: 1px solid #90CAF9;
    }
    .badge-validator {
        background-color: #FFF3E0;
        color: #E65100;
        border: 1px solid #FFCC80;
    }
    .badge-reviewer {
        background-color: #E8F5E9;
        color: #1B5E20;
        border: 1px solid #A5D6A7;
    }
    .header-box {
        padding: 15px;
        background-color: #f8f9fa;
        border-left: 5px solid #6c757d;
        margin-bottom: 20px;
        border-radius: 4px;
    }
</style>
""", unsafe_allow_html=True)

# Application title & sidebar
st.title("🎨 Kiro UX Prompt Wizard")
st.caption("Step-by-step interactive workflow prompt generator for building consistent, Figma-validated Design System components.")

# Session state initialization
if "step" not in st.session_state:
    st.session_state.step = 1
if "notes" not in st.session_state:
    st.session_state.notes = {i: "" for i in range(1, 10)}
if "completed" not in st.session_state:
    st.session_state.completed = {i: [] for i in range(1, 10)}

# Sidebar parameters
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

# Quick actions
st.sidebar.subheader("💾 Export Work")
if st.sidebar.button("Export All Prompts as Markdown", use_container_width=True):
    markdown_output = f"# Kiro UX Playbook Prompts - {component_name}\n"
    markdown_output += f"**Figma MCP URL:** `{figma_url}`\n\n"
    markdown_output += "---\n\n"
    for step in WORKFLOW_STEPS:
        prompt_text = step["prompt_template"].format(component_name=component_name, figma_url=figma_url)
        markdown_output += f"## Step {step['step_num']}: {step['name']}\n"
        markdown_output += f"**Kiro Agent:** `{step['agent']}`\n\n"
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
        file_name=f"{component_name.lower()}_golden_workflow.md",
        mime="text/markdown",
        use_container_width=True
    )

# Current step details
active_step = WORKFLOW_STEPS[st.session_state.step - 1]

# Dynamic Badge Class based on Kiro Agent
badge_class = "badge-architect"
if active_step["agent"] == "figma-validator":
    badge_class = "badge-validator"
elif active_step["agent"] == "component-reviewer":
    badge_class = "badge-reviewer"

st.markdown(f"""
<div class="header-box">
    <h3>Step {active_step['step_num']} of 9: {active_step['name']}</h3>
    <span class="agent-badge {badge_class}">🤖 Assigned Agent: {active_step['agent']}</span>
    <p style="margin: 5px 0 0 0; color: #555; font-size: 0.9em;"><em>{active_step['agent_desc']}</em></p>
</div>
""", unsafe_allow_html=True)

# Generate Prompt text
customized_prompt = active_step["prompt_template"].format(
    component_name=component_name,
    figma_url=figma_url
)

# Render Prompt block with copy utility
st.subheader("📋 Step Prompt")
st.text_area(
    label="Copy and paste this prompt directly into your agent:",
    value=customized_prompt,
    height=120,
    key=f"prompt_text_{st.session_state.step}",
    disabled=True
)

st.markdown("💡 *Hover over the text area box above and click the copy icon on the top right to instantly copy this prompt!*")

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
