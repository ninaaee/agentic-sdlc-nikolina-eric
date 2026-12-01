from bank_ocr.digit_recognizer import recognize_account, recognize_digit


def test_recognition_be_001_1_s1_recognizes_zero():
    # GIVEN
    glyph = (" _ ", "| |", "|_|")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "0"


def test_recognition_be_001_1_s1_recognizes_one():
    # GIVEN
    glyph = ("   ", "  |", "  |")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "1"


def test_recognition_be_001_1_s1_recognizes_two():
    # GIVEN
    glyph = (" _ ", " _|", "|_ ")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "2"


def test_recognition_be_001_1_s1_recognizes_three():
    # GIVEN
    glyph = (" _ ", " _|", " _|")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "3"


def test_recognition_be_001_1_s1_recognizes_four():
    # GIVEN
    glyph = ("   ", "|_|", "  |")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "4"


def test_recognition_be_001_1_s1_recognizes_five():
    # GIVEN
    glyph = (" _ ", "|_ ", " _|")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "5"


def test_recognition_be_001_1_s1_recognizes_six():
    # GIVEN
    glyph = (" _ ", "|_ ", "|_|")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "6"


def test_recognition_be_001_1_s1_recognizes_seven():
    # GIVEN
    glyph = (" _ ", "  |", "  |")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "7"


def test_recognition_be_001_1_s1_recognizes_eight():
    # GIVEN
    glyph = (" _ ", "|_|", "|_|")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "8"


def test_recognition_be_001_1_s1_recognizes_nine():
    # GIVEN
    glyph = (" _ ", "|_|", " _|")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "9"


def test_recognition_be_001_1_s2_returns_question_mark_for_unknown_glyph():
    # GIVEN
    glyph = ("   ", "   ", "   ")

    # WHEN
    result = recognize_digit(glyph)

    # THEN
    assert result == "?"


def test_recognition_be_001_2_s1_assembles_nine_recognized_digits():
    # GIVEN
    glyphs = (
        ("   ", "  |", "  |"),
        (" _ ", " _|", "|_ "),
        (" _ ", " _|", " _|"),
        ("   ", "|_|", "  |"),
        (" _ ", "|_ ", " _|"),
        (" _ ", "|_ ", "|_|"),
        (" _ ", "  |", "  |"),
        (" _ ", "|_|", "|_|"),
        (" _ ", "|_|", " _|"),
    )

    # WHEN
    result = recognize_account(glyphs)

    # THEN
    assert result == "123456789"


def test_recognition_be_001_2_s2_preserves_unknown_position():
    # GIVEN
    glyphs = (
        ("   ", "  |", "  |"),
        (" _ ", " _|", "|_ "),
        ("   ", "   ", "   "),
        ("   ", "|_|", "  |"),
        (" _ ", "|_ ", " _|"),
        (" _ ", "|_ ", "|_|"),
        (" _ ", "  |", "  |"),
        (" _ ", "|_|", "|_|"),
        (" _ ", "|_|", " _|"),
    )

    # WHEN
    result = recognize_account(glyphs)

    # THEN
    assert result == "12?456789"


def test_recognition_story_001_s1_recognizes_well_formed_record():
    # GIVEN
    glyphs = (
        ("   ", "  |", "  |"),
        (" _ ", " _|", "|_ "),
        (" _ ", " _|", " _|"),
        ("   ", "|_|", "  |"),
        (" _ ", "|_ ", " _|"),
        (" _ ", "|_ ", "|_|"),
        (" _ ", "  |", "  |"),
        (" _ ", "|_|", "|_|"),
        (" _ ", "|_|", " _|"),
    )

    # WHEN
    result = recognize_account(glyphs)

    # THEN
    assert result == "123456789"


def test_recognition_story_001_s2_preserves_leading_zeros():
    # GIVEN
    glyphs = (
        (" _ ", "| |", "|_|"),
        (" _ ", "| |", "|_|"),
        ("   ", "  |", "  |"),
        (" _ ", " _|", "|_ "),
        (" _ ", " _|", " _|"),
        ("   ", "|_|", "  |"),
        (" _ ", "|_ ", " _|"),
        (" _ ", "|_ ", "|_|"),
        (" _ ", "  |", "  |"),
    )

    # WHEN
    result = recognize_account(glyphs)

    # THEN
    assert result == "001234567"
