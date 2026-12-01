from bank_ocr.digit_recognizer import DIGIT_PATTERNS
from bank_ocr.error_corrector import (
    AmbiguousCorrection,
    IllegibleOutcome,
    correct_record,
    generate_candidate_glyphs,
    valid_candidate_numbers,
)

GLYPHS = {digit: glyph for glyph, digit in DIGIT_PATTERNS.items()}


def test_correction_be_001_1_s1_candidates_differ_by_exactly_one_segment():
    # GIVEN
    glyph = ("   ", "  |", "  |")

    # WHEN
    candidates = generate_candidate_glyphs(glyph)

    # THEN
    assert len(candidates) > 0
    for candidate in candidates:
        differences = [
            (row, col)
            for row in range(3)
            for col in range(3)
            if candidate[row][col] != glyph[row][col]
        ]
        assert len(differences) == 1
        row, col = differences[0]
        assert {glyph[row][col], candidate[row][col]} in ({" ", "|"}, {" ", "_"})


def test_correction_be_001_1_s1_does_not_produce_multi_segment_changes():
    # GIVEN
    glyph = (" _ ", "| |", "|_|")

    # WHEN
    candidates = generate_candidate_glyphs(glyph)

    # THEN
    for candidate in candidates:
        difference_count = sum(
            candidate[row][col] != glyph[row][col]
            for row in range(3)
            for col in range(3)
        )
        assert difference_count == 1


def test_correction_be_001_1_s1_original_glyph_is_not_a_candidate():
    # GIVEN
    glyph = (" _ ", "|_|", "|_|")

    # WHEN
    candidates = generate_candidate_glyphs(glyph)

    # THEN
    assert glyph not in candidates


def test_correction_be_001_2_s1_retains_only_checksum_valid_candidates():
    # GIVEN
    glyphs = [GLYPHS[digit] for digit in "123456789"]
    digit_three = glyphs[2]
    glyphs[2] = (digit_three[0], digit_three[1][:2] + " ", digit_three[2])

    # WHEN
    valid = valid_candidate_numbers(tuple(glyphs))

    # THEN
    assert valid == ("123456789",)


def test_correction_be_001_3_s1_single_valid_candidate_yields_corrected_number():
    # GIVEN
    glyphs = [GLYPHS[digit] for digit in "123456789"]
    digit_three = glyphs[2]
    glyphs[2] = (digit_three[0], digit_three[1][:2] + " ", digit_three[2])

    # WHEN
    corrected = correct_record(tuple(glyphs))

    # THEN
    assert corrected == "123456789"


def test_correction_be_001_3_s2_multiple_valid_candidates_yield_sorted_amb():
    # GIVEN
    glyphs = tuple(GLYPHS[digit] for digit in "888888888")

    # WHEN
    outcome = correct_record(glyphs)

    # THEN
    assert outcome == AmbiguousCorrection(
        "888888888", ("888886888", "888888880", "888888988")
    )


def test_correction_be_001_3_s2_repeated_correction_is_deterministic():
    # GIVEN
    glyphs = tuple(GLYPHS[digit] for digit in "888888888")
    expected = ("888886888", "888888880", "888888988")

    # WHEN
    first = correct_record(glyphs)
    second = correct_record(glyphs)

    # THEN
    assert first.candidates == expected
    assert second.candidates == expected


def test_correction_be_001_3_s3_zero_candidates_yield_ill_preserving_placeholders():
    # GIVEN
    glyphs = [GLYPHS[digit] for digit in "123456789"]
    glyphs[4] = ("   ", "   ", "   ")

    # WHEN
    outcome = correct_record(tuple(glyphs))

    # THEN
    assert outcome == IllegibleOutcome("1234?6789")


def test_correction_be_001_3_s3_err_record_without_candidates_yields_ill():
    # GIVEN
    glyphs = tuple(GLYPHS[digit] for digit in "823456789")

    # WHEN
    outcome = correct_record(glyphs)

    # THEN
    assert outcome == IllegibleOutcome("823456789")


def test_correction_be_001_2_s1_err_record_correction_candidates():
    # GIVEN
    glyphs = tuple(GLYPHS[digit] for digit in "123456788")

    # WHEN
    valid = valid_candidate_numbers(glyphs)

    # THEN
    assert valid == ("123456789",)
