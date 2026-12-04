# Correction — Story Bundle

## Original User Story

**ID**: CORRECTION-STORY-001
**Title**: Correct invalid and illegible accounts
**Domain**: Correction
**Priority**: High (supporting)
**Parent Story**: N/A (original story)
**Architecture References**: Chapter 5.3.4 Error Corrector; Chapter 5.3.2 Digit Recognizer; Chapter 5.3.3 Account Validator; Chapter 6.2–6.3 Runtime Scenarios; Chapter 2.3.4 Single-Segment Error Correction and Ambiguity; Chapter 8.3 Data Representation and Validation; Chapter 10.3 QG-1, QG-5

AS A bank operator
I WANT the system to attempt single-segment corrections for invalid or illegible account numbers
SO THAT recoverable records become valid and ambiguous or unrecoverable records are reported clearly.

### SCENARIO 1: Correct an illegible account to a single valid number

**Scenario ID**: CORRECTION-STORY-001-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 5.3.4 Error Corrector; Chapter 2.3.4 K-10, K-11; Chapter 6.2 Scenario 2

**GIVEN**
* A recognized account string `?23456789` with one illegible digit
* Exactly one single-segment glyph change produces a valid checksum account number

**WHEN**
* The Error Corrector attempts correction

**THEN**
* The final result is the corrected nine-digit account number
* No `ILL`, `ERR`, or `AMB` status is returned for that corrected result
* The correction changes exactly one segment in one glyph

### SCENARIO 2: Report multiple valid corrections as AMB

**Scenario ID**: CORRECTION-STORY-001-S2
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 5.3.4 Error Corrector; Chapter 2.3.4 K-13–K-15; Chapter 6.3 Scenario 3; Chapter 10.3 QG-5

**GIVEN**
* A recognized account string `888888888` initially classified `ERR`
* More than one single-segment change yields a valid mod-11 account number

**WHEN**
* The Error Corrector attempts correction

**THEN**
* The final outcome is `AMB`
* The candidate list includes all valid candidates
* Candidates are sorted in ascending order before returning/reporting

### SCENARIO 3: Leave an uncorrectable record as ILL

**Scenario ID**: CORRECTION-STORY-001-S3
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 5.3.4 Error Corrector; Chapter 2.3.4 K-12; Chapter 6.2 Scenario 2

**GIVEN**
* A record initially classified `ILL`, or a record initially classified `ERR`, and no single-segment glyph change produces a valid mod-11 account number

**WHEN**
* The Error Corrector attempts correction

**THEN**
* The final outcome is `ILL`
* An initially `ILL` record preserves its original `?` placeholders in unchanged positions
* An initially `ERR` record preserves all nine readable digits in the final `ILL` result
* No final `ERR` status is emitted, and no guessed digit is returned

## Frontend Sub-Stories

Not applicable for the approved Bank OCR CLI. Correction is an internal in-process business module; it has no GUI, web application, or browser-facing component (Chapter 5.2 Container View; Chapter 7.4 Deployment Interfaces; Chapter 12 Glossary). No FE story ID is created.

## Backend Sub-Stories

### CORRECTION-BE-001.1 — Enumerate single-segment glyph candidates

**ID**: CORRECTION-BE-001.1
**Parent Story**: CORRECTION-STORY-001
**Architecture References**: Chapter 5.3.4 Error Corrector; Chapter 2.3.4 K-10; Chapter 8.3 Data Representation and Validation

AS A developer
I WANT to generate candidate glyphs by adding or removing exactly one `|` or `_` segment
SO THAT correction explores only the kata-permitted changes.

### SCENARIO 1: A candidate differs by exactly one segment

**Scenario ID**: CORRECTION-BE-001.1-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 5.3.4; Chapter 2.3.4 K-10

**GIVEN**
* A 3×3 glyph candidate generator and one original glyph

**WHEN**
* Candidate glyphs are generated

**THEN**
* Every candidate differs from the original by exactly one added or removed `|` or `_`
* Candidates that differ by more than one segment are not produced
* The original glyph is not treated as a correction candidate

