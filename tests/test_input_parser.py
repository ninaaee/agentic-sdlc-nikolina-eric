from bank_ocr.input_parser import parse_entry


def test_input_be_001_1_s1_accepts_structurally_valid_entry():
    # GIVEN
    entry = (
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "                           \n"
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert result == (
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


def test_input_be_001_1_s2_rejects_short_glyph_line():
    # GIVEN
    from bank_ocr.input_parser import is_structural_error, parse_entry

    entry = (
        "    _  _     _  _  _  _ _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "                           \n"
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert is_structural_error(result)


def test_input_be_001_1_s3_rejects_non_blank_fourth_line():
    # GIVEN
    from bank_ocr.input_parser import is_structural_error, parse_entry

    entry = (
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "X                          \n"
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert is_structural_error(result)
