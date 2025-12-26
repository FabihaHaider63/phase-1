---
id: 1
title: Create Todo Console App Constitution
stage: constitution
date: 2025-12-25
surface: agent
model: GPT-4
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["constitution", "todo-app", "spec-kit-plus"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - none
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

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


/sp.constitution
Phase I – Todo In-Memory Python Console App Constitution
🏆 Objective

Build a command-line todo application that stores tasks in memory using Spec-Kit Plus.
Focus on Basic Level features only: Add, Delete, Update, View, Mark Complete.
Follow clean code principles and proper Python project structure.

📌 Scope

Tasks stored in memory only (no database required in Phase I).

All features must be spec-driven.

Optional: Minimal agents/skills can be added for internal logic reuse, but not required.

✅ Basic Features (Mandatory)

Add Task – create new task with title and description

View Task List – display all tasks with status indicators

Update Task – edit task title or description

Delete Task – remove task by ID

Mark Complete/Incomplete – toggle task status

⚙ Technology Stack

Python 3.13+

UV

Spec-Kit Plus

📂 Deliverables

GitHub repository containing:

Constitution.md (this file)

specs-history/ folder with all specification files

src/ folder with Python source code

README.md with setup instructions

Working console application demonstrating:

Adding tasks with title and description

Listing all tasks with status indicators

Updating task details

Deleting tasks by ID

Marking tasks as complete/incomplete

🖥 Windows Users Note

Install WSL 2 and Ubuntu 22.04 for Python development

## Response snapshot

I've successfully created the project constitution for the Todo In-Memory Python Console App. Here's my final summary:

1. **New Version and Bump Rationale**: The constitution has been created with version 1.0.0, representing the initial version for this project. This is a major milestone as it establishes the foundational principles for the entire project.

2. **Files Updated**: 
   - `.specify/memory/constitution.md` - The main constitution file has been created with all required principles
   - `.specify/templates/plan-template.md` - Updated to include constitution check section
   - `.specify/templates/spec-template.md` - Updated to include constitution alignment section
   - `.specify/templates/tasks-template.md` - Updated to include constitution alignment section

3. **Files Flagged for Manual Follow-up**:
   - `.qwen/commands/*.toml` - These command files may need to be reviewed to ensure they align with the new constitution
   - `README.md` - This file needs to be created to provide setup instructions as specified in the deliverables

4. **Suggested Commit Message**: `docs: create constitution for Todo In-Memory Python Console App v1.0.0`

The constitution establishes six core principles for the project: Spec-Driven Development, Clean Code Architecture, Test-First Approach, Memory-Only Storage for Phase I, Python Best Practices, and Console User Experience. It also includes sections on technology stack requirements, development workflow, and governance that align with the project requirements.

## Outcome

- ✅ Impact: Created initial project constitution with 6 core principles
- 🧪 Tests: No tests required for this task
- 📁 Files: 4 files updated to align with new constitution
- 🔁 Next prompts: Create spec for basic todo features
- 🧠 Reflection: Constitution provides strong foundation for spec-driven development

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create feature specification based on constitution