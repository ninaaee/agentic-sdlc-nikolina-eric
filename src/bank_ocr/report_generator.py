def format_result(
    account_number: str, status: str | None = None, candidates: list[str] | None = None
) -> str:
    if status == "ILL":
        return f"{account_number} ILL"
    if status == "AMB":
        rendered = ", ".join(f"'{candidate}'" for candidate in candidates)
        return f"{account_number} AMB [{rendered}]"
    return account_number
