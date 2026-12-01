import io

from bank_ocr.cli import run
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
