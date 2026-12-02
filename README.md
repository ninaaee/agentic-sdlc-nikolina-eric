# Agentic SDLC: Building a Software Factory

This repository contains my work and progress for the Agentic SDLC: Building a Software Factory course.

## Bank OCR (Module 6 Final Project)

A Python 3.12 CLI implementation of the Bank OCR kata. It reads pipe-and-underscore
glyph records from a plain-text file, recognizes each 3×3 digit, validates the
nine-digit account number with a weighted mod-11 checksum, attempts single-segment
correction for invalid or illegible accounts, and prints one result line per
well-formed record.

### Supported functionality

- Valid account numbers are printed as-is, with no suffix.
- Accounts failing the checksum (`ERR`) are corrected automatically: if exactly
  one single-segment glyph change produces a valid number, that corrected number
  is printed; if several do, the outcome is ambiguous.
- **AMB** (ambiguous): more than one valid correction exists. The line shows the
  original number, `AMB`, and all valid candidates, sorted ascending.
- **ILL** (illegible): the record contains unreadable digits (shown as `?`) or no
  valid correction exists. The `?` placeholders are preserved; no digit is guessed.
- Structurally malformed input records produce a diagnostic on **stderr** and no
  stdout result line, keeping result and diagnostic streams separate.

### Prerequisites

- Docker (any recent version). No local Python installation is required.

### Build the Docker image

From the repository root:

```bash
docker build -t bank-ocr-tests .
```

### Run the CLI

```bash
docker run --rm bank-ocr-tests python -m bank_ocr.cli examples/use-case1.txt
```

Expected stdout (exit code 0, empty stderr):

```text
457508000
123456789
888888888 AMB ['888886888', '888888880', '888888988']
1234?6789 ILL
```

This example contains: a valid account, an illegible record automatically
corrected to `123456789`, an ambiguous record, and an uncorrectable record.

```bash
docker run --rm bank-ocr-tests python -m bank_ocr.cli examples/use-case2.txt
```

stdout (exit code 0):

```text
457508000
```

stderr:

```text
record 1: malformed input entry
```

This example contains one structurally malformed record (whose diagnostic goes to
stderr only) followed by one valid record.

### Argument and file error handling

- No input file argument: prints usage to stderr and exits with code `2`
  (no Python traceback).
- Nonexistent input file: prints `bank-ocr: input file not found: <path>` to
  stderr and exits with code `1`.

### Run the automated test suite

```bash
docker run --rm bank-ocr-tests
```

The image's default command runs the complete pytest suite (55 tests) with
verbose output.

## Course Progress

- [ ] Module 1: Git — workflow agent
- [ ] Module 2: Software Architecture — arc42 design agent
- [ ] Module 3: Software Requirements — user story derivation agent
- [ ] Module 4: CI/CD — deployment pipeline agent
- [ ] Module 5: TDD/BDD — multi-agent test system
- [ ] Module 6: Final Project — individual kata using all agents
