class StructuralError:
    pass


STRUCTURAL_ERROR = StructuralError()


def is_structural_error(result: object) -> bool:
    return isinstance(result, StructuralError)


def parse_entry(entry: str) -> tuple[tuple[str, str, str], ...] | StructuralError:
    lines = entry.splitlines()
    glyph_lines = lines[:3]
    if len(lines) < 4:
        return STRUCTURAL_ERROR
    if any(len(line) != 27 for line in glyph_lines):
        return STRUCTURAL_ERROR
    if lines[3] != " " * 27:
        return STRUCTURAL_ERROR
    glyphs = []
    for index in range(9):
        start = index * 3
        end = start + 3
        glyphs.append(tuple(line[start:end] for line in glyph_lines))
    return tuple(glyphs)
