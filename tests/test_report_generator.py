from bank_ocr.report_generator import format_result


def test_reporting_be_001_1_s1_formats_valid_number_without_suffix():
    # GIVEN
    account_number = "457508000"

    # WHEN
    result = format_result(account_number)

    # THEN
    assert result == "457508000"
