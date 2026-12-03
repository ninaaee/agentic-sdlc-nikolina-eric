# Bank OCR

A Python 3.12 command-line implementation of the classic
[Bank OCR kata](https://codingdojo.org/kata/BankOCR/). It reads
pipe-and-underscore glyph records from a plain-text file, recognizes each 3×3
digit, validates the nine-digit account number with a weighted mod-11 checksum,
attempts single-segment correction for invalid or illegible accounts, and prints
one result line per well-formed record.

This repository contains my work and progress for the *Agentic SDLC: Building a
Software Factory* course; Bank OCR is the Module 6 final project.

**Author:** Nikolina Eric · **License:** [MIT](https://github.com/ninaaee/agentic-sdlc-nikolina-eric/blob/main/LICENSE)

## Supported functionality

- Valid account numbers are printed as-is, with no suffix.
- Accounts failing the checksum (`ERR`) are corrected automatically: if exactly
  one single-segment glyph change produces a valid number, that corrected number
  is printed; if several do, the outcome is ambiguous.
- **AMB** (ambiguous): more than one valid correction exists. The line shows the
  original number, `AMB`, and all valid candidates, sorted ascending.
- **ILL** (illegible/uncorrectable): the final outcome when no valid correction
  exists. Unreadable digits (shown as `?`) do not necessarily produce `ILL` on
  their own because a record may still be corrected successfully; when the
  outcome remains `ILL`, the `?` placeholders are preserved and no digit is
  guessed.
- Structurally malformed input records produce a diagnostic on **stderr** and no
  stdout result line, keeping result and diagnostic streams separate.

## Technology stack

- **Language:** Python 3.12
- **Runtime:** Docker (`python:3.12-slim`)
- **Testing:** pytest
- **Documentation:** Sphinx with MyST-Parser and the Wagtail theme
- **Quality and security:** pre-commit, Black, isort, Ruff, Bandit, detect-secrets
- **CI/CD:** GitHub Actions (application CI and documentation deployment)

## Architecture

Bank OCR is a single Python 3.12 CLI container with one thin entry point that
orchestrates five business modules:

| Module | Responsibility |
|--------|----------------|
| Input Parser | Reads the input file and splits it into four-line account records. |
| Digit Recognizer | Maps each 3×3 glyph to a digit, or `?` when unrecognizable. |
| Account Validator | Applies the weighted mod-11 checksum and classifies each record. |
| Error Corrector | Repairs `ERR`/`ILL` records using single-segment glyph changes. |
| Report Generator | Formats the final result line for each record. |

The CLI wires these modules into a pipeline and contains no domain logic. There
are no databases, network services, or additional infrastructure. The full arc42
architecture, including C4 diagrams, is in
[docs/architecture](https://github.com/ninaaee/agentic-sdlc-nikolina-eric/tree/main/docs/architecture).

## Project structure

```text
.
├── .github/workflows/        # Application CI and documentation deployment
│   ├── ci.yml
│   └── docs-deploy.yml
├── .kiro/agents/             # Kiro agent definitions
├── .opencode/agents/         # OpenCode agent definitions
├── docs/                     # Sphinx documentation site
│   ├── architecture/         # arc42 chapters and C4 diagrams
│   ├── user-stories/         # Story inventory and story bundles
│   ├── README.md             # Relative symlink to ../README.md
│   ├── conf.py
│   ├── index.rst
│   ├── Makefile
│   └── requirements.txt
├── examples/                 # Example input records
│   ├── use-case1.txt
│   └── use-case2.txt
├── scripts/hooks/            # Local pre-commit hook scripts
├── src/bank_ocr/             # Application modules
│   ├── cli.py
│   ├── input_parser.py
│   ├── digit_recognizer.py
│   ├── account_validator.py
│   ├── error_corrector.py
│   └── report_generator.py
├── tests/                    # pytest test suite
├── Dockerfile
├── LICENSE
├── README.md
├── pyproject.toml
└── .pre-commit-config.yaml
```

## Prerequisites

- Docker (any recent version). No local Python installation is required.

## Build the Docker image

From the repository root:

```bash
docker build -t bank-ocr-tests .
```

## Run the CLI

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

This example contains: two already-valid accounts (`457508000` and `123456789`),
an ambiguous record with multiple possible corrections (`888888888`), and an
illegible record with no valid correction (`1234?6789`).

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

## Argument and file error handling

- No input file argument: prints usage to stderr and exits with code `2`
  (no Python traceback).
- Nonexistent input file: prints `bank-ocr: input file not found: <path>` to
  stderr and exits with code `1`.

## Run the automated test suite

```bash
docker run --rm bank-ocr-tests
```

The image's default command runs the complete pytest suite (59 tests) with
verbose output.

## Documentation

The documentation site is built with Sphinx and covers this README, all twelve
arc42 architecture chapters, and the five user-story bundles. Sources live in
[docs/](https://github.com/ninaaee/agentic-sdlc-nikolina-eric/tree/main/docs).

- **Live site:** https://ninaaee.github.io/agentic-sdlc-nikolina-eric/ —
  deployment is pending.

Local documentation generation requires Python and pip. Run these commands from
the repository root:

```bash
pip install -r docs/requirements.txt
sphinx-build -b html -W --keep-going docs docs/_build/html
python -m http.server -d docs/_build/html 8000
```

The generated site can then be opened at <http://localhost:8000>. The build
treats Sphinx warnings as errors (`-W`).

## Course Progress

- [ ] Module 1: Git — workflow agent
- [ ] Module 2: Software Architecture — arc42 design agent
- [ ] Module 3: Software Requirements — user story derivation agent
- [ ] Module 4: CI/CD — deployment pipeline agent
- [ ] Module 5: TDD/BDD — multi-agent test system
- [ ] Module 6: Final Project — individual kata using all agents

## Author

Nikolina Eric

## License

This project is licensed under the MIT License. See
[LICENSE](https://github.com/ninaaee/agentic-sdlc-nikolina-eric/blob/main/LICENSE)
for the full text.
