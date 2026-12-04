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


def test_input_be_001_2_s1_returns_records_in_file_order(tmp_path):
    # GIVEN
    from bank_ocr.input_parser import parse_file

    entry_123456789 = (
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "                           \n"
    )
    entry_000000000 = (
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "                           \n"
    )
    entry_111111111 = (
        "                           \n"
        "  |  |  |  |  |  |  |  |  |\n"
        "  |  |  |  |  |  |  |  |  |\n"
        "                           \n"
    )
    input_file = tmp_path / "accounts.txt"
    input_file.write_text(
        entry_123456789 + entry_000000000 + entry_111111111, encoding="utf-8"
    )

    # WHEN
    result = parse_file(str(input_file))

    # THEN
    assert result == (
        (
            ("   ", "  |", "  |"),
            (" _ ", " _|", "|_ "),
            (" _ ", " _|", " _|"),
            ("   ", "|_|", "  |"),
            (" _ ", "|_ ", " _|"),
            (" _ ", "|_ ", "|_|"),
            (" _ ", "  |", "  |"),
            (" _ ", "|_|", "|_|"),
            (" _ ", "|_|", " _|"),
        ),
        ((" _ ", "| |", "|_|"),) * 9,
        (("   ", "  |", "  |"),) * 9,
    )


def test_input_be_001_2_s2_reads_file_once_in_single_pass(tmp_path, monkeypatch):
    # GIVEN
    import builtins

    from bank_ocr.input_parser import parse_file

    entry_123456789 = (
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "                           \n"
    )
    entry_000000000 = (
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "                           \n"
    )
    input_file = tmp_path / "accounts.txt"
    input_file.write_text(entry_123456789 + entry_000000000, encoding="utf-8")
    read_count = {"count": 0}
    real_open = builtins.open

    def counting_open(*args, **kwargs):
        if args and str(args[0]) == str(input_file):
            read_count["count"] += 1
        return real_open(*args, **kwargs)

    monkeypatch.setattr(builtins, "open", counting_open)

    # WHEN
    result = parse_file(str(input_file))

    # THEN
    assert read_count["count"] == 1
    assert len(result) == 2


def test_input_be_001_3_s1_marker_is_not_kata_status():
    # GIVEN
    from bank_ocr.input_parser import is_structural_error, parse_entry

    entry = (
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
    )

    # WHEN
    result = parse_entry(entry)

    # THEN
    assert is_structural_error(result)
    assert result != "ILL"
    assert result != "ERR"
    assert result != "AMB"
    assert not isinstance(result, str)


def test_input_story_001_s1_parses_one_well_formed_record(tmp_path):
    # GIVEN
    from bank_ocr.input_parser import is_structural_error, parse_file

    entry = (
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "                           \n"
    )
    input_file = tmp_path / "account.txt"
    input_file.write_text(entry, encoding="utf-8")

    # WHEN
    result = parse_file(str(input_file))

    # THEN
    assert len(result) == 1
    record = result[0]
    assert not is_structural_error(record)
    assert record == (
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


def test_input_story_001_s2_splits_multiple_records_in_file_order(tmp_path):
    # GIVEN
    from bank_ocr.input_parser import parse_file

    entry_123456789 = (
        "    _  _     _  _  _  _  _ \n"
        "  | _| _||_||_ |_   ||_||_|\n"
        "  ||_  _|  | _||_|  ||_| _|\n"
        "                           \n"
    )
    entry_000000000 = (
        " _  _  _  _  _  _  _  _  _ \n"
        "| || || || || || || || || |\n"
        "|_||_||_||_||_||_||_||_||_|\n"
        "                           \n"
    )
    input_file = tmp_path / "accounts.txt"
    input_file.write_text(entry_123456789 + entry_000000000, encoding="utf-8")

    # WHEN
    result = parse_file(str(input_file))

    # THEN
    assert len(result) == 2
    assert result[0] != result[1]
    assert result[0][0] == ("   ", "  |", "  |")
    assert result[1][0] == (" _ ", "| |", "|_|")
