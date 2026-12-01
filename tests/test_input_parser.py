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
