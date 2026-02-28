"""Tests for marp_tools.core."""

from marp_tools.core import (
    add_slides,
    get_slide,
    number_slides,
    remove_slide,
    slide_count,
    update_numbering,
)

SAMPLE = """\
---
marp: true
theme: default
---

# Title Slide

Some intro text

---

## Second Slide

- bullet 1
- bullet 2

---

## Third Slide

Content here
"""


def test_slide_count():
    assert slide_count(SAMPLE) == 3


def test_number_slides():
    result = number_slides(SAMPLE)
    assert "<!-- slide 1 -->" in result
    assert "<!-- slide 2 -->" in result
    assert "<!-- slide 3 -->" in result
    # Front matter preserved
    assert result.startswith("---\nmarp: true")


def test_update_numbering_fixes_gaps():
    broken = """\
---
marp: true
---

<!-- slide 5 -->
# First

---

<!-- slide 99 -->
## Second
"""
    result = update_numbering(broken)
    assert "<!-- slide 1 -->" in result
    assert "<!-- slide 2 -->" in result
    assert "<!-- slide 5 -->" not in result
    assert "<!-- slide 99 -->" not in result


def test_get_slide():
    numbered = number_slides(SAMPLE)
    slide = get_slide(numbered, 2)
    assert "## Second Slide" in slide


def test_get_slide_out_of_range():
    try:
        get_slide(SAMPLE, 99)
        assert False, "Should have raised"
    except ValueError as e:
        assert "out of range" in str(e)


def test_remove_slide():
    numbered = number_slides(SAMPLE)
    result = remove_slide(numbered, 2)
    assert slide_count(result) == 2
    assert "Second Slide" not in result
    assert "<!-- slide 1 -->" in result
    assert "<!-- slide 2 -->" in result
    assert "Third Slide" in result


def test_add_slides():
    numbered = number_slides(SAMPLE)
    new_content = "## Inserted Slide\n\nNew content"
    result = add_slides(numbered, 1, new_content)
    assert slide_count(result) == 4
    slide2 = get_slide(result, 2)
    assert "Inserted Slide" in slide2
    assert "<!-- slide 4 -->" in result


def test_add_slides_at_beginning():
    numbered = number_slides(SAMPLE)
    result = add_slides(numbered, 0, "## Zeroth\n\nBefore everything")
    assert slide_count(result) == 4
    slide1 = get_slide(result, 1)
    assert "Zeroth" in slide1


def test_add_multiple_slides():
    numbered = number_slides(SAMPLE)
    new_content = "## New A\n\n---\n\n## New B"
    result = add_slides(numbered, 2, new_content)
    assert slide_count(result) == 5


def test_no_front_matter():
    simple = "# Slide 1\n\n---\n\n# Slide 2\n"
    result = number_slides(simple)
    assert "<!-- slide 1 -->" in result
    assert "<!-- slide 2 -->" in result
    assert slide_count(result) == 2
