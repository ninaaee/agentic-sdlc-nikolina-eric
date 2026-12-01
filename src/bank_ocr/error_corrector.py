SEGMENTS = ("|", "_")


def _toggle_cell(glyph: tuple[str, str, str], row: int, col: int, new_char: str):
    updated_row = glyph[row][:col] + new_char + glyph[row][col + 1 :]
    rows = list(glyph)
    rows[row] = updated_row
    return tuple(rows)


def generate_candidate_glyphs(
    glyph: tuple[str, str, str],
) -> tuple[tuple[str, str, str], ...]:
    candidates = []
    for row in range(3):
        for col in range(3):
            current = glyph[row][col]
            if current in SEGMENTS:
                candidates.append(_toggle_cell(glyph, row, col, " "))
            else:
                for segment in SEGMENTS:
                    candidates.append(_toggle_cell(glyph, row, col, segment))
    return tuple(candidates)
