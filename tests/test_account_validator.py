from bank_ocr.account_validator import checksum


def test_validation_be_001_1_s1_computes_weighted_mod11_checksum():
    # GIVEN
    account_number = "457508000"

    # WHEN
    result = checksum(account_number)

    # THEN
    assert result == (187, 0)


def test_validation_be_001_1_s2_reports_non_zero_checksum_remainder():
    # GIVEN
    from bank_ocr.account_validator import checksum

    account_number = "664371495"

    # WHEN
    result = checksum(account_number)

    # THEN
    assert result == (222, 2)


def test_validation_be_001_2_s1_classifies_passing_checksum_as_valid():
    # GIVEN
    from bank_ocr.account_validator import classify_account

    account_number = "457508000"

    # WHEN
    result = classify_account(account_number)

    # THEN
    assert result == "valid"


def test_validation_be_001_2_s2_classifies_failing_checksum_as_err():
    # GIVEN
    from bank_ocr.account_validator import classify_account

    account_number = "664371495"

    # WHEN
    result = classify_account(account_number)

    # THEN
    assert result == "ERR"


def test_validation_be_001_2_s3_classifies_illegible_string_as_ill():
    # GIVEN
    from bank_ocr.account_validator import classify_account

    account_number = "86110??36"

    # WHEN
    result = classify_account(account_number)

    # THEN
    assert result == "ILL"
