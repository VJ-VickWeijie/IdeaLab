"""Pure-Python teaching oracle for synthetic decision vectors.

This is not an ABAP interpreter and cannot establish equivalence with the
ABAP source, SAP runtime, DDIC, authorization, database, or business flow.
"""

from __future__ import annotations


def classify_order(amount_points: object, urgent_flag: object) -> str:
    """Return I (invalid), R (review), or A (automatic) per decision-table v1.0."""
    # bool is a subclass of int in Python; reject it explicitly for this fixture.
    if isinstance(amount_points, bool) or not isinstance(amount_points, int):
        return "I"
    if amount_points < 0:
        return "I"
    if not isinstance(urgent_flag, str) or urgent_flag not in ("", "U"):
        return "I"
    if urgent_flag == "U" or amount_points >= 5000:
        return "R"
    return "A"