### CORRECTION-BE-001.2 — Re-recognize and validate correction candidates

**ID**: CORRECTION-BE-001.2
**Parent Story**: CORRECTION-STORY-001
**Architecture References**: Chapter 5.3.4 Error Corrector; Chapter 5.3.2 Digit Recognizer; Chapter 5.3.3 Account Validator; Chapter 6.2–6.3; Chapter 10.3 QG-1

AS A developer
I WANT each candidate account number to be re-recognized and checksum-validated
SO THAT only real, valid account numbers are accepted as corrections.

### SCENARIO 1: Accept only checksum-valid candidates

**Scenario ID**: CORRECTION-BE-001.2-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 5.3.4; Chapter 5.3.2; Chapter 5.3.3; Chapter 10.3 QG-1

**GIVEN**
* A set of single-segment candidate glyph changes for an `ERR` or `ILL` record

**WHEN**
* The Error Corrector evaluates candidates

**THEN**
* Each changed glyph is re-recognized through the Digit Recognizer
* Each resulting account number is validated through the Account Validator
* Only candidates that produce a valid mod-11 account number are retained

### CORRECTION-BE-001.3 — Resolve correction outcome deterministically

**ID**: CORRECTION-BE-001.3
**Parent Story**: CORRECTION-STORY-001
**Architecture References**: Chapter 5.3.4 Error Corrector; Chapter 2.3.4 K-11–K-15; Chapter 6.3 Scenario 3; Chapter 10.3 QG-5

AS A developer
I WANT correction outcomes to follow the kata's single/ambiguous/none rules
SO THAT final results are deterministic and spec-compliant.

### SCENARIO 1: Exactly one valid candidate yields the corrected number

**Scenario ID**: CORRECTION-BE-001.3-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 2.3.4 K-11; Chapter 5.3.4

**GIVEN**
* Exactly one valid correction candidate exists for an initially `ILL` or `ERR` record

**WHEN**
* The Error Corrector resolves the outcome

**THEN**
* It returns the corrected nine-digit account number
* It does not return `AMB` or `ILL`

### SCENARIO 2: Multiple valid candidates yield sorted AMB

**Scenario ID**: CORRECTION-BE-001.3-S2
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 2.3.4 K-13–K-15; Chapter 6.3; Chapter 10.3 QG-5

**GIVEN**
* Multiple valid correction candidates exist

**WHEN**
* The Error Corrector resolves the outcome

**THEN**
* It returns an `AMB` outcome containing every valid candidate
* The candidate list is sorted in ascending order
* Running the same correction twice yields identical candidate ordering

### SCENARIO 3: No valid candidates yields ILL

**Scenario ID**: CORRECTION-BE-001.3-S3
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 2.3.4 K-12; Chapter 5.3.4

**GIVEN**
* No valid correction candidate exists for a record initially classified `ILL` or `ERR`

**WHEN**
* The Error Corrector resolves the outcome

**THEN**
* It returns final outcome `ILL`
* An initially `ILL` record preserves its original `?` placeholders in unchanged positions; an initially `ERR` record preserves all nine readable digits
* No final `ERR` status is emitted, and it does not invent or guess a digit

## Infrastructure Sub-Stories

### CORRECTION-INFRA-001.1 — Portable Docker verification of correction behavior

**ID**: CORRECTION-INFRA-001.1
**Parent Story**: CORRECTION-STORY-001
**Infrastructure Category**: Deployment
**Architecture References**: Chapter 7.1 Deployment Environment; Chapter 7.5 Runtime and Development Dependencies; Chapter 8.4 Testing; Chapter 9 ADR-001; Chapter 10.3 QG-1, QG-4, QG-5

AS A developer
I WANT correction tests and example CLI runs to execute in the portable Docker image
SO THAT correction behavior is reproducible on a clean clone.

### SCENARIO 1: Run correction tests in Docker

