"""Core slide parsing and manipulation for Marp markdown files."""

from __future__ import annotations

import re

SLIDE_COMMENT_RE = re.compile(r"<!--\s*slide\s+\d+\s*-->\n?")
FRONT_MATTER_RE = re.compile(r"\A(---\n.*?\n---)\n?", re.DOTALL)


def _split_slides(text: str) -> tuple[str | None, list[str]]:
    """Split markdown into optional front matter and slide bodies.

    Returns (front_matter_or_None, [slide_body, ...]).
    Slides are separated by a line containing only '---'.
    """
    front_matter = None
    body = text

    fm_match = FRONT_MATTER_RE.match(text)
    if fm_match:
        front_matter = fm_match.group(1)
        body = text[fm_match.end():]

    # Split on --- that is on its own line, with optional blank lines around it
    parts = re.split(r"\n+---\n+", body)
    return front_matter, parts


def _strip_slide_comments(text: str) -> str:
    """Remove existing <!-- slide N --> comments."""
    return SLIDE_COMMENT_RE.sub("", text)


def _join_slides(front_matter: str | None, slides: list[str]) -> str:
    """Rejoin front matter and slides into a single markdown string.

    Ensures a blank line before and after every ``---`` separator.
    """
    # Normalize: strip surrounding whitespace from each slide body
    stripped = [s.strip("\n") for s in slides]
    body = "\n\n---\n\n".join(stripped)
    if front_matter is not None:
        return front_matter + "\n\n" + body + "\n"
    return body + "\n"


def number_slides(text: str) -> str:
    """Add <!-- slide N --> comment to each slide. Removes any existing numbering first."""
    front_matter, slides = _split_slides(text)
    numbered: list[str] = []
    for i, slide in enumerate(slides, start=1):
        clean = _strip_slide_comments(slide).lstrip("\n")
        numbered.append(f"<!-- slide {i} -->\n{clean}")
    return _join_slides(front_matter, numbered)


def update_numbering(text: str) -> str:
    """Fix / update existing slide numbering (alias for number_slides)."""
    return number_slides(text)


def get_slide(text: str, slide_number: int) -> str:
    """Return the content of a single slide by its 1-based number."""
    _, slides = _split_slides(text)
    if slide_number < 1 or slide_number > len(slides):
        raise ValueError(
            f"Slide {slide_number} out of range (1-{len(slides)})"
        )
    return slides[slide_number - 1]


def remove_slide(text: str, slide_number: int) -> str:
    """Remove a slide by number and renumber the remaining slides."""
    front_matter, slides = _split_slides(text)
    if slide_number < 1 or slide_number > len(slides):
        raise ValueError(
            f"Slide {slide_number} out of range (1-{len(slides)})"
        )
    del slides[slide_number - 1]
    return number_slides(_join_slides(front_matter, slides))


def add_slides(text: str, after_slide: int, new_content: str) -> str:
    """Insert new slide(s) after the given slide number and renumber.

    *after_slide=0* inserts at the very beginning.
    *new_content* may itself contain ``---`` separators for multiple slides.
    """
    front_matter, slides = _split_slides(text)
    if after_slide < 0 or after_slide > len(slides):
        raise ValueError(
            f"after_slide {after_slide} out of range (0-{len(slides)})"
        )
    _, new_slides = _split_slides(new_content)
    slides[after_slide:after_slide] = new_slides
    return number_slides(_join_slides(front_matter, slides))


def slide_count(text: str) -> int:
    """Return total number of slides."""
    _, slides = _split_slides(text)
    return len(slides)
