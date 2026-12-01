import sys

from bank_ocr.account_validator import classify_account
from bank_ocr.digit_recognizer import recognize_account
from bank_ocr.error_corrector import AmbiguousCorrection, correct_record
from bank_ocr.input_parser import is_structural_error, parse_file
from bank_ocr.report_generator import format_result


def _format_outcome(record) -> str | None:
    account_number = recognize_account(record)
    if classify_account(account_number) == "valid":
        return format_result(account_number)
    outcome = correct_record(record)
    if isinstance(outcome, AmbiguousCorrection):
        return format_result(
            outcome.account_number,
            status="AMB",
            candidates=list(outcome.candidates),
        )
    if isinstance(outcome, str):
        return format_result(outcome)
    return None


def run(input_path: str, out, err) -> int:
    records = parse_file(input_path)
    for index, record in enumerate(records, start=1):
        if is_structural_error(record):
            err.write(f"record {index}: malformed input entry\n")
            continue
        line = _format_outcome(record)
        if line is not None:
            out.write(line + "\n")
    return 0


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    return run(args[0], sys.stdout, sys.stderr)


if __name__ == "__main__":
    raise SystemExit(main())