**Scenario ID**: CORRECTION-INFRA-001.1-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 7.1; Chapter 7.5; Chapter 8.4; Chapter 10.3 QG-1, QG-4

**GIVEN**
* A clean repository clone with Dockerfile and repository-declared dependencies
* Correction tests covering single correction, AMB, and uncorrectable outcomes

**WHEN**
* `docker build -t bank-ocr-tests .` is run from the repository root
* `docker run --rm bank-ocr-tests python -m pytest tests -v --tb=short` executes the correction tests
* `docker run --rm bank-ocr-tests python -m bank_ocr.cli examples/use-case1.txt` runs the application end-to-end

**THEN**
* All commands exit 0
* Correction tests pass with deterministic results, including `test_reporting_story_001_s1_corrected_number_end_to_end`, which asserts that a single-segment illegible third digit is automatically corrected to `123456789`
* The CLI example run emits the four report lines for `examples/use-case1.txt` in input order: `457508000`, `123456789` (already valid, not auto-corrected), `888888888 AMB ['888886888', '888888880', '888888988']`, and `1234?6789 ILL`
* No host-specific path, VM dependency, or cloud service is required

### CORRECTION-INFRA-001.2 — In-memory correction data only

**ID**: CORRECTION-INFRA-001.2
**Parent Story**: CORRECTION-STORY-001
**Infrastructure Category**: Data storage
**Architecture References**: Chapter 8.3 Data Representation and Validation; Chapter 2.1 TC-4, TC-5; Chapter 7.4 Deployment Interfaces

AS A developer
I WANT correction candidates to remain in-memory values
SO THAT correction does not introduce persistent storage or non-portable state.

### SCENARIO 1: Candidate evaluation leaves no persistent store

**Scenario ID**: CORRECTION-INFRA-001.2-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 8.3; Chapter 2.1 TC-4, TC-5

**GIVEN**
* Correction tests running in Docker

**WHEN**
* Candidate generation and validation complete

**THEN**
* Candidates and outcomes exist only as in-memory test/application values
* No database, cache, broker, or persistent application file is created

### CORRECTION-INFRA-001.3 — In-process correction invocation

**ID**: CORRECTION-INFRA-001.3
**Parent Story**: CORRECTION-STORY-001
**Infrastructure Category**: Events
**Architecture References**: Chapter 5.4 Pipeline Coordination by the CLI; Chapter 6.2–6.3 Runtime Scenarios; Chapter 6.5 Cross-scenario runtime conventions

AS A developer
I WANT correction to run through the normal in-process CLI pipeline
SO THAT ambiguous and corrected outcomes are verifiable without asynchronous infrastructure.

### SCENARIO 1: CLI run invokes correction in-process

**Scenario ID**: CORRECTION-INFRA-001.3-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 5.4; Chapter 6.2–6.3; Chapter 6.5

**GIVEN**
* A repository-relative example input containing an `ERR`/`ILL` record requiring correction

**WHEN**
* `docker run --rm bank-ocr-tests python -m bank_ocr.cli examples/use-case1.txt` is run

**THEN**
* Correction occurs within the same process as the CLI pipeline, as verified by `test_reporting_story_001_s1_corrected_number_end_to_end`, which corrects a single-segment illegible third digit to `123456789`
* The CLI example run emits the four report lines for `examples/use-case1.txt` in a single in-process execution: `457508000`, `123456789` (already valid), `888888888 AMB ['888886888', '888888880', '888888988']`, and `1234?6789 ILL`
* No broker, queue, webhook, or background worker is used

### CORRECTION-INFRA-001.4 — Observable correction results

**ID**: CORRECTION-INFRA-001.4
**Parent Story**: CORRECTION-STORY-001
**Infrastructure Category**: Monitoring
**Architecture References**: Chapter 8.2 Logging and Diagnostics; Chapter 8.4 Testing; Chapter 10.3 QG-2, QG-5

AS A developer
I WANT correction outcomes to be visible through stdout and pytest assertions
SO THAT ambiguity and correction behavior are verifiable without a logging framework.

