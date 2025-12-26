---
id: 1
title: Create Todo Console App Plan
stage: plan
date: 2025-12-25
surface: agent
model: GPT-4
feature: todo-console-app
branch: 001-todo-console-app
user: user
command: /sp.plan
labels: ["plan", "todo-app", "spec-kit-plus"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-console-app/plan.md
 - specs/001-todo-console-app/research.md
 - specs/001-todo-console-app/data-model.md
 - specs/001-todo-console-app/quickstart.md
 - specs/001-todo-console-app/contracts/cli-contract.md
tests:
 - none
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.plan
# Phase I – Todo In-Memory Python Console App Plan

## 🎯 Goal
Create a command-line todo app with 5 basic features using Spec-Driven Development.

---

## Step 1 – Setup Project
1. Create GitHub repo
2. Add folders:
   - /src → for Python code
   - specs-history/ → for all feature specs
   - Constitution.md, README.md
3. Ensure Python 3.13+ is installed (use WSL 2 on Windows)
4. Install UV, Spec-Kit Plus

---

## Step 2 – Define Features
Use /sp.specify for:
- Add Task
- View Task List
- Update Task
- Delete Task
- Mark Complete/Incomplete

---

## Step 3 – Feature Implementation
1. Implement each feature according to spec
2. Refine spec if output incorrect
3. Ensure all features work correctly
4. Organize code in /src folder

---

## Step 4 – Testing
1. Run console app
2. Test all 5 features:
   - Add task
   - View tasks
   - Update task
   - Delete task
   - Mark complete/incomplete
3. Check memory storage works correctly
4. Fix minor spec issues if needed

---

## Step 5 – Documentation
1. Update README.md with setup and run instructions
2. Save all specs in specs-history/ for version tracking

---

## ✅ Rules / Notes
- No manual coding allowed
- Optional: internal agents/skills for logic reuse
- Clean Python project structure mandatory
- Phase I focuses on **basic in-memory functionality only**

## Response snapshot

I've successfully completed the implementation planning for the Todo In-Memory Python Console App. The following artifacts have been created:

1. Implementation Plan (plan.md) - Contains technical context, constitution check, and project structure
2. Research Document (research.md) - Contains decisions on CLI framework, data structures, testing, etc.
3. Data Model (data-model.md) - Defines the Task entity and in-memory storage operations
4. Quickstart Guide (quickstart.md) - Provides setup and usage instructions
5. API Contract (contracts/cli-contract.md) - Defines the CLI interface and error handling
6. Agent context updated - The QWEN.md file has been updated with project-specific context

The plan is compliant with the project constitution and all gates have passed. The next step is to break this plan into specific implementation tasks using /sp.tasks.

## Outcome

- ✅ Impact: Comprehensive planning completed with 5 artifacts generated
- 🧪 Tests: No tests required for this planning phase
- 📁 Files: 5 files created (plan.md, research.md, data-model.md, quickstart.md, contracts/cli-contract.md)
- 🔁 Next prompts: Ready for task creation with /sp.tasks
- 🧠 Reflection: Plan follows constitution and provides clear implementation path

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create implementation tasks from this plan