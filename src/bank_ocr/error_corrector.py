from typing import NamedTuple

from bank_ocr.account_validator import checksum
from bank_ocr.digit_recognizer import recognize_account


class AmbiguousCorrection(NamedTuple):
    account_number: str
    candidates: tuple[str, ...]


class IllegibleOutcome(NamedTuple):
    account_number: str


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


def valid_candidate_numbers(
    glyphs: tuple[tuple[str, str, str], ...],
) -> tuple[str, ...]:
    valid = []
    for position in range(len(glyphs)):
        for candidate in generate_candidate_glyphs(glyphs[position]):
            trial = list(glyphs)
            trial[position] = candidate
            account_number = recognize_account(tuple(trial))
            if "?" in account_number:
                continue
            _, remainder = checksum(account_number)
            if remainder == 0:
                valid.append(account_number)
    return tuple(valid)


def correct_record(
    glyphs: tuple[tuple[str, str, str], ...],
) -> str | AmbiguousCorrection | IllegibleOutcome:
    valid = valid_candidate_numbers(glyphs)
    if len(valid) == 1:
        return valid[0]
    if len(valid) > 1:
        return AmbiguousCorrection(recognize_account(glyphs), tuple(sorted(set(valid))))
    return IllegibleOutcome(recognize_account(glyphs))
