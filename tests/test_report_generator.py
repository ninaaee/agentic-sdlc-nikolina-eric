from bank_ocr.report_generator import format_result


def test_reporting_be_001_1_s1_formats_valid_number_without_suffix():
    # GIVEN
    account_number = "457508000"

    # WHEN
    result = format_result(account_number)

    # THEN
    assert result == "457508000"


def test_reporting_be_001_1_s2_formats_amb_with_sorted_candidates():
    # GIVEN
    original = "888888888"
    candidates = ["888886888", "888888880", "888888988"]

    # WHEN
    result = format_result(original, status="AMB", candidates=candidates)

    # THEN
    assert result == "888888888 AMB ['888886888', '888888880', '888888988']"


def test_reporting_be_001_1_s3_formats_ill_preserving_placeholders():
    # GIVEN
    account_number = "86110??36"

    # WHEN
    result = format_result(account_number, status="ILL")

    # THEN
    assert result == "86110??36 ILL"
