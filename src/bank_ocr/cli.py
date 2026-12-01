import sys

from bank_ocr.account_validator import classify_account
from bank_ocr.digit_recognizer import recognize_account
from bank_ocr.input_parser import is_structural_error, parse_file
from bank_ocr.report_generator import format_result


def run(input_path: str, out, err) -> int:
    records = parse_file(input_path)
    for index, record in enumerate(records, start=1):
        if is_structural_error(record):
            err.write(f"record {index}: malformed input entry\n")
            continue
        account_number = recognize_account(record)
        if classify_account(account_number) == "valid":
            out.write(format_result(account_number) + "\n")
    return 0


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    return run(args[0], sys.stdout, sys.stderr)


if __name__ == "__main__":
    raise SystemExit(main())
