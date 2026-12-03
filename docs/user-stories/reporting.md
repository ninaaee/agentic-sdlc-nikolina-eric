# Reporting — Story Bundle

## Original User Story

**ID**: REPORTING-STORY-001
**Title**: Generate account validation reports
**Domain**: Reporting
**Priority**: High (supporting)
**Parent Story**: N/A (original story)
**Architecture References**: Chapter 5.3.5 Report Generator; Chapter 5.4 Pipeline Coordination by the CLI; Chapter 6.1–6.4 Runtime Scenarios; Chapter 7.4 Deployment Interfaces; Chapter 8.2 Logging and Diagnostics; Chapter 2.3.3 Output Formatting and Status Reporting; Chapter 10.3 QG-1 Correctness

AS A bank operator
I WANT the system to emit one final result line per well-formed account record
SO THAT I can review valid, ambiguous, and illegible outcomes in the kata-defined format.

### SCENARIO 1: Report a valid or corrected account number

**Scenario ID**: REPORTING-STORY-001-S1
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.3.5 Report Generator; Chapter 2.3.3 K-16, K-17; Chapter 6.1 Scenario 1

**GIVEN**
* A final record result whose account number is valid or has been corrected to a single valid number `457508000`

**WHEN**
* The Report Generator formats the result

**THEN**
* The output is exactly `457508000`
* No status suffix is appended
* The result is emitted as one output line for that record

### SCENARIO 2: Report an ambiguous correction result

**Scenario ID**: REPORTING-STORY-001-S2
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.3.5 Report Generator; Chapter 2.3.3 K-20; Chapter 6.3 Scenario 3

**GIVEN**
* A final correction outcome for original account `888888888` with valid candidates `['888886888', '888888880', '888888988']` already sorted ascending

**WHEN**
* The Report Generator formats the result

**THEN**
* The output is exactly `888888888 AMB ['888886888', '888888880', '888888988']`
* The candidate list preserves ascending order and single-quoted bracketed format
* No candidate is omitted or re-sorted

### SCENARIO 3: Report an illegible or uncorrectable record

**Scenario ID**: REPORTING-STORY-001-S3
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.3.5 Report Generator; Chapter 2.3.3 K-19; Chapter 8.2 Logging and Diagnostics

**GIVEN**
* A final record result that remains illegible as `86110??36`

**WHEN**
* The Report Generator formats the result

**THEN**
* The output is exactly `86110??36 ILL`
* The `?` placeholders are preserved in their original positions
* No `ERR` status suffix appears in final output

## Frontend Sub-Stories

Not applicable for the approved Bank OCR CLI. Reporting is delivered through plain-text stdout and optional file output, not a GUI, web application, or browser-facing component (Chapter 5.2 Container View; Chapter 7.4 Deployment Interfaces; Chapter 12 Glossary). No FE story ID is created.

## Backend Sub-Stories

### REPORTING-BE-001.1 — Format kata-defined result lines

**ID**: REPORTING-BE-001.1
**Parent Story**: REPORTING-STORY-001
**Architecture References**: Chapter 5.3.5 Report Generator; Chapter 2.3.3 K-16…K-20; Chapter 10.3 QG-1

AS A developer
I WANT a pure formatter that converts final record outcomes to exact kata result lines
SO THAT stdout/file output matches the specification without changing domain decisions.

### SCENARIO 1: Format a valid number without suffix

**Scenario ID**: REPORTING-BE-001.1-S1
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.3.5; Chapter 2.3.3 K-17; Chapter 10.3 QG-1

**GIVEN**
* A final valid account result `457508000`

**WHEN**
* The formatter is called

**THEN**
* It returns exactly `457508000`
* The returned value contains no `ERR`, `ILL`, or `AMB` suffix

### SCENARIO 2: Format AMB with sorted candidates

**Scenario ID**: REPORTING-BE-001.1-S2
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.3.5; Chapter 2.3.3 K-20; Chapter 6.3

**GIVEN**
* An AMB outcome for `888888888` with candidates `['888886888', '888888880', '888888988']`

**WHEN**
* The formatter is called

**THEN**
* It returns exactly `888888888 AMB ['888886888', '888888880', '888888988']`
* The formatter does not alter candidate ordering

### SCENARIO 3: Format ILL while preserving placeholders

**Scenario ID**: REPORTING-BE-001.1-S3
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.3.5; Chapter 2.3.3 K-19

**GIVEN**
* A final illegible result `86110??36`

**WHEN**
* The formatter is called

**THEN**
* It returns exactly `86110??36 ILL`
* Both `?` characters remain at their original positions

### REPORTING-BE-001.2 — Keep result and diagnostic streams separate

**ID**: REPORTING-BE-001.2
**Parent Story**: REPORTING-STORY-001
**Architecture References**: Chapter 5.4 Pipeline Coordination by the CLI; Chapter 6.4 Scenario 4; Chapter 7.4 Deployment Interfaces; Chapter 8.2 Logging and Diagnostics; Chapter 10.3 QG-7

AS A developer
I WANT the CLI to emit result lines on stdout and structural input-format diagnostics on stderr
SO THAT operators and tests can distinguish kata outcomes from malformed-input handling.

