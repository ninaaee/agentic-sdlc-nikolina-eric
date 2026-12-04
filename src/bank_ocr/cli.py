import argparse
import sys

from bank_ocr.account_validator import classify_account
from bank_ocr.digit_recognizer import recognize_account
from bank_ocr.error_corrector import (
    AmbiguousCorrection,
    correct_record,
)
from bank_ocr.input_parser import is_structural_error, parse_file
from bank_ocr.report_generator import format_result


def _format_outcome(record) -> str:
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
    return format_result(outcome.account_number, status="ILL")


def run(input_path: str, out, err) -> int:
    records = parse_file(input_path)
    for index, record in enumerate(records, start=1):
        if is_structural_error(record):
            err.write(f"record {index}: malformed input entry\n")
            continue
        out.write(_format_outcome(record) + "\n")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="bank-ocr",
        description="Read Bank OCR account records from an input file.",
    )
    parser.add_argument("input", help="path to the OCR input file")
    args = parser.parse_args(argv)
    try:
        return run(args.input, sys.stdout, sys.stderr)
    except FileNotFoundError:
        sys.stderr.write(f"bank-ocr: input file not found: {args.input}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
