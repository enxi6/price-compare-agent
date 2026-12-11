"""Tests for the per-day verified price history (DECISIONS 069/094)."""

import json
import os
import pathlib
import shutil

from price_agent.build_price_history import build_history
from price_agent.build_site import build_site

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = str(REPO_ROOT / "data")


def _row(model_key, merchant, price, identifier, day, source="test"):
    return {
        "model_key": model_key,
        "merchant": merchant,
        "price": price,
        "title": "test",
        "url": "https://example.com/x",
        "collected_at": f"{day}T12:00:00Z",
        "identifier": identifier,
        "identifier_kind": "UPC",
        "source_tier": 4,
        "source": source,
        "in_stock": True,
        "day": day,
    }


def _timeline(entries):
    """{key: [(date, status, identifiers)]} -> timeline dict."""
    return {
        "meta": {},
        "models": {
            key: [
                {"date": date, "status": status, "identifiers": ids}
                for date, status, ids in value
            ]
            for key, value in entries.items()
        },
    }


def test_no_backfill_before_verification():
    """A row read Nov 7 for a model verified Nov 15 produces no
    points before Nov 15 — the ranking did not exist yet."""
    timeline = _timeline({
        "sony-ult-field-5-black": [
            ("2026-11-15", "verified",
             {"UPC": "027242931947", "MPN": "SRSULT50/B"}),
        ],
    })
    rows = [
        _row("sony-ult-field-5-black", "Best Buy", 349.99,
             "027242931947", "2026-11-07"),
        _row("sony-ult-field-5-black", "Sony", 189.99,
             "027242931947", "2026-11-30"),
    ]
    result = build_history(rows, timeline, "2026-11-07", "2026-12-01")
    model = next(
        m for m in result["models"] if m["key"] == "sony-ult-field-5-black"
    )
    assert model["first_ranked_date"] == "2026-11-15"
    assert model["points"][0] == {
        "date": "2026-11-15", "low": 349.99, "merchants": 1,
        "in_stock_merchants": 1,
        "offers": [{"merchant": "Best Buy", "price": 349.99,
                    "in_stock": True}],
    }
    assert model["points"][-1]["low"] == 189.99
    assert model["points"][-1]["date"] == "2026-12-01"
    # No $179.99 patrol price anywhere: only rows count.
    assert all(p["low"] != 179.99 for p in model["points"])


def test_gap_days_have_no_points():
    """A model verified Nov 15 whose first row is read Nov 20 has
    no points Nov 15-19: gaps, not zeros."""
    timeline = _timeline({
        "sony-ult-field-3-black": [
            ("2026-11-15", "verified", {"UPC": "027242931886"}),
        ],
    })
    rows = [
        _row("sony-ult-field-3-black", "Sony", 129.99,
             "027242931886", "2026-11-20"),
    ]
    result = build_history(rows, timeline, "2026-11-07", "2026-12-01")
    model = next(
        m for m in result["models"] if m["key"] == "sony-ult-field-3-black"
    )
    assert model["first_ranked_date"] == "2026-11-20"
    assert model["days_with_data"] == 12  # Nov 20 - Dec 1
    assert all("low" in p and p["low"] > 0 for p in model["points"])


def test_promo_annotation_only_on_dip_and_return():
    """Dip inside the sale window + return to the pre-window low
    labels the dip as a sale and the return as its end. A dip with
    no return is a window low, not a promo claim."""
    timeline = _timeline({
        "samsung-galaxy-tab-s10-fe-128gb-gray": [
            ("2026-11-07", "verified", {"UPC": "887276992266"}),
        ],
        "sony-ult-field-5-black": [
            ("2026-11-15", "verified",
             {"UPC": "027242931947", "MPN": "SRSULT50/B"}),
        ],
    })
    rows = [
        _row("samsung-galaxy-tab-s10-fe-128gb-gray", "Datavision",
             429.00, "887276992266", "2026-11-21"),
        _row("samsung-galaxy-tab-s10-fe-128gb-gray", "Datavision",
             399.00, "887276992266", "2026-11-25"),
        _row("samsung-galaxy-tab-s10-fe-128gb-gray", "Datavision",
             429.00, "887276992266", "2026-11-26"),
        _row("sony-ult-field-5-black", "Best Buy", 349.99,
             "027242931947", "2026-11-16"),
        _row("sony-ult-field-5-black", "Sony", 189.99,
             "027242931947", "2026-11-30"),
    ]
    result = build_history(rows, timeline, "2026-11-07", "2026-12-01")
    by_key = {m["key"]: m for m in result["models"]}
    tab = by_key["samsung-galaxy-tab-s10-fe-128gb-gray"]
    by_date = {p["date"]: p for p in tab["points"]}
    assert by_date["2026-11-25"]["low"] == 399.00
    assert by_date["2026-11-25"]["note"].startswith("Sale price")
    assert "back to the pre-sale $429.00" in by_date["2026-11-26"]["note"]
    assert by_date["2026-11-26"]["note"].startswith("Sale ended")
    # Pre-window points carry no promo label at all.
    assert "note" not in by_date["2026-11-23"]
    field5 = by_key["sony-ult-field-5-black"]
    by_date = {p["date"]: p for p in field5["points"]}
    assert "No reading after the window yet" in by_date["2026-11-30"]["note"]
    assert "note" not in by_date["2026-11-29"]


