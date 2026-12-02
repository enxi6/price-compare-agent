"""Build per-day verified price history from the dated snapshots.

The merged snapshot (``data/site_snapshot.json``) is rolling: it
keeps only the latest observation per model, so it cannot answer
"is this price high or low". This module reconstructs one verified
price per model per day from the dated record, using exactly the
merge rules of ``price_agent.build_site_snapshot``:

- Identified stream only. Meta Catalog rows carry no identifier and
  can never enter the verified ranking (verified: the current merged
  snapshot has 0 matched meta-catalog rows out of 215 matched), so
  the Meta files contribute nothing to this page and are not read.
- Per day D, the identified pool is every identified row read on or
  before D: daily collector files dated <= D (each row's read date is
  its file date — collector rows all share the file's collected_at)
  plus hand-file rows whose own ``collected_at`` (PST) is <= D. A
  hand row added 2026-11-30 appears only from 2026-11-30, never
  earlier (DECISIONS 069/092/093).
- The pool is deduped exactly like the merge (``_exact_dedupe`` then
  ``_identified_dedupe``: newest read per merchant + identifier
  wins), ``EXCLUDED_IDENTIFIED`` applies, and matching is
  ``identity.match_offers`` — but against the identifiers that were
  verified *on day D* (``price_agent.identifier_history``), not
  today's catalog. Matching November quotes against today's catalog
  would backfill the ranking for the 104 models whose identifier
  was verified days after the Shopify sweep first returned it.
- One series point per model per day it actually had a matched
  offer: the lowest matched price, the matched merchant count, and
  the matched offers themselves. Days with no matched offer have
  no point at all — a gap, never a zero, never interpolated.

Promo annotation (DECISIONS 069: the K65 Plus $29.99 -> $129.99
trap — a promo ending reads as a price rise unless labelled):
- The Black Friday / Cyber Monday sale window is 2026-11-24 to
  2026-12-01. It is shaded on every chart and explained once.
- A point is labelled a sale price only when the evidence supports
  it: the model's low dropped inside the window *and* later
  returned to exactly its pre-window low. The return point is
  labelled "sale ended". A dip still in effect on the last day is
  labelled "window low, no post-window reading yet" — a statement
  of what the record holds, not a prediction.
- Any other move is just a move: no label, no invented promo.

Output: ``data/price_history.json`` — ``meta`` plus one entry per
model with at least one point. Days run from the first identified
file (2026-11-07) to the latest (2026-12-01): 25 days, just short
of the ~30 days DECISIONS 069 aimed at; the page says so plainly
and keeps growing daily.

Stdlib only.

Usage:
    python3 -m price_agent.build_price_history
    python3 -m price_agent.build_price_history --out data/price_history.json
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from .build_site_snapshot import (
    EXCLUDED_IDENTIFIED,
    _exact_dedupe,
    _identified_dedupe,
    _to_offer,
)
from .catalog import EVAL_SET, EvalProduct
from .identifier_history import identifiers_as_of, load_timeline
from .identity import match_offers, normalize_identifier

PST = ZoneInfo("America/Los_Angeles")
IDENTIFIED_GLOB = "data/eval_snapshots_identified_*.json"
HAND_FILE = "data/eval_snapshots_identified_hand_2026-11-07.json"
TIMELINE_PATH = "data/identifier_history.json"
DEFAULT_OUT = "data/price_history.json"

SALE_WINDOW_START = "2026-11-24"
SALE_WINDOW_END = "2026-12-01"


def _pst_date(iso_value: str) -> str:
    parsed = datetime.fromisoformat(iso_value.replace("Z", "+00:00"))
    return parsed.astimezone(PST).date().isoformat()


def _file_day(path: str) -> str | None:
    match = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(path))
    return match.group(1) if match else None


def _identified_row(row: dict, day: str) -> dict:
    """One identified row in merge shape, tagged with its read day."""
    return {
        "merchant": row["merchant"],
        "price": float(row["price"]),
        "title": row.get("title", ""),
        "url": row.get("url", ""),
        "collected_at": row.get("collected_at"),
        "identifier": row.get("identifier"),
        "identifier_kind": row.get("identifier_kind"),
        "source_tier": row.get("source_tier"),
        "source": row.get("source"),
        "in_stock": row.get("in_stock", True),
        "day": day,
    }


def load_identified_rows(
    data_dir: str = "data",
) -> tuple[list[dict], str, str]:
    """All identified rows, each tagged with its read day (PST).

    Daily collector files: every row shares the file's collected_at,
    so the read day is the file date. The hand file is cumulative
    with a stale file-level collected_at, so each row is dated by
    its own collected_at instead.
    Returns (rows, first_day, last_day).
    """
    rows: list[dict] = []
    pattern = os.path.join(data_dir, "eval_snapshots_identified_*.json")
    for path in sorted(glob.glob(pattern)):
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        is_hand = os.path.basename(path).startswith(
            "eval_snapshots_identified_hand_"
        )
        file_day = _file_day(path)
        for key, model_data in data.get("models", {}).items():
            for offer in model_data.get("offers", []):
                if is_hand:
                    day = _pst_date(
                        offer.get("collected_at")
                        or data["meta"]["collected_at"]
                    )
                else:
                    day = (
                        _pst_date(offer["collected_at"])
                        if offer.get("collected_at")
                        else file_day
                    )
                row = _identified_row(offer, day)
                row["model_key"] = key
                rows.append(row)
    days = sorted({row["day"] for row in rows})
    return rows, days[0], days[-1]


def _asof_product(product: EvalProduct, date: str,
                  timeline: dict) -> EvalProduct | None:
    """The catalog product as it stood on ``date``, or None if the
    model was not in the catalog yet."""
    state = identifiers_as_of(timeline, product.key, date)
    if state is None:
        return None
    status, identifiers = state
    return EvalProduct(
        key=product.key,
        brand=product.brand,
        model=product.model,
        variant=product.variant,
        category=product.category,
        identifiers=identifiers,
        identifier_sources={},
        status=status,
    )


def _matched_for_day(rows: list[dict], product: EvalProduct) -> list[dict]:
    """Matched identified rows for one model on one day, using the
    merge's dedupe and match rules verbatim."""
    kept = [
        row for row in _identified_dedupe(_exact_dedupe(rows))
        if row.get("identifier")
        and (
            product.key,
            row["merchant"].strip().casefold(),
            normalize_identifier(row["identifier"]),
        )
        not in EXCLUDED_IDENTIFIED
    ]
    offers = [_to_offer(row, row.get("collected_at") or "") for row in kept]
    matched, _suspected = match_offers(offers, product)
    matched_ids = {id(offer) for offer in matched}
    return [
        row for row, offer in zip(kept, offers)
        if id(offer) in matched_ids
    ]


