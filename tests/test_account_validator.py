from bank_ocr.account_validator import checksum


def test_validation_be_001_1_s1_computes_weighted_mod11_checksum():
    # GIVEN
    account_number = "457508000"

    # WHEN
    result = checksum(account_number)

    # THEN
    assert result == (187, 0)