def test_real_history_matches_merged_snapshot_on_dec_11():
    """The Dec 11 reconstruction must equal the merged snapshot's
    matched offers exactly — same merge rules, same day. Pinned
    to the latest coverage day; advance the date (and the
    coverage_end/days counts) on each daily refresh."""
    result = build_history(data_dir=DATA_DIR)
    snapshot = json.loads(
        (REPO_ROOT / "data" / "site_snapshot.json").read_text(
            encoding="utf-8"
        )
    )
    snap_matched = {
        m["key"]: sorted(
            (o["merchant"], o["price"]) for o in m["offers"]
            if not o["suspected"]
        )
        for m in snapshot["models"]
    }
    snap_matched = {k: v for k, v in snap_matched.items() if v}
    hist_dec8 = {}
    for model in result["models"]:
        points = [p for p in model["points"] if p["date"] == "2026-12-11"]
        if points:
            hist_dec8[model["key"]] = sorted(
                (o["merchant"], o["price"])
                for o in points[0]["offers"]
            )
    assert hist_dec8 == snap_matched
    assert len(hist_dec8) == 191
    assert sum(len(v) for v in hist_dec8.values()) == 212
    assert result["meta"]["coverage_start"] == "2026-11-07"
    assert result["meta"]["coverage_end"] == "2026-12-11"
    assert result["meta"]["days"] == 35


def test_real_hand_checked_models():
    """The three hand-checked models, against the raw daily files:
    WF-1000XM5 is a flat $199.99 Best Buy line from Nov 10 (the
    P.C. Richard $329.95 -> $178.99 move is Meta-stream only and
    must not appear); ULT FIELD 5 is $349.99 Nov 16-29 then
    $189.99, with no $179.99 point; M70F 43in is $499.99 from
    Nov 22 then $399.99 from Nov 30."""
    result = build_history(data_dir=DATA_DIR)
    by_key = {m["key"]: m for m in result["models"]}
    xm5 = by_key["sony-wf1000xm5-black"]
    assert xm5["first_ranked_date"] == "2026-11-10"
    assert xm5["days_with_data"] == 32  # Nov 10 – Dec 11; advance on refresh
    assert all(p["low"] == 199.99 for p in xm5["points"])
    assert all(
        o["merchant"] == "Best Buy"
        for p in xm5["points"] for o in p["offers"]
    )
    field5 = by_key["sony-ult-field-5-black"]
    by_date = {p["date"]: p for p in field5["points"]}
    assert by_date["2026-11-29"]["low"] == 349.99
    assert by_date["2026-11-30"]["low"] == 189.99
    assert all(p["low"] != 179.99 for p in field5["points"])
    m70f = by_key["samsung-smart-monitor-m70f-43-black"]
    by_date = {p["date"]: p for p in m70f["points"]}
    assert m70f["first_ranked_date"] == "2026-11-22"
    assert by_date["2026-11-29"]["low"] == 499.99
    assert by_date["2026-11-30"]["low"] == 399.99
    # Buds3 FE: the Silarius row is EXCLUDED_IDENTIFIED, so the
    # model has no verified history at all.
    assert "samsung-buds3-fe-black" not in by_key


def test_site_build_renders_history_pages(tmp_path):
    """The normal build renders the history index, per-model pages,
    and links them from product pages and the home page."""
    shutil.copy(
        REPO_ROOT / "data" / "site_snapshot.json",
        tmp_path / "site_snapshot.json",
    )
    shutil.copy(
        REPO_ROOT / "data" / "identifier_history.json",
        tmp_path / "identifier_history.json",
    )
    # The history builder reads the dated identified files from the
    # input's directory: link (not copy) the real ones in.
    for path in (REPO_ROOT / "data").glob(
        "eval_snapshots_identified_*.json"
    ):
        os.symlink(path, tmp_path / path.name)
    result = build_site(
        str(tmp_path / "site_snapshot.json"), str(tmp_path / "site")
    )
    assert result["history_models"] == 192  # 194 - 2 ranked phones removed 2026-12-11
    assert result["history_points"] == 5548  # 35 days; advance on refresh
    assert result["pages"] == 609 + 1 + 192  # 606 models + 3 + history index + history models
    history_index = (tmp_path / "site" / "history.html").read_text(
        encoding="utf-8"
    )
    assert "Coverage grows one day at a time" in history_index
    assert "P.C. Richard" in history_index
    field5 = (
        tmp_path / "site" / "history" / "sony-ult-field-5-black.html"
    ).read_text(encoding="utf-8")
    assert "$349.99" in field5 and "$189.99" in field5
    assert "No verified row" in field5
    assert "<svg" in field5
    product = (
        tmp_path / "site" / "products" / "sony-ult-field-5-black.html"
    ).read_text(encoding="utf-8")
    assert "history/sony-ult-field-5-black.html" in product
    home = (tmp_path / "site" / "index.html").read_text(encoding="utf-8")
    assert "history.html" in home