### SCENARIO 1: Write result lines to stdout only

**Scenario ID**: REPORTING-BE-001.2-S1
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.4; Chapter 7.4; Chapter 8.2

**GIVEN**
* A well-formed input file producing final result lines

**WHEN**
* The CLI run completes

**THEN**
* Each result line appears on stdout
* No result line is written to stderr
* Result lines contain only kata-defined final formats

### SCENARIO 2: Write structural input-format diagnostics to stderr

**Scenario ID**: REPORTING-BE-001.2-S2
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 6.4; Chapter 7.4; Chapter 8.2; Chapter 10.3 QG-7

**GIVEN**
* An input file containing one malformed entry and one well-formed valid entry

**WHEN**
* The CLI run completes

**THEN**
* The malformed entry produces an input-format diagnostic on stderr
* The malformed entry produces no stdout result line and no `ILL`/`ERR`/`AMB` suffix
* The well-formed entry still produces its expected stdout result line

## Infrastructure Sub-Stories

### REPORTING-INFRA-001.1 — Portable Docker CLI reporting execution

**ID**: REPORTING-INFRA-001.1
**Parent Story**: REPORTING-STORY-001
**Infrastructure Category**: Deployment
**Architecture References**: Chapter 7.1 Deployment Environment; Chapter 7.3 Deployable Unit and Startup; Chapter 7.4 Deployment Interfaces; Chapter 8.4 Testing; Chapter 9 ADR-001; Chapter 10.3 QG-1, QG-4, QG-5

AS A developer
I WANT to run the Bank OCR CLI in Docker against repository-relative example input
SO THAT reporting output is reproducible on a clean clone outside the developer VM.

### SCENARIO 1: Build and run CLI reporting in Docker

**Scenario ID**: REPORTING-INFRA-001.1-S1
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 7.1; Chapter 7.3; Chapter 7.4; Chapter 10.3 QG-4, QG-5

**GIVEN**
* A clean repository clone with Dockerfile and repository-declared dependencies
* A repository-relative example input file `examples/use-case1.txt` with known expected final result lines
* No hardcoded absolute path, username, VM path, host-specific configuration, or forced CPU architecture

**WHEN**
* `docker build -t bank-ocr-tests .` is run from the repository root
* `docker run --rm bank-ocr-tests python -m bank_ocr.cli examples/use-case1.txt` runs the application against the example input

**THEN**
* Both commands exit 0
* stdout contains exactly the four expected result lines in input order: `457508000`, `123456789`, `888888888 AMB ['888886888', '888888880', '888888988']`, and `1234?6789 ILL`
* stderr is empty, so no diagnostic text is mixed into stdout
* Repeating the run with identical input produces identical stdout

### REPORTING-INFRA-001.2 — Plain-text report outputs and read-only inputs

**ID**: REPORTING-INFRA-001.2
**Parent Story**: REPORTING-STORY-001
**Infrastructure Category**: Data storage
**Architecture References**: Chapter 7.4 Deployment Interfaces; Chapter 8.3 Data Representation and Validation; Chapter 8.5 Security; Chapter 2.1 TC-4, TC-5

AS A developer
I WANT report generation to use plain-text files/stdout and in-memory values only
SO THAT Docker runs remain portable and do not introduce persistent storage.

### SCENARIO 1: Input remains read-only and output is plain text

**Scenario ID**: REPORTING-INFRA-001.2-S1
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 7.4; Chapter 8.3; Chapter 8.5; Chapter 2.1 TC-4, TC-5

**GIVEN**
* A repository-relative input file used by a Docker CLI run
* Output written to stdout, optionally redirected by the shell to a repository-relative or temporary file

**WHEN**
* The CLI run completes

**THEN**
* The input file bytes are unchanged
* The output contains only plain-text final result lines
* No database, ORM, cache, or persistent application store is created

### REPORTING-INFRA-001.3 — CLI invocation and in-process pipeline flow

**ID**: REPORTING-INFRA-001.3
**Parent Story**: REPORTING-STORY-001
**Infrastructure Category**: Events
**Architecture References**: Chapter 5.4 Pipeline Coordination by the CLI; Chapter 6.1–6.4 Runtime Scenarios; Chapter 6.5 Cross-scenario runtime conventions; Chapter 10.3 QG-6

AS A developer
I WANT reporting to be triggered by normal CLI invocation through the existing in-process pipeline
SO THAT end-to-end behavior is testable without brokers or asynchronous infrastructure.

### SCENARIO 1: CLI invocation triggers end-to-end reporting

**Scenario ID**: REPORTING-INFRA-001.3-S1
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 5.4; Chapter 6.1–6.4; Chapter 6.5

**GIVEN**
* A Docker image containing the Bank OCR CLI and repository-relative example input

**WHEN**
* `docker run --rm bank-ocr-tests python -m bank_ocr.cli examples/use-case1.txt` is invoked once

**THEN**
* The run completes as a single in-process CLI execution
* Final report lines are produced for all four well-formed records in `examples/use-case1.txt`, including the `AMB` and `ILL` lines
* No message broker, queue, webhook, or asynchronous worker is required