def _annotate_promos(points: list[dict]) -> None:
    """Add promo notes to points where the record supports them.

    A sale price is labelled only when the low dropped inside the
    sale window and later returned to exactly its pre-window low:
    the dip points get a "sale price" note and the return point a
    "sale ended" note. A dip still in effect on the last day gets a
    "window low, no post-window reading yet" note. Anything else is
    left unlabelled — a move with no evidence is just a move.
    """
    if not points:
        return
    by_date = {point["date"]: point for point in points}
    pre_window = [
        point for point in points
        if point["date"] < SALE_WINDOW_START
    ]
    if not pre_window:
        return
    pre_low = pre_window[-1]["low"]
    window_points = [
        point for point in points
        if SALE_WINDOW_START <= point["date"] <= SALE_WINDOW_END
    ]
    dip = next(
        (point for point in window_points if point["low"] < pre_low),
        None,
    )
    if dip is None:
        return
    after = [
        point for point in points
        if point["date"] > dip["date"] and point["low"] == pre_low
    ]
    if after:
        returned = after[0]
        for point in window_points:
            if dip["date"] <= point["date"] < returned["date"]:
                point["note"] = (
                    f"Sale price {point['date']}–{returned['date']}: "
                    f"low ${point['low']:,.2f} during the Black Friday / "
                    f"Cyber Monday window, ended {returned['date']} "
                    f"(back to the pre-sale ${pre_low:,.2f})."
                )
        returned["note"] = (
            f"Sale ended: back to the pre-sale ${pre_low:,.2f} "
            f"(the ${dip['low']:,.2f} sale-window price ran "
            f"{dip['date']}–{returned['date']})."
        )
    else:
        for point in window_points:
            if point["date"] >= dip["date"] and point["low"] < pre_low:
                point["note"] = (
                    f"Low during the Black Friday / Cyber Monday window "
                    f"({SALE_WINDOW_START}–{SALE_WINDOW_END}). No reading "
                    f"after the window yet, so whether this price holds "
                    f"is unknown."
                )


