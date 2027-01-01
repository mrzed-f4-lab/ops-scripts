"""Titles of the weekly reports."""


def clean(title: str) -> str:
    """Return the title without spaces at both ends."""
    return title.strip()


def short(title: str) -> str:
    """Return the first 40 characters."""
    return clean(title)[:40]
