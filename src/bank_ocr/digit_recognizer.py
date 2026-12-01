DIGIT_PATTERNS = {
    (" _ ", "| |", "|_|"): "0",
    ("   ", "  |", "  |"): "1",
    (" _ ", " _|", "|_ "): "2",
    (" _ ", " _|", " _|"): "3",
    ("   ", "|_|", "  |"): "4",
    (" _ ", "|_ ", " _|"): "5",
    (" _ ", "|_ ", "|_|"): "6",
    (" _ ", "  |", "  |"): "7",
    (" _ ", "|_|", "|_|"): "8",
    (" _ ", "|_|", " _|"): "9",
}


def recognize_digit(glyph: tuple[str, str, str]) -> str:
    return DIGIT_PATTERNS.get(glyph, "?")


def recognize_account(glyphs: tuple[tuple[str, str, str], ...]) -> str:
    return "".join(recognize_digit(glyph) for glyph in glyphs)
