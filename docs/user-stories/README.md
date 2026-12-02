# Bank OCR — User Stories

## Architecture Reference

The requirements are derived from the approved Bank OCR
architecture in `docs/architecture/`, primarily Chapter 5
(Building Block View).

## Story Domains

| Domain | ID Prefix | Architecture Reference |
|--------|-----------|------------------------|
| Input Processing | INPUT | Chapter 5, Section 5.3.1 |
| Digit Recognition | RECOGNITION | Chapter 5, Section 5.3.2 |
| Account Validation | VALIDATION | Chapter 5, Section 5.3.3 |
| Error Correction | CORRECTION | Chapter 5, Section 5.3.4 |
| Reporting | REPORTING | Chapter 5, Section 5.3.5 |


## Story Inventory and Pareto Prioritization

The stories are derived from the Bank OCR kata and
the approved architecture in `docs/architecture/`.

| Story ID | Title | Priority | Architecture | Bundle |
|---|---|---|---|---|
| RECOGNITION-STORY-001 | Recognize nine-digit account numbers | Core (20%) | Chapter 5.3.2 | `digit-recognition.md` |
| INPUT-STORY-001 | Read and parse ASCII account records | High (supporting) | Chapter 5.3.1 | `input-processing.md` |
| VALIDATION-STORY-001 | Validate account numbers using mod-11 | High (supporting) | Chapter 5.3.3 | `account-validation.md` |
| REPORTING-STORY-001 | Generate account validation reports | High (supporting) | Chapter 5.3.5 | `reporting.md` |
| CORRECTION-STORY-001 | Correct invalid and illegible accounts | High (supporting) | Chapter 5.3.4 | `correction.md` |

### Pareto Analysis

- Total original stories: 5
- Core stories: 1 (20%)
- Supporting stories: 4 (80%)
- Core story: RECOGNITION-STORY-001
- Core selection criteria: central user value, MVP relevance,
  and importance for downstream validation.
- All five stories are required for complete kata coverage.

## Progress Tracking

- Core story bundles completed: 1/1 (100%)
- Total story bundles completed: 5/5 (100%) — bundle documentation complete; implementation remains tracked separately
- Completed bundles: RECOGNITION-STORY-001 (manual), INPUT-STORY-001, VALIDATION-STORY-001, REPORTING-STORY-001, CORRECTION-STORY-001
- Remaining bundle documentation: none
- Current phase: Module 6 — requirements complete, implementation planning and TDD pending

## Module 6 Portability and Docker Requirements

- The final application must be reproducible on a clean clone using the official Python 3.12 Docker image; do not force CPU architecture.
- No hardcoded absolute paths, usernames, VM paths, host-specific configuration, OpenCode/Kiro/VirtualBox runtime dependency, or OS-specific assumptions.
- Dependencies must be declared in repository files (`pyproject.toml` and any required lock/requirements files).
- Docker must support: image build, pytest execution, and CLI application execution with example input and deterministic output.
- GitHub Actions must remain compatible with Docker-based test execution.
- Local Docker/GitHub Actions are development/test infrastructure, not production deployment units. No AWS, cloud services, databases, web servers, or unnecessary dependencies.
