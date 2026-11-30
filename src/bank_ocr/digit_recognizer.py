DIGIT_PATTERNS = {
    (" _ ", "| |", "|_|"): "0",
    ("   ", "  |", "  |"): "1",
}


def recognize_digit(glyph: tuple[str, str, str]) -> str:
    return DIGIT_PATTERNS[glyph]
