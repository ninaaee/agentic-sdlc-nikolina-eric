def checksum(account_number: str) -> tuple[int, int]:
    total = 0
    for index, digit in enumerate(reversed(account_number), start=1):
        total += int(digit) * index
    return total, total % 11
