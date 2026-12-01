from bank_ocr.error_corrector import generate_candidate_glyphs


def test_correction_be_001_1_s1_candidates_differ_by_exactly_one_segment():
    # GIVEN
    glyph = ("   ", "  |", "  |")

    # WHEN
    candidates = generate_candidate_glyphs(glyph)

    # THEN
    assert len(candidates) > 0
    for candidate in candidates:
        differences = [
            (row, col)
            for row in range(3)
            for col in range(3)
            if candidate[row][col] != glyph[row][col]
        ]
        assert len(differences) == 1
        row, col = differences[0]
        assert {glyph[row][col], candidate[row][col]} in ({" ", "|"}, {" ", "_"})


def test_correction_be_001_1_s1_does_not_produce_multi_segment_changes():
    # GIVEN
    glyph = (" _ ", "| |", "|_|")

    # WHEN
    candidates = generate_candidate_glyphs(glyph)

    # THEN
    for candidate in candidates:
        difference_count = sum(
            candidate[row][col] != glyph[row][col]
            for row in range(3)
            for col in range(3)
        )
        assert difference_count == 1


def test_correction_be_001_1_s1_original_glyph_is_not_a_candidate():
    # GIVEN
    glyph = (" _ ", "|_|", "|_|")

    # WHEN
    candidates = generate_candidate_glyphs(glyph)

    # THEN
    assert glyph not in candidates
