"""Tests for the identifier timeline (git history of catalog.py)."""

import pathlib

from price_agent.catalog import EVAL_SET
from price_agent.identifier_history import (
    identifiers_as_of,
    load_timeline,
    parse_catalog_source,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_parse_catalog_source_reproduces_current_catalog():
    text = (REPO_ROOT / "price_agent" / "catalog.py").read_text(
        encoding="utf-8"
    )
    parsed = parse_catalog_source(text)
    assert len(parsed) == len(EVAL_SET) == 600
    for product in EVAL_SET:
        entry = parsed[product.key]
        assert entry["status"] == product.status
        assert entry["identifiers"] == dict(product.identifiers)


def test_identifiers_as_of_returns_none_before_first_entry():
    timeline = load_timeline(str(REPO_ROOT / "data" / "identifier_history.json"))
    # ULT FIELD 5 entered the catalog already verified on 2026-11-15.
    assert identifiers_as_of(
        timeline, "sony-ult-field-5-black", "2026-11-14"
    ) is None
    status, identifiers = identifiers_as_of(
        timeline, "sony-ult-field-5-black", "2026-11-15"
    )
    assert status == "verified"
    assert identifiers == {
        "UPC": "027242931947", "MPN": "SRSULT50/B",
    }
    # PS5 Digital Slim: wrong UPC retracted 2026-11-08, true UPC
    # verified 2026-11-10 — the timeline must show the pending gap.
    assert identifiers_as_of(
        timeline, "sony-ps5-digital-825gb", "2026-11-09"
    ) == ("pending", {})
    status, identifiers = identifiers_as_of(
        timeline, "sony-ps5-digital-825gb", "2026-11-10"
    )
    assert status == "verified"
    assert identifiers["UPC"] == "711719021483"


def test_timeline_last_entry_matches_current_catalog():
    timeline = load_timeline(str(REPO_ROOT / "data" / "identifier_history.json"))
    for product in EVAL_SET:
        status, identifiers = identifiers_as_of(
            timeline, product.key, "2026-12-04"
        )
        assert status == product.status
        assert identifiers == dict(product.identifiers)
