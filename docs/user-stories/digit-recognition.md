# Digit Recognition — Story Bundle

## Original User Story

**ID**: RECOGNITION-STORY-001
**Title**: Recognize nine-digit account numbers
**Domain**: Digit Recognition
**Priority**: Core (Pareto 20%)

AS A bank operator
I WANT the system to recognize nine-digit account numbers from ASCII digit patterns
SO THAT scanned account records can be processed automatically.

**Architecture references**:

* Chapter 5.3.2 — Digit Recognizer
* Chapter 6.1 — Successful recognition and validation
* Chapter 10.3 — QG-1 Correctness

### SCENARIO 1: Successful account recognition

**Scenario ID**: RECOGNITION-STORY-001-S1

**GIVEN**
* A well-formed record containing nine recognizable ASCII digit patterns

**WHEN**
* The Digit Recognizer processes the nine glyphs

**THEN**
* It returns exactly nine digits
* The digits appear in their original order
* The result contains no `?` characters

### SCENARIO 2: Preserve leading zeros

**Scenario ID**: RECOGNITION-STORY-001-S2

**GIVEN**
* Nine valid ASCII glyphs representing `001234567`

**WHEN**
* The Digit Recognizer processes the record

**THEN**
* The resulting account string is exactly `"001234567"`
* Both leading zeros are preserved

### SCENARIO 3: Unrecognizable glyph

**Scenario ID**: RECOGNITION-STORY-001-S3

**GIVEN**
* A record containing eight recognizable digit glyphs
* One glyph does not match any canonical digit pattern

**WHEN**
* The Digit Recognizer processes the record

**THEN**
* It returns a nine-character account string
* The unrecognizable position contains `?`
* The remaining digits are unchanged and remain in order

## Frontend Sub-Stories

Not applicable.

The approved Bank OCR architecture defines a command-line application without a graphical or web frontend. Input handling belongs to the Input Parser, and output formatting belongs to the Report Generator.

Reference: Chapter 5.2 — Container View; Chapter 7.4 — Deployment Interfaces.

## Backend Sub-Stories

### RECOGNITION-BE-001.1 — Recognize individual ASCII digits

**ID**: RECOGNITION-BE-001.1
**Parent Story**: RECOGNITION-STORY-001
**Architecture References**: Chapter 5.3.2 — Digit Recognizer

AS A developer
I WANT each 3×3 ASCII digit pattern to be matched against the canonical digit patterns
SO THAT the system can identify digits reliably.

#### SCENARIO 1: Recognize every canonical digit

**Scenario ID**: RECOGNITION-BE-001.1-S1

**GIVEN**
* The ten canonical 3×3 ASCII glyph patterns for digits 0 through 9

**WHEN**
* Each pattern is passed individually to the Digit Recognizer

**THEN**
* Each pattern returns its corresponding digit
* All ten mappings are correct

#### SCENARIO 2: Reject an unknown pattern

**Scenario ID**: RECOGNITION-BE-001.1-S2

**GIVEN**
* A 3×3 ASCII glyph that matches none of the ten canonical patterns

**WHEN**
* The Digit Recognizer processes the glyph

**THEN**
* The result is `?`
* No digit is guessed or silently substituted

### RECOGNITION-BE-001.2 — Assemble the account number

**ID**: RECOGNITION-BE-001.2
**Parent Story**: RECOGNITION-STORY-001
**Architecture References**: Chapter 5.3.2 — Digit Recognizer; Chapter 5.4 — Pipeline Coordination

AS A developer
I WANT the nine recognized glyph results to be combined into one string
SO THAT downstream components receive a consistent account representation.

#### SCENARIO 1: Assemble nine recognized digits

**Scenario ID**: RECOGNITION-BE-001.2-S1

**GIVEN**
* Nine glyphs corresponding to the digits 1, 2, 3, 4, 5, 6, 7, 8, 9

**WHEN**
* The Digit Recognizer processes the glyph sequence

**THEN**
* The output string is exactly `"123456789"`
* The output length is nine characters

#### SCENARIO 2: Preserve unknown positions

**Scenario ID**: RECOGNITION-BE-001.2-S2

**GIVEN**
* Nine glyphs with one unrecognizable pattern at position three
* The remaining glyphs represent 1, 2, 4, 5, 6, 7, 8, 9

**WHEN**
* The Digit Recognizer processes the glyph sequence

**THEN**
* The output string is exactly `"12?456789"`
* The position of the unknown digit is preserved

## Infrastructure Sub-Stories

### RECOGNITION-INFRA-001.1 — Provide portable Docker-based recognition fixtures and verification

**ID**: RECOGNITION-INFRA-001.1
**Parent Story**: RECOGNITION-STORY-001
**Infrastructure Category**: Deployment
**Architecture References**: Chapter 7.1 Deployment Environment; Chapter 7.5 Runtime and Development Dependencies; Chapter 8.4 Testing; Chapter 10.3 QG-1, QG-2, QG-4; Chapter 9 ADR-001

AS A developer
I WANT deterministic ASCII digit fixtures executed in the local Docker test image
SO THAT digit recognition is verified consistently on a clean clone without host-specific dependencies.

### SCENARIO 1: Validate canonical digit fixtures

**Scenario ID**: RECOGNITION-INFRA-001.1-S1
**Parent Story**: RECOGNITION-STORY-001
**Architecture Reference**: Chapter 7.1; Chapter 7.5; Chapter 8.4; Chapter 10.3 QG-1, QG-2

**GIVEN**
* A clean repository clone containing the Dockerfile, `pyproject.toml`, and recognition tests
* The official Python 3.12 Docker image is used by the build with no CPU architecture forced
* Test fixtures contain all ten canonical 3×3 ASCII digit patterns and their expected values

