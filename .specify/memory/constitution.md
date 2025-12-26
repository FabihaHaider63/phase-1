<!-- SYNC IMPACT REPORT
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections (new constitution)
Removed sections: N/A
Templates requiring updates:
- ✅ .specify/templates/plan-template.md - updated
- ✅ .specify/templates/spec-template.md - updated
- ✅ .specify/templates/tasks-template.md - updated
- ⚠ .qwen/commands/*.toml - pending manual review
- ⚠ README.md - pending manual review
Follow-up TODOs:
- TODO(RATIFICATION_DATE): Set actual ratification date
-->

# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All features must be spec-driven: Specifications written → User approved → Implementation begins; Every change must have an associated specification document that outlines requirements, acceptance criteria, and test cases before any code is written.

### II. Clean Code Architecture
Maintain separation of concerns: Business logic separate from UI/console interface; Follow SOLID principles; Code must be modular, testable, and maintainable; Prefer composition over inheritance.

### III. Test-First Approach (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced; All features must have corresponding unit tests before implementation is considered complete.

### IV. Memory-Only Storage (Phase I)
Tasks stored in memory only (no database required in Phase I); Focus on core functionality first before persistence concerns; Future phases may introduce file-based or database storage.

### V. Python Best Practices
Follow PEP 8 style guidelines; Use type hints for all function signatures; Implement proper error handling and logging; Use virtual environments and dependency management with UV.

### VI. Console User Experience
Simple, intuitive command-line interface; Clear feedback for all user actions; Consistent command patterns; User-friendly error messages and help documentation.

## Technology Stack Requirements

Python 3.13+ with strict version adherence; UV for package management; Standard library for core functionality where possible; Third-party dependencies only when absolutely necessary; Windows compatibility required (with WSL 2 Ubuntu 22.04 support for development).

## Development Workflow

All code changes require peer review; Automated testing must pass before merging; Follow GitFlow branching model; Feature branches must be linked to specification documents; Maintain a clean commit history with descriptive messages.

## Governance

This constitution supersedes all other development practices; Amendments require documentation in Architecture Decision Records (ADRs); All PRs/reviews must verify compliance with these principles; Code that doesn't meet these standards will not be merged.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE) | **Last Amended**: 2025-12-25