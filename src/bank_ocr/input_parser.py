def parse_entry(entry: str) -> tuple[tuple[str, str, str], ...]:
    lines = entry.splitlines()
    glyph_lines = lines[:3]
    glyphs = []
    for index in range(9):
        start = index * 3
        end = start + 3
        glyphs.append(tuple(line[start:end] for line in glyph_lines))
    return tuple(glyphs)