### REPORTING-INFRA-001.4 — Observable stdout/stderr and test results

**ID**: REPORTING-INFRA-001.4
**Parent Story**: REPORTING-STORY-001
**Infrastructure Category**: Monitoring
**Architecture References**: Chapter 8.2 Logging and Diagnostics; Chapter 7.4 Deployment Interfaces; Chapter 8.4 Testing; Chapter 10.3 QG-2, QG-7

AS A developer
I WANT reporting and diagnostics to be observable through stdout, stderr, and pytest results
SO THAT correctness and portability are verifiable without a logging framework.

### SCENARIO 1: Separate streams are observable in Docker

**Scenario ID**: REPORTING-INFRA-001.4-S1
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 8.2; Chapter 7.4; Chapter 10.3 QG-7

**GIVEN**
* A Docker CLI run where input produces at least one result line and one structural input-format diagnostic

**WHEN**
* stdout and stderr are captured separately

**THEN**
* Result lines appear only on stdout
* Input-format diagnostics appear only on stderr
* No logging framework, telemetry service, audit store, or health endpoint is used

### SCENARIO 2: Reporting tests are observable in Docker pytest runs

**Scenario ID**: REPORTING-INFRA-001.4-S2
**Parent Story**: REPORTING-STORY-001
**Architecture Reference**: Chapter 8.4; Chapter 10.3 QG-2

**GIVEN**
* The shared Docker test image and reporting test module

**WHEN**
* `docker run --rm bank-ocr-tests python -m pytest tests -v --tb=short` is executed

**THEN**
* Pytest exits 0 when reporting tests pass
* The output includes visible PASS/FAIL results for reporting tests
* No external monitoring system is required

## Traceability Summary

| Item ID | Parent Story | Architecture Reference | Verifiable Expected Result |
|---------|--------------|------------------------|----------------------------|
| REPORTING-STORY-001-S1 | REPORTING-STORY-001 | Chapter 5.3.5; Chapter 2.3.3 K-16, K-17 | Valid/corrected result emits exact number with no suffix |
| REPORTING-STORY-001-S2 | REPORTING-STORY-001 | Chapter 5.3.5; Chapter 2.3.3 K-20; Chapter 6.3 | AMB emits exact sorted single-quoted candidate list |
| REPORTING-STORY-001-S3 | REPORTING-STORY-001 | Chapter 5.3.5; Chapter 2.3.3 K-19; Chapter 8.2 | ILL emits exact value preserving `?` and no `ERR` suffix |
| REPORTING-BE-001.1-S1 | REPORTING-STORY-001 | Chapter 5.3.5; Chapter 2.3.3 K-17 | Formatter returns exact valid number |
| REPORTING-BE-001.1-S2 | REPORTING-STORY-001 | Chapter 5.3.5; Chapter 2.3.3 K-20 | Formatter returns exact AMB line without re-sorting |
| REPORTING-BE-001.1-S3 | REPORTING-STORY-001 | Chapter 5.3.5; Chapter 2.3.3 K-19 | Formatter returns exact ILL line preserving placeholders |
| REPORTING-BE-001.2-S1 | REPORTING-STORY-001 | Chapter 5.4; Chapter 7.4; Chapter 8.2 | Result lines appear only on stdout |
| REPORTING-BE-001.2-S2 | REPORTING-STORY-001 | Chapter 6.4; Chapter 7.4; Chapter 8.2; Chapter 10.3 QG-7 | Diagnostics go to stderr; malformed entry yields no result line; valid entry still reported |
| REPORTING-INFRA-001.1-S1 | REPORTING-STORY-001 | Chapter 7.1; Chapter 7.3; Chapter 7.4; Chapter 10.3 QG-4, QG-5 | Docker build and CLI run produce deterministic expected stdout from clean clone |
| REPORTING-INFRA-001.2-S1 | REPORTING-STORY-001 | Chapter 7.4; Chapter 8.3; Chapter 8.5; Chapter 2.1 TC-4, TC-5 | Input unchanged; plain-text output only; no persistent store |
| REPORTING-INFRA-001.3-S1 | REPORTING-STORY-001 | Chapter 5.4; Chapter 6.1–6.4; Chapter 6.5 | Single in-process CLI invocation produces final report lines with no broker |
| REPORTING-INFRA-001.4-S1 | REPORTING-STORY-001 | Chapter 8.2; Chapter 7.4; Chapter 10.3 QG-7 | Captured stdout/stderr show separated result and diagnostic streams |
| REPORTING-INFRA-001.4-S2 | REPORTING-STORY-001 | Chapter 8.4; Chapter 10.3 QG-2 | Docker pytest run reports visible PASS/FAIL with exit 0 on success |

## Scope

This bundle covers final result-line formatting, stdout/stderr separation, and portable Docker CLI/report verification. Input parsing belongs to `INPUT-STORY-001`; glyph recognition belongs to `RECOGNITION-STORY-001`; checksum/classification belongs to `VALIDATION-STORY-001`; candidate generation and ambiguity resolution belong to `CORRECTION-STORY-001`. No GUI, web service, database, broker, cloud deployment, or logging framework is introduced.
