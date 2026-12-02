import io
from pathlib import Path

import pytest

from bank_ocr.cli import main, run
from bank_ocr.digit_recognizer import DIGIT_PATTERNS

GLYPHS = {digit: glyph for glyph, digit in DIGIT_PATTERNS.items()}


def write_entry(path, number: str) -> None:
    lines = ["".join(GLYPHS[digit][row] for digit in number) for row in range(3)]
    lines.append(" " * 27)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_reporting_be_001_2_s1_result_lines_written_to_stdout_only(tmp_path):
    # GIVEN
    input_path = tmp_path / "input.txt"
    write_entry(input_path, "457508000")
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run(str(input_path), out, err)

    # THEN
    assert exit_code == 0
    assert out.getvalue() == "457508000\n"
    assert err.getvalue() == ""


def test_reporting_be_001_2_s2_diagnostics_on_stderr_valid_still_reported(tmp_path):
    # GIVEN
    input_path = tmp_path / "input.txt"
    lines = ["".join(GLYPHS[digit][row] for digit in "457508000") for row in range(3)]
    valid_entry = "\n".join(lines) + "\n" + " " * 27 + "\n"
    malformed_entry = (
        "    _  _  _  _  _  _  _  _ \n"
        "|_||_   ||_ | ||_|| || \n"
        "  | _|  | _||_||_||_||_|\n" + " " * 27 + "\n"
    )
    input_path.write_text(malformed_entry + valid_entry, encoding="utf-8")
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run(str(input_path), out, err)

    # THEN
    assert exit_code == 0
    assert out.getvalue() == "457508000\n"
    assert "malformed" in err.getvalue()
    assert err.getvalue() != ""


def test_reporting_story_001_s2_amb_end_to_end(tmp_path):
    # GIVEN
    input_path = tmp_path / "input.txt"
    write_entry(input_path, "888888888")
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run(str(input_path), out, err)

    # THEN
    assert exit_code == 0
    assert out.getvalue() == "888888888 AMB ['888886888', '888888880', '888888988']\n"
    assert err.getvalue() == ""


def test_reporting_story_001_s3_ill_end_to_end(tmp_path):
    # GIVEN
    input_path = tmp_path / "input.txt"
    glyphs = [GLYPHS[digit] for digit in "123456789"]
    glyphs[4] = ("   ", "   ", "   ")
    lines = ["".join(glyph[row] for glyph in glyphs) for row in range(3)]
    lines.append(" " * 27)
    input_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run(str(input_path), out, err)

    # THEN
    assert exit_code == 0
    assert out.getvalue() == "1234?6789 ILL\n"
    assert err.getvalue() == ""


def test_reporting_story_001_s1_corrected_number_end_to_end(tmp_path):
    # GIVEN
    input_path = tmp_path / "input.txt"
    glyphs = [GLYPHS[digit] for digit in "123456789"]
    digit_three = glyphs[2]
    glyphs[2] = (digit_three[0], digit_three[1][:2] + " ", digit_three[2])
    lines = ["".join(glyph[row] for glyph in glyphs) for row in range(3)]
    lines.append(" " * 27)
    input_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run(str(input_path), out, err)

    # THEN
    assert exit_code == 0
    assert out.getvalue() == "123456789\n"
    assert err.getvalue() == ""


def test_reporting_infra_001_2_s1_input_file_remains_unchanged():
    # GIVEN
    input_path = "examples/use-case1.txt"
    original_bytes = Path(input_path).read_bytes()
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run(input_path, out, err)

    # THEN
    assert exit_code == 0
    assert Path(input_path).read_bytes() == original_bytes
    output = out.getvalue()
    assert output
    output.encode("ascii")
    assert output.endswith("\n")
    assert err.getvalue() == ""


def test_reporting_infra_001_4_s1_streams_separated_on_malformed_example():
    # GIVEN
    input_path = "examples/use-case2.txt"
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run(input_path, out, err)

    # THEN
    assert exit_code == 0
    assert out.getvalue() == "457508000\n"
    assert err.getvalue() == "record 1: malformed input entry\n"


def test_cli_missing_argument_prints_usage_on_stderr(capsys):
    # GIVEN
    # WHEN
    with pytest.raises(SystemExit) as excinfo:
        main([])

    # THEN
    assert excinfo.value.code != 0
    captured = capsys.readouterr()
    assert "usage" in captured.err
    assert "input" in captured.err
    assert "Traceback" not in captured.err


def test_cli_nonexistent_input_file_reports_error(capsys, tmp_path):
    # GIVEN
    missing_path = str(tmp_path / "missing.txt")

    # WHEN
    exit_code = main([missing_path])

    # THEN
    assert exit_code != 0
    captured = capsys.readouterr()
    assert missing_path in captured.err
    assert "not found" in captured.err
    assert "Traceback" not in captured.err


def test_reporting_infra_001_1_s1_example_input_expected_output():
    # GIVEN
    out = io.StringIO()
    err = io.StringIO()

    # WHEN
    exit_code = run("examples/use-case1.txt", out, err)

    # THEN
    assert exit_code == 0
    assert out.getvalue() == (
        "457508000\n"
        "123456789\n"
        "888888888 AMB ['888886888', '888888880', '888888988']\n"
        "1234?6789 ILL\n"
    )
    assert err.getvalue() == ""