def build_history(
    rows: list[dict] | None = None,
    timeline: dict | None = None,
    first_day: str | None = None,
    last_day: str | None = None,
    data_dir: str = "data",
) -> dict:
    """Compute the per-day verified history for every catalog model.

    ``rows`` are identified rows tagged with a read day (see
    ``load_identified_rows``); defaults load the real data files.
    Returns the ``data/price_history.json`` document.
    """
    if rows is None:
        rows, first_day, last_day = load_identified_rows(
            data_dir=data_dir
        )
    if timeline is None:
        timeline = load_timeline(
            os.path.join(data_dir, "identifier_history.json")
        )

    start = datetime.fromisoformat(first_day).date()
    end = datetime.fromisoformat(last_day).date()
    days: list[str] = []
    day = start
    while day <= end:
        days.append(day.isoformat())
        day += timedelta(days=1)

    rows_by_model: dict[str, list[dict]] = {}
    for row in rows:
        rows_by_model.setdefault(row["model_key"], []).append(row)

    models_out = []
    total_points = 0
    for product in EVAL_SET:
        model_rows = rows_by_model.get(product.key, [])
        if not model_rows:
            continue
        points = []
        for date in days:
            asof = _asof_product(product, date, timeline)
            if asof is None:
                continue
            pool = [row for row in model_rows if row["day"] <= date]
            if not pool:
                continue
            matched = _matched_for_day(pool, asof)
            if not matched:
                continue
            low = min(row["price"] for row in matched)
            points.append({
                "date": date,
                "low": low,
                "merchants": len({row["merchant"] for row in matched}),
                "in_stock_merchants": len({
                    row["merchant"] for row in matched
                    if row.get("in_stock", True)
                }),
                "offers": [
                    {
                        "merchant": row["merchant"],
                        "price": row["price"],
                        "in_stock": row.get("in_stock", True),
                    }
                    for row in sorted(
                        matched,
                        key=lambda r: (r["price"], r["merchant"]),
                    )
                ],
            })
        if not points:
            continue
        _annotate_promos(points)
        total_points += len(points)
        lows = [point["low"] for point in points]
        models_out.append({
            "key": product.key,
            "brand": product.brand,
            "model": product.model,
            "variant": product.variant,
            "category": product.category,
            "identifiers": dict(product.identifiers),
            "first_ranked_date": points[0]["date"],
            "days_with_data": len(points),
            "low_ever": min(lows),
            "high_ever": max(lows),
            "points": points,
        })

    return {
        "meta": {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "coverage_start": first_day,
            "coverage_end": last_day,
            "days": len(days),
            "sale_window": [SALE_WINDOW_START, SALE_WINDOW_END],
            "models_with_history": len(models_out),
            "total_points": total_points,
            "note": (
                "Verified-ranking rows only (identifier-matched offers). "
                "One point per model per day it actually had a matched "
                "offer; days with no matched offer are gaps, never zero. "
                "A model appears only from the day its identifier was "
                "verified in the catalog and its first matched row was "
                "read — earlier quotes are not backfilled. The Meta "
                "Catalog stream carries no identifiers and contributes "
                "no points. Sale-window labels appear only where a dip "
                "inside the Black Friday / Cyber Monday window later "
                "returned to its pre-window low."
            ),
        },
        "models": models_out,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build per-day verified price history."
    )
    parser.add_argument("--out", default=DEFAULT_OUT)
    args = parser.parse_args()
    result = build_history()
    with open(args.out, "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, ensure_ascii=False)
    meta = result["meta"]
    print(
        f"wrote {args.out}: {meta['models_with_history']} models with "
        f"history, {meta['total_points']} points over "
        f"{meta['days']} days "
        f"({meta['coverage_start']}–{meta['coverage_end']})"
    )


if __name__ == "__main__":
    main()