### SCENARIO 1: Deterministic correction output is observable

**Scenario ID**: CORRECTION-INFRA-001.4-S1
**Parent Story**: CORRECTION-STORY-001
**Architecture Reference**: Chapter 8.2; Chapter 8.4; Chapter 10.3 QG-2, QG-5

**GIVEN**
* A Docker test or CLI run that produces a corrected number and an AMB case

**WHEN**
* The outputs are captured

**THEN**
* The corrected number and AMB line match the expected kata format exactly
* Identical input produces identical correction output
* No logging framework, telemetry, or health endpoint is required

## Traceability Summary

| Item ID | Parent Story | Architecture Reference | Verifiable Expected Result |
|---------|--------------|------------------------|----------------------------|
| CORRECTION-STORY-001-S1 | CORRECTION-STORY-001 | Chapter 5.3.4; Chapter 2.3.4 K-10, K-11; Chapter 6.2 | Single valid correction returns corrected number with no status suffix |
| CORRECTION-STORY-001-S2 | CORRECTION-STORY-001 | Chapter 5.3.4; Chapter 2.3.4 K-13–K-15; Chapter 6.3; Chapter 10.3 QG-5 | Multiple valid corrections return `AMB` with all candidates sorted ascending |
| CORRECTION-STORY-001-S3 | CORRECTION-STORY-001 | Chapter 5.3.4; Chapter 2.3.4 K-12; Chapter 6.2 | No valid correction returns final `ILL` without guessing |
| CORRECTION-BE-001.1-S1 | CORRECTION-STORY-001 | Chapter 5.3.4; Chapter 2.3.4 K-10 | Candidate differs by exactly one added/removed segment |
| CORRECTION-BE-001.2-S1 | CORRECTION-STORY-001 | Chapter 5.3.4; Chapter 5.3.2; Chapter 5.3.3; Chapter 10.3 QG-1 | Only re-recognized checksum-valid candidates are retained |
| CORRECTION-BE-001.3-S1 | CORRECTION-STORY-001 | Chapter 2.3.4 K-11; Chapter 5.3.4 | Exactly one candidate returns corrected number |
| CORRECTION-BE-001.3-S2 | CORRECTION-STORY-001 | Chapter 2.3.4 K-13–K-15; Chapter 6.3; Chapter 10.3 QG-5 | Multiple candidates return sorted AMB deterministically |
| CORRECTION-BE-001.3-S3 | CORRECTION-STORY-001 | Chapter 2.3.4 K-12; Chapter 5.3.4 | No candidates return `ILL` |
| CORRECTION-INFRA-001.1-S1 | CORRECTION-STORY-001 | Chapter 7.1; Chapter 7.5; Chapter 8.4; Chapter 10.3 QG-1, QG-4 | Docker build, pytest run, and CLI example run pass with deterministic report output on a clean clone |
| CORRECTION-INFRA-001.2-S1 | CORRECTION-STORY-001 | Chapter 8.3; Chapter 2.1 TC-4, TC-5 | Correction uses in-memory values only; no persistent store |
| CORRECTION-INFRA-001.3-S1 | CORRECTION-STORY-001 | Chapter 5.4; Chapter 6.2–6.3; Chapter 6.5 | Docker CLI invokes correction in-process with no broker |
| CORRECTION-INFRA-001.4-S1 | CORRECTION-STORY-001 | Chapter 8.2; Chapter 8.4; Chapter 10.3 QG-2, QG-5 | Corrected/AMB outputs are observable and deterministic |

## Scope

This bundle covers single-segment correction, candidate validation, and deterministic AMB/ILL outcomes. Input parsing belongs to `INPUT-STORY-001`; glyph recognition belongs to `RECOGNITION-STORY-001`; initial checksum classification belongs to `VALIDATION-STORY-001`; final line formatting and stdout/stderr separation belong to `REPORTING-STORY-001`. No GUI, web service, database, broker, cloud deployment, or logging framework is introduced.
