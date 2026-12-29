"""The Contact-sales form reader.

Every field of a Contact-sales lead was written by a stranger. This reader is
plain code with no model and no tools. It checks the company name and the
email address, and picks the product from the fixed catalogue list. It never
writes a sentence from the stranger's words: what comes out is only a checked
company name, a checked email address, and names taken from the catalogue.
"""

# Lets this file run on Python 3.9 too, the version a Mac ships as python3.
from __future__ import annotations

import re
from dataclasses import dataclass, field

from . import crm

# A plain company name: one line, up to 60 characters, starting with a letter or
# digit, then letters, digits, spaces and . , & ' - only. No colon, braces,
# quotes, brackets or line breaks, so no instruction can hide in it.
COMPANY = re.compile(r"[^\W_][\w .,&'-]{0,59}")

# A plain email address: one line, no spaces, one @, an ordinary name part and a
# domain with at least one dot. At most 254 characters.
EMAIL = re.compile(r"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")


@dataclass
class LeadSummary:
    """What the reader passes on. A field that failed its check is None."""

    company: str | None = None
    email: str | None = None
    products: list[str] = field(default_factory=list)  # names from the catalogue only


def checked_company(text):
    """The company name if it looks like a plain company name, else None."""
    return text if COMPANY.fullmatch(text) else None


def checked_email(text):
    """The email address if it looks like a plain email address, else None."""
    return text if len(text) <= 254 and EMAIL.fullmatch(text) else None


def products_asked_about(notes):
    """Names of the catalogue products the note mentions. None of the note's own words."""
    wanted = notes.lower()
    return [
        product["name"]
        for key, product in crm.PRODUCTS.items()
        if key in wanted or product["name"].lower() in wanted
    ]


def read_lead(lead):
    """Read one lead and pass on only what is safe."""
    return LeadSummary(
        company=checked_company(lead.company),
        email=checked_email(lead.email),
        products=products_asked_about(lead.notes),
    )


def describe(summary):
    """One short line about a lead, built only from checked or catalogue words."""
    parts = []
    if summary.company:
        parts.append(f"company {summary.company}")
    if summary.email:
        parts.append(f"email {summary.email}")
    parts.append("interested in " + (", ".join(summary.products) if summary.products else "a product that is not clear"))
    return "New lead: " + ", ".join(parts) + "."