**WHEN**
* `docker build -t bank-ocr-tests .` is run from the repository root, installing the test dependency declared in the Dockerfile
* `docker run --rm bank-ocr-tests python -m pytest --collect-only -v tests/test_digit_recognizer.py` confirms pytest discovery
* `docker run --rm bank-ocr-tests python -m pytest tests/test_digit_recognizer.py -v --tb=short` executes the recognition tests

**THEN**
* All three commands exit 0
* Discovery reports the recognition tests, and every canonical digit fixture produces its expected value
* The tests pass without external services, host-specific paths, or developer VM dependencies

### SCENARIO 2: Verify unknown-glyph fixture

**Scenario ID**: RECOGNITION-INFRA-001.1-S2
**Parent Story**: RECOGNITION-STORY-001
**Architecture Reference**: Chapter 7.5; Chapter 8.4; Chapter 10.3 QG-2

**GIVEN**
* The same portable Docker test image built from the repository
* A deterministic test fixture containing a noncanonical 3×3 ASCII glyph

**WHEN**
* The recognition tests process the fixture inside Docker

**THEN**
* The result is `?`
* The test suite detects any result that differs from `?`
* No database, network service, cloud deployment, or logging framework is required

### RECOGNITION-INFRA-001.2 — Local fixture data and in-process recognition flow

**ID**: RECOGNITION-INFRA-001.2
**Parent Story**: RECOGNITION-STORY-001
**Infrastructure Category**: Data storage
**Architecture References**: Chapter 7.4 Deployment Interfaces; Chapter 8.3 Data Representation and Validation; Chapter 2.1 TC-4, TC-5; Chapter 9 ADR-001

AS A developer
I WANT recognition fixtures to remain plain in-memory values or repository-relative test data
SO THAT recognition tests are portable and deterministic without persistent storage.

### SCENARIO 1: Repository-relative fixtures produce deterministic in-memory results

**Scenario ID**: RECOGNITION-INFRA-001.2-S1
**Parent Story**: RECOGNITION-STORY-001
**Architecture Reference**: Chapter 7.4; Chapter 8.3; Chapter 2.1 TC-4, TC-5

**GIVEN**
* Recognition test fixtures are defined in repository code or repository-relative files
* No database, cache, broker, or persistent application state is configured

**WHEN**
* The recognition tests run in Docker twice from the same repository state

**THEN**
* The asserted recognition outputs are identical across runs
* No persistent store is created or required

### Not applicable: Events

Digit recognition is invoked as in-process pure-function calls by the CLI pipeline; it has no file/stream trigger of its own and requires no broker, queue, webhook, or asynchronous messaging (Chapter 5.4 Pipeline Coordination by the CLI; Chapter 6.5 Cross-scenario runtime conventions; ADR-001).

### Not applicable: Monitoring

The Digit Recognizer returns in-memory values and does not emit stdout/stderr diagnostics; monitoring of result lines and input-format errors belongs to Reporting/CLI Orchestrator behavior. No logging framework, telemetry, audit store, or health check is introduced (Chapter 8.2 Logging and Diagnostics; Chapter 10.3 QG-7).

Infrastructure scope: Local Docker image build and Docker pytest execution only. No database, network service, cloud deployment, web server, or architecture-forcing container platform is required.

## Traceability Summary

| Item ID | Parent Story | Architecture Reference | Verifiable Expected Result |
|---------|--------------|------------------------|----------------------------|
| RECOGNITION-STORY-001-S1 | RECOGNITION-STORY-001 | Chapter 5.3.2, Chapter 6.1 | Nine digits returned in original order |
| RECOGNITION-STORY-001-S2 | RECOGNITION-STORY-001 | Chapter 5.3.2, Chapter 8.3 | Leading zeros preserved in account string |
| RECOGNITION-STORY-001-S3 | RECOGNITION-STORY-001 | Chapter 5.3.2, Chapter 8.3 | Unknown glyph yields `?` at its position |
| RECOGNITION-BE-001.1-S1 | RECOGNITION-STORY-001 | Chapter 5.3.2, Chapter 10.3 (QG-1) | All ten canonical digit mappings correct |
| RECOGNITION-BE-001.1-S2 | RECOGNITION-STORY-001 | Chapter 5.3.2 | Unknown pattern rejected with `?` |
| RECOGNITION-BE-001.2-S1 | RECOGNITION-STORY-001 | Chapter 5.3.2, Chapter 5.4 | Nine digits assembled into one string |
| RECOGNITION-BE-001.2-S2 | RECOGNITION-STORY-001 | Chapter 5.3.2, Chapter 8.3 | Unknown position preserved as `?` |
| RECOGNITION-INFRA-001.1-S1 | RECOGNITION-STORY-001 | Chapter 7.1, Chapter 7.5, Chapter 8.4, Chapter 10.3 (QG-1, QG-2) | Docker recognition tests pass on clean clone |
| RECOGNITION-INFRA-001.1-S2 | RECOGNITION-STORY-001 | Chapter 7.5, Chapter 8.4, Chapter 10.3 (QG-2) | Unknown-glyph fixture yields `?` in Docker |
| RECOGNITION-INFRA-001.2-S1 | RECOGNITION-STORY-001 | Chapter 7.4, Chapter 8.3, Chapter 2.1 TC-4, TC-5 | Deterministic in-memory fixtures, no store |

All scenarios belong to RECOGNITION-STORY-001, directly or through their corresponding BE/INFRA sub-stories.

## Scope

This bundle covers digit recognition only. Input-file parsing, checksum validation, error correction, and report formatting are addressed by their respective original user stories.
