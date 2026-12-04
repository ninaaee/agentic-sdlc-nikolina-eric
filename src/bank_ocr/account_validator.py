def checksum(account_number: str) -> tuple[int, int]:
    total = 0
    for index, digit in enumerate(reversed(account_number), start=1):
        total += int(digit) * index
    return total, total % 11


def classify_account(account_number: str) -> str:
    if "?" in account_number:
        return "ILL"
    _, remainder = checksum(account_number)
    if remainder == 0:
        return "valid"
    return "ERR"
