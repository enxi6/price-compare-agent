"""Static-site generator for the price-compare website (Phase 2, v1).

Renders ``data/site_snapshot_*.json`` into a multi-page static site
(``site/`` by default): a home page with client-side search, one
compare page per model (400), a method-and-principles page, and a
coverage-and-gaps page. Stdlib only; re-runnable after every daily
refresh -- a failed render never publishes a half-finished page
(output goes to a temporary directory and is moved into place only
when every page renders).

Honesty rules enforced by this generator (DECISIONS 001/002):
- Snapshot offers carry no identifier, so the verified ranking is
  EMPTY on every product page until an identifier-returning source is
  connected. Offers are shown only in the clearly labeled
  title-matched ("suspected") table, never dressed up as a ranking.
- Every price carries its merchant, source link and fetch time.
  Anything older than 24h at generation time is labeled
  "Needs re-check". The snapshot date is shown prominently.
- Nothing is invented: unknown models say "not indexed"; models with
  no quotes say so; gaps are listed, not hidden.

Usage:
    python3 -m price_agent.build_site
    python3 -m price_agent.build_site --input data/site_snapshot.json --out site
"""

from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import tempfile
from datetime import datetime, timedelta, timezone

from . import build_price_history

DEFAULT_INPUT = "data/site_snapshot.json"
DEFAULT_OUT = "site"
STALE_AFTER_HOURS = 24.0

CSS = """
body{font-family:system-ui,-apple-system,'Segoe UI',sans-serif;max-width:960px;
margin:0 auto;padding:24px 16px;color:#1a1a1a;line-height:1.55}
a{color:#0b5fff}header{border-bottom:2px solid #1a1a1a;padding-bottom:12px;
margin-bottom:24px}nav a{margin-right:16px}.muted{color:#555;font-size:.9em}
.notice{background:#fff8e1;border:1px solid #e6c200;padding:12px 16px;
border-radius:6px;margin:16px 0}.warn{background:#fdecea;border:1px solid #d93025;
padding:12px 16px;border-radius:6px;margin:16px 0}
.ok{background:#e6f4ea;border:1px solid #137333;
padding:12px 16px;border-radius:6px;margin:16px 0}
table{border-collapse:collapse;width:100%;margin:12px 0}
th,td{border:1px solid #ddd;padding:8px;text-align:left;vertical-align:top}
th{background:#f2f2f2}tr:nth-child(even){background:#fafafa}
.tag{display:inline-block;padding:1px 8px;border-radius:10px;font-size:.85em;
background:#e8f0fe}.tag.pending{background:#fef3c7}.tag.stale{background:#fdecea}
.oos{color:#b3261e;font-weight:700}
input[type=search]{width:100%;padding:10px;font-size:1.05em;margin:12px 0}
.stat{font-size:1.4em;font-weight:700}footer{border-top:1px solid #ddd;
margin-top:40px;padding-top:12px;color:#555;font-size:.9em}
h1{font-size:1.6em}h2{font-size:1.25em;margin-top:28px}
"""

BASE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><style>{css}</style></head>
<body><header><nav>
<a href="{root}index.html">Home</a>
<a href="{root}method.html">Method &amp; principles</a>
<a href="{root}coverage.html">Coverage &amp; gaps</a>
<a href="{root}history.html">Price history</a>
</nav></header>
{body}
<footer><p>Prices are from our latest snapshot ({snapshot_date}). Quotes older
than 24 hours are labeled "Needs re-check". This site earns no commission
from any quote shown, runs no ads, and collects no data. See
<a href="{root}method.html">Method &amp; principles</a>.</p>
<p>Generated {generated_at} from {source_file}.</p></footer>
</body></html>"""


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def money(value: float) -> str:
    return f"${value:,.2f}"


def age_hours(collected_at: str, now: datetime) -> float:
    collected = datetime.fromisoformat(collected_at.replace("Z", "+00:00"))
    return (now - collected).total_seconds() / 3600.0


def freshness_label(collected_at: str, now: datetime) -> str:
    hours = age_hours(collected_at, now)
    if hours > STALE_AFTER_HOURS:
        return '<span class="tag stale">Needs re-check</span>'
    return '<span class="tag">Current</span>'


def render_page(title: str, body: str, root: str, snapshot_date: str,
                generated_at: str, source_file: str) -> str:
    return BASE.format(
        title=esc(title), css=CSS, root=root, body=body,
        snapshot_date=esc(snapshot_date), generated_at=esc(generated_at),
        source_file=esc(source_file),
    )


def stock_cell(offer: dict) -> str:
    """Availability label for one offer row. Missing in_stock means
    in stock (older snapshots predate the field)."""
    if offer.get("in_stock", True):
        return "<td>In stock</td>"
    return '<td class="oos">Out of stock</td>'


def offer_rows(model: dict, now: datetime) -> str:
    rows = []
    for offer in model["offers"]:
        rows.append(
            "<tr><td>{merchant}</td><td>{price}</td>"
            "{stock}"
            "<td>{total}</td><td>{title}</td>"
            "<td><a href=\"{url}\" rel=\"nofollow\">Source</a></td>"
            "<td>{fetched}<br>{fresh}</td></tr>".format(
                merchant=esc(offer["merchant"]),
                price=money(offer["price"]),
                stock=stock_cell(offer),
                total=(
                    f"{money(offer['price'])} + shipping unknown"
                    " (not included)"
                ),
                title=esc(offer["title"]),
                url=esc(offer["url"]),
                fetched=esc(offer["collected_at"][:16].replace("T", " ")),
                fresh=freshness_label(offer["collected_at"], now),
            )
        )
    return "\n".join(rows)


def verified_rows(model: dict, now: datetime) -> str:
    """Rows for the verified ranking: matched offers, stored order."""
    rows = []
    for rank, offer in enumerate(
        [o for o in model["offers"] if not o["suspected"]], start=1
    ):
        identifier = offer.get("identifier") or ""
        kind = offer.get("identifier_kind") or ""
        rows.append(
            "<tr><td>{rank}</td><td>{merchant}</td><td>{price}</td>"
            "{stock}"
            "<td>{total}</td><td>{title}</td>"
            "<td>{identifier}</td><td>{source}</td>"
            "<td>{fetched}<br>{fresh}</td></tr>".format(
                rank=rank,
                merchant=esc(offer["merchant"]),
                price=money(offer["price"]),
                stock=stock_cell(offer),
                total=(
                    f"{money(offer['price'])} + shipping unknown"
                    " (not included)"
                ),
                title=esc(offer["title"]),
                identifier=esc(f"{kind} {identifier}".strip()),
                source=esc(offer.get("source") or "meta-catalog"),
                fetched=esc(offer["collected_at"][:16].replace("T", " ")),
                fresh=freshness_label(offer["collected_at"], now),
            )
        )
    return "\n".join(rows)


def product_page(model: dict, now: datetime, snapshot_date: str,
                 generated_at: str, source_file: str,
                 has_history: bool = False) -> str:
    if model["status"] == "verified":
        id_html = "<p>Identifier verified: " + ", ".join(
            f"{esc(k)} {esc(v)}" for k, v in model["identifiers"].items()
        ) + "</p>"
        status_tag = '<span class="tag">Identifier verified</span>'
    else:
        id_html = (
            "<p>No verified UPC, EAN or MPN yet for this exact variant. "
            "Quotes below are title-matched only and are not a verified "
            "ranking.</p>"
        )
        status_tag = '<span class="tag pending">Identifier pending</span>'
    matched = [o for o in model["offers"] if not o["suspected"]]
    suspected = [o for o in model["offers"] if o["suspected"]]
    if matched:
        id_list = ", ".join(
            f"{esc(k)} {esc(v)}" for k, v in model["identifiers"].items()
        )
        ranking = (
            '<div class="ok"><p><strong>Verified ranking: '
            f"{len(matched)} identifier-matched offer(s).</strong> "
            f"These offers matched the verified identifier(s) for this "
            f"exact variant ({id_list}), ordered by delivered total. "
            "Shipping is unknown unless shown.</p></div>"
            "<h2>Verified ranking (identifier-matched)</h2>"
            "<table><tr><th>Rank</th><th>Merchant</th><th>Price</th>"
            "<th>Stock</th>"
            "<th>Landed total</th><th>Listing title</th>"
            "<th>Identifier</th><th>Source</th><th>Fetched</th></tr>"
            + verified_rows(model, now)
            + "</table>"
        )
    else:
        ranking = (
            '<div class="warn"><p><strong>Verified ranking: empty.</strong> No\n'
            "identifier-matched quotes exist in the latest snapshot, because the\n"
            "quote source we use does not return identifiers. Until an\n"
            "identifier-returning source is connected, this page shows\n"
            "title-matched offers only, clearly labeled as such.</p></div>"
        )
    if model["offers"]:
        if not suspected:
            table = (
                '<p class="muted">No additional title-matched offers.</p>'
            )
        else:
            suspected_intro = (
                "These additional offers matched by title only and are not "
                "in the verified ranking above."
                if matched else
                "These offers matched by title only. They are a price "
                "signal, not a verified same-product ranking: our quote "
                "source does not return identifiers, so no offer can enter "
                "the verified ranking yet."
            )
            table = (
                "<h2>Title-matched offers (suspected same product)</h2>"
                f"<p>{suspected_intro}</p>"
                "<table><tr><th>Merchant</th><th>Price</th>"
                "<th>Stock</th>"
                "<th>Landed total</th><th>Listing title</th>"
                "<th>Source</th><th>Fetched</th></tr>"
                + offer_rows(
                    {"offers": suspected}, now)
                + "</table>"
            )
    else:
        table = (
            '<div class="notice"><p><strong>No quotes in the latest '
            f"snapshot ({esc(snapshot_date)}).</strong> This model had no "
            "seller-direct quote in the latest sweep. It may be out of "
            "stock or not listed by the sources we check. That is not a "
            "claim that it is discontinued.</p></div>"
        )
    identified_note = ""
    if model.get("identified_source_file"):
        identified_note = (
            f" Identifier-bearing quotes: "
            f"{esc(model['identified_source_file'])} &middot; fetched "
            f"{esc((model.get('identified_collected_at') or '')[:16].replace('T', ' '))} UTC."
        )
    history_link = ""
    if has_history:
        history_link = (
            f"<p><a href=\"../history/{esc(model['key'])}.html\">"
            "Price history for this model</a> — lowest verified price "
            "per day, with gaps shown as gaps.</p>"
        )
    body = f"""<p><a href="../index.html">&larr; All models</a> &middot;
{esc(model['category'])}</p>
<h1>{esc(model['brand'])} {esc(model['model'])}</h1>
<p>{esc(model['variant'])} &middot; {status_tag}</p>
{id_html}
{ranking}
{history_link}
{table}
<p class="muted">Source snapshot: {esc(model['source_file'] or 'none')}
&middot; fetched {esc((model['source_collected_at'] or '')[:16].replace('T', ' '))} UTC.{identified_note}
Shipping is unknown for every offer above, so the landed total is a
lower bound: item price only, shipping not included. Tax is estimated
at $0.00. Check the merchant page before buying.</p>"""
    return render_page(
        f"{model['brand']} {model['model']} — price comparison",
        body, "../", snapshot_date, generated_at, source_file,
    )


def home_page(data: dict, now: datetime, snapshot_date: str,
              generated_at: str, source_file: str,
              has_history: bool = False) -> str:
    meta = data["meta"]
    models = data["models"]
    index = [
        {
            "key": m["key"],
            "brand": m["brand"],
            "model": m["model"],
            "variant": m["variant"],
            "category": m["category"],
            "identifiers": " ".join(m["identifiers"].values()),
        }
        for m in models
    ]
    from collections import Counter
    cats = Counter(m["category"] for m in models)
    cat_list = "".join(
        f"<li>{esc(c)}: {n} models</li>"
        for c, n in sorted(cats.items())
    )
    ranked_models = meta.get("verified_ranking_models", 0)
    matched_count = meta.get("matched_offers", 0)
    if ranked_models:
        notice = (
            f"<p><strong>Read this first:</strong> {ranked_models} of "
            f"{meta['models']} models now have a verified ranking from "
            f"identifier-matched quotes ({matched_count} matched "
            "offers). Every other product page shows title-matched "
            "offers only, clearly labeled. That is the rule working as "
            "designed, not a bug &mdash; see "
            '<a href="method.html">Method &amp; principles</a>.</p>'
        )
    else:
        notice = (
            "<p><strong>Read this first:</strong> our quote source "
            "does not return identifiers, so no offer on this site is in the "
            "verified ranking yet. Every product page shows title-matched offers "
            "only, clearly labeled. That is the rule working as designed, not a "
            "bug &mdash; see "
            '<a href="method.html">Method &amp; principles</a>.</p>'
        )
    history_line = (
        "<p><a href=\"history.html\">Price history</a> — daily lowest "
        "verified price per model since 2026-11-07, with gaps shown as "
        "gaps.</p>"
        if has_history else ""
    )
    body = f"""<h1>Buyer-side price comparison</h1>
<p>Compare prices for 400 standardized electronics models sold in the
US. Ranking is by delivered total price only. We earn no commission
from any quote shown, and commissions never affect ranking.</p>
<p><span class="stat">{meta['models']}</span> models &middot;
<span class="stat">{meta['verified_identifiers']}</span> verified identifiers
&middot; <span class="stat">{meta['pending_identifiers']}</span> pending
&middot; <span class="stat">{meta['total_offers']}</span> offers in the
latest snapshot (<strong>{esc(snapshot_date)}</strong>) &middot;
<span class="stat">{ranked_models}</span> models with a verified ranking
(<span class="stat">{matched_count}</span> matched offers)</p>
<div class="notice">{notice}</div>
{history_line}
<input type="search" id="q" placeholder="Search by product name, UPC or MPN&hellip;" autocomplete="off">
<div id="results"><p class="muted">Type to search all 400 models.</p></div>
<h2>Browse by category</h2><ul>{cat_list}</ul>
<script type="application/json" id="search-index">
{json.dumps(index, ensure_ascii=False)}
</script>
<script>
const INDEX = JSON.parse(document.getElementById('search-index').textContent);
const box = document.getElementById('q');
const out = document.getElementById('results');
box.addEventListener('input', () => {{
  const q = box.value.trim().toLowerCase();
  if (!q) {{ out.innerHTML = '<p class="muted">Type to search all 400 models.</p>'; return; }}
  const hits = INDEX.filter(m => (m.brand + ' ' + m.model + ' ' + m.variant + ' ' + m.category + ' ' + m.identifiers).toLowerCase().includes(q));
  if (!hits.length) {{ out.innerHTML = '<p><strong>Not indexed.</strong> We do not track this model yet. We never invent results.</p>'; return; }}
  out.innerHTML = '<ul>' + hits.map(m => '<li><a href="products/' + m.key + '.html">' + m.brand + ' ' + m.model + ' &mdash; ' + m.variant + '</a> <span class="muted">' + m.category + '</span></li>').join('') + '</ul>';
}});
</script>"""
    return render_page(
        "Price comparison — 400 electronics models (US)",
        body, "", snapshot_date, generated_at, source_file,
    )


METHOD_BODY = """<h1>Method &amp; principles</h1>
<p>How this site compares prices, what it can and cannot verify, and
where its money does and does not come from. No black-box scores.</p>

<h2>1. Ranking: delivered total, nothing else</h2>
<p>Offers in a verified ranking are ordered by delivered total:
item price + shipping + estimated tax &minus; discounts. Offers with
unknown shipping rank behind offers with known shipping, because an
unknown total is a lower bound, not a delivered price. Ties break by
delivery days, then seller rating. There is no composite score and no
"recommended for you".</p>

<h2>2. Same product means matching identifier</h2>
<p>Only a matching UPC, EAN, MPN or official SKU counts as the same
product. Similar titles go to the "suspected same product" appendix
and never enter the main ranking. An identifier is recorded only when
two independent sources state it for the exact variant (color, storage
and connectivity included). Identifiers are never invented, never
carried across variants, revisions or regions.</p>
<p><strong>Current state, stated plainly:</strong> {current_state}</p>

<h2>3. Data sources, in tiers</h2>
<p>Official APIs and feeds first, then affiliate catalogs, then
structured data, then read-only browser verification. A channel that
is blocked or prohibited by its terms of service stops there: no
bypassing verification, no fake identity, no rotating proxies.</p>
{identified_sources}
<p><strong>Amazon is not covered in v1.</strong> Its access wall is
treated as a permanent property of the retailer, not a temporary
failure. Only legitimate channels will ever be used (its official
API, or licensed data providers); none is live yet, and no Amazon
spend is approved.</p>

<h2>4. Which quotes count</h2>
<p>Only seller-direct or retailer-direct quotes: the merchant itself
selling the product. Marketplace and third-party seller rows are
excluded, even when cheaper. Only US-market goods (US MPN/UPC, sold by
US retailers). Only new units: used, refurbished and open-box are out
of scope for Phase 1. Bundles are excluded at snapshot time.</p>

<h2>5. Freshness</h2>
<p>Every price carries its merchant, source link and fetch time.
Prices are as of their snapshot date, shown on every page. Anything
older than 24 hours is labeled "Needs re-check" and is never
presented as a live price.</p>

<h2>6. Money and disclosure</h2>
<p>This site currently earns no commission from any quote shown. If
affiliate links are added later, they will be disclosed on this page
and will never affect ranking. There are no ads and no sponsored
placements. Ranking factors contain buyer interests only: total
price, delivery, reputation.</p>

<h2>7. Privacy</h2>
<p>This is a static site. No accounts, no login, no tracking, no data
collected. Search runs in your browser; nothing you type leaves the
page.</p>"""


def method_page(data: dict, snapshot_date: str, generated_at: str,
                source_file: str) -> str:
    meta = data["meta"]
    ranked_models = meta.get("verified_ranking_models", 0)
    matched_count = meta.get("matched_offers", 0)
    if ranked_models:
        current_state = (
            f"As of {snapshot_date}, {matched_count} offers across "
            f"{ranked_models} models are identifier-matched and appear "
            "in verified rankings. The remaining offers are "
            "title-matched only. New identifier-returning sources are "
            "added source by source; a model enters the verified "
            "ranking only when a quote's identifier matches its "
            "verified identifier."
        )
    else:
        current_state = (
            "our quote source (Meta Catalog search) returns no "
            "identifiers, so every offer on this site is currently "
            "title-matched only. The verified ranking is empty on "
            "every product page until an identifier-returning source "
            "is connected. The suspected table is shown as what it is "
            "&mdash; a price signal, not a verified ranking."
        )
    tier_names = {
        1: "Shopify public product JSON (tier 1)",
        2: "affiliate catalogs (tier 2)",
        3: "structured data from retailer spec pages (tier 3)",
        4: "browser-verified retailer spec pages (tier 4)",
    }
    tiers = sorted(
        {
            o.get("source_tier")
            for m in data["models"]
            for o in m["offers"]
            if not o["suspected"] and o.get("source_tier") in tier_names
        }
    )
    if tiers:
        identified_sources = (
            "<p>Identifier-bearing quotes currently come from "
            + ", ".join(tier_names[t] for t in tiers)
            + ".</p>"
        )
    else:
        identified_sources = ""
    body = METHOD_BODY.format(
        current_state=current_state,
        identified_sources=identified_sources,
    )
    return render_page(
        "Method & principles — price comparison",
        body, "", snapshot_date, generated_at, source_file,
    )


def coverage_page(data: dict, now: datetime, snapshot_date: str,
                  generated_at: str, source_file: str) -> str:
    meta = data["meta"]
    models = data["models"]
    from collections import Counter
    cats = Counter(m["category"] for m in models)
    ranked_models = meta.get("verified_ranking_models", 0)
    matched_count = meta.get("matched_offers", 0)
    cat_rows = "".join(
        f"<tr><td>{esc(c)}</td><td>{n}</td>"
        f"<td>{sum(1 for m in models if m['category'] == c and m['status'] == 'verified')}</td>"
        f"<td>{sum(1 for m in models if m['category'] == c and m['offers'])}</td>"
        f"<td>{sum(1 for m in models if m['category'] == c and any(not o['suspected'] for o in m['offers']))}</td></tr>"
        for c, n in sorted(cats.items())
    )
    model_rows = "".join(
        "<tr><td><a href=\"products/{key}.html\">{brand} {model}</a></td>"
        "<td>{status}</td><td>{n}</td><td>{matched}</td><td>{fetched}</td></tr>".format(
            key=esc(m["key"]),
            brand=esc(m["brand"]),
            model=esc(m["model"]),
            status=("Verified" if m["status"] == "verified" else "Pending"),
            n=len(m["offers"]),
            matched=sum(1 for o in m["offers"] if not o["suspected"]),
            fetched=esc((m["source_collected_at"] or "")[:16].replace("T", " ")),
        )
        for m in models
    )
    no_quotes = [m for m in models if not m["offers"]]
    no_quote_list = "".join(
        f"<li><a href=\"products/{esc(m['key'])}.html\">"
        f"{esc(m['brand'])} {esc(m['model'])}</a></li>"
        for m in no_quotes
    )
    stale = [
        m for m in models
        if m["offers"]
        and age_hours(m["offers"][0]["collected_at"], now)
        > STALE_AFTER_HOURS
    ]
    if ranked_models:
        ranking_gap = (
            f"<li><strong>Verified ranking populated for "
            f"{ranked_models} of {meta['models']} models "
            f"({matched_count} matched offers);</strong> the remaining "
            "models show title-matched offers only.</li>"
        )
    else:
        ranking_gap = (
            "<li><strong>The verified ranking is empty everywhere.</strong> All\n"
            f"{meta['total_offers']} offers are title-matched (suspected), because the\n"
            "quote source returns no identifiers. See the Method page.</li>"
        )
    body = f"""<h1>Coverage &amp; gaps</h1>
<p><span class="stat">{meta['models']}</span> models &middot;
<span class="stat">{meta['verified_identifiers']}</span> verified identifiers
&middot; <span class="stat">{meta['pending_identifiers']}</span> pending
&middot; <span class="stat">{meta['total_offers']}</span> offers &middot;
<span class="stat">{meta['models_with_offers']}</span> models with at least
one offer &middot; <span class="stat">{ranked_models}</span> models with a
verified ranking (<span class="stat">{matched_count}</span> matched offers).
Snapshot date: <strong>{esc(snapshot_date)}</strong>.</p>

<h2>Gaps, written truthfully</h2>
<ul>
<li><strong>{len(no_quotes)} models have no quotes</strong> in the latest
snapshot: <ul>{no_quote_list}</ul>They may be out of stock or not listed
by the sources we check. That is not a claim that they are discontinued.</li>
{ranking_gap}
<li><strong>{len(stale)} models have offers older than 24 hours</strong>
and are labeled "Needs re-check" on their pages.</li>
<li><strong>Amazon is not covered.</strong> See the Method page for why.</li>
<li><strong>{meta['pending_identifiers']} identifiers are pending.</strong>
Those models can only show title-matched offers until a second source
states their identifier.</li>
</ul>

<h2>Coverage by category</h2>
<table><tr><th>Category</th><th>Models</th><th>Verified</th>
<th>With offers</th><th>With verified ranking</th></tr>{cat_rows}</table>

<h2>Coverage by model</h2>
<table><tr><th>Model</th><th>Identifier</th><th>Offers</th><th>Matched</th>
<th>Latest fetch (UTC)</th></tr>{model_rows}</table>"""
    return render_page(
        "Coverage & gaps — price comparison",
        body, "", snapshot_date, generated_at, source_file,
    )


def history_chart(model: dict, days: list[str],
                  sale_window: list[str]) -> str:
    """SVG line chart of the daily lowest verified price.

    One polyline segment per run of consecutive days with data; a
    missing day breaks the line (never a zero, never interpolated).
    The Black Friday / Cyber Monday sale window is shaded.
    Annotated points are marked with a ring and carry the note as
    a tooltip. Pure SVG, no JavaScript, no external assets.
    """
    points = {p["date"]: p for p in model["points"]}
    lows = [p["low"] for p in model["points"]]
    lo, hi = min(lows), max(lows)
    pad = max((hi - lo) * 0.1, 1.0)
    ymin, ymax = lo - pad, hi + pad
    width, height = 880, 280
    pad_l, pad_r, pad_t, pad_b = 64, 16, 16, 30
    span = max(len(days) - 1, 1)

    def x_pos(index: int) -> float:
        return pad_l + index * (width - pad_l - pad_r) / span

    def y_pos(value: float) -> float:
        return pad_t + (ymax - value) * (height - pad_t - pad_b) / (
            ymax - ymin
        )

    day_index = {day: i for i, day in enumerate(days)}
    parts = [
        f'<svg width="{width}" height="{height}" '
        'viewBox="0 0 880 280" role="img" '
        'aria-label="Daily lowest verified price chart">'
    ]
    win_start, win_end = sale_window
    if win_start in day_index and win_end in day_index:
        x0 = x_pos(day_index[win_start])
        x1 = x_pos(day_index[win_end])
        parts.append(
            f'<rect x="{x0:.1f}" y="{pad_t}" width="{x1 - x0:.1f}" '
            f'height="{height - pad_t - pad_b}" fill="#fff3cd" />'
        )
        parts.append(
            f'<text x="{(x0 + x1) / 2:.1f}" y="{pad_t + 12}" '
            'text-anchor="middle" font-size="11" fill="#7a5b00">'
            "Black Friday / Cyber Monday window</text>"
        )
    parts.append(
        f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" '
        f'y2="{height - pad_b}" stroke="#ccc" />'
        f'<line x1="{pad_l}" y1="{height - pad_b}" '
        f'x2="{width - pad_r}" y2="{height - pad_b}" stroke="#ccc" />'
    )
    parts.append(
        f'<text x="{pad_l - 6}" y="{y_pos(hi):.1f}" text-anchor="end" '
        f'font-size="11">{money(hi)}</text>'
        f'<text x="{pad_l - 6}" y="{y_pos(lo):.1f}" text-anchor="end" '
        f'font-size="11">{money(lo)}</text>'
        f'<text x="{pad_l}" y="{height - 8}" font-size="11">'
        f"{esc(days[0])}</text>"
        f'<text x="{width - pad_r}" y="{height - 8}" font-size="11" '
        f'text-anchor="end">{esc(days[-1])}</text>'
    )
    # Polyline segments: consecutive days only; a gap breaks the line.
    run: list[dict] = []
    segments: list[list[dict]] = []
    prev_index = None
    for i, day in enumerate(days):
        point = points.get(day)
        if point is None or (prev_index is not None and i != prev_index + 1):
            if len(run) > 1:
                segments.append(run)
            elif len(run) == 1:
                segments.append(run)
            run = []
        if point is not None:
            run.append({**point, "_index": i})
        prev_index = i if point is not None else None
    if run:
        segments.append(run)
    for segment in segments:
        if len(segment) == 1:
            continue
        coords = " ".join(
            f"{x_pos(p['_index']):.1f},{y_pos(p['low']):.1f}"
            for p in segment
        )
        parts.append(
            f'<polyline points="{coords}" fill="none" '
            'stroke="#0b5fff" stroke-width="2" />'
        )
    for point in model["points"]:
        i = day_index[point["date"]]
        cx, cy = x_pos(i), y_pos(point["low"])
        note = point.get("note")
        ring = (
            ' stroke="#b3261e" stroke-width="2"'
            if note else ""
        )
        title = f"<title>{esc(note)}</title>" if note else ""
        parts.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" '
            f'fill="#0b5fff"{ring}>{title}</circle>'
        )
    parts.append("</svg>")
    return "".join(parts)


def history_model_page(model: dict, history_meta: dict, days: list[str],
                       snapshot_date: str, generated_at: str,
                       source_file: str) -> str:
    """One model's price history: chart + one row per coverage day."""
    points = {p["date"]: p for p in model["points"]}
    rows = []
    for day in days:
        point = points.get(day)
        if point is None:
            rows.append(
                f"<tr><td>{esc(day)}</td><td>&mdash;</td>"
                "<td>&mdash;</td><td>No verified row that day</td>"
                "<td></td></tr>"
            )
        else:
            offers = "<br>".join(
                f"{esc(o['merchant'])} {money(o['price'])}"
                + ("" if o["in_stock"] else " (out of stock)")
                for o in point["offers"]
            )
            rows.append(
                f"<tr><td>{esc(day)}</td><td>{money(point['low'])}</td>"
                f"<td>{point['merchants']}</td><td>{offers}</td>"
                f"<td>{esc(point.get('note', ''))}</td></tr>"
            )
    if model["first_ranked_date"] > days[0]:
        gap_note = (
            f"<p>No verified ranking before "
            f"{esc(model['first_ranked_date'])}: the model's identifier "
            "was not verified yet, or no matched row had been read. "
            "The line starts there. That is a gap in the record, not "
            "a zero.</p>"
        )
    else:
        gap_note = ""
    body = f"""<p><a href="../history.html">&larr; All price histories</a>
&middot; <a href="../products/{esc(model['key'])}.html">Current
comparison for this model</a></p>
<h1>{esc(model['brand'])} {esc(model['model'])} — price history</h1>
<p>{esc(model['variant'])} &middot; {esc(model['category'])} &middot;
lowest verified price per day, {esc(history_meta['coverage_start'])}
to {esc(history_meta['coverage_end'])} ({history_meta['days']} days).
Only identifier-matched offers count; days with no matched offer
are gaps, never zero.</p>
{gap_note}
{history_chart(model, days, history_meta['sale_window'])}
<p class="muted">Lowest ever in this window:
{money(model['low_ever'])} &middot; highest daily low:
{money(model['high_ever'])} &middot; days with data:
{model['days_with_data']} of {history_meta['days']}.</p>
<p class="muted">The shaded band is the Black Friday / Cyber Monday
sale window ({esc(history_meta['sale_window'][0])}–
{esc(history_meta['sale_window'][1])}). A dip inside the band that
later returns to its pre-sale level is labelled as a sale ending;
a return to the old level is not a price rise. Any other move is
just a move — no promo label is invented for it.</p>
<table><tr><th>Date</th><th>Lowest verified</th><th>Merchants</th>
<th>Matched offers</th><th>Note</th></tr>
{''.join(rows)}</table>"""
    return render_page(
        f"{model['brand']} {model['model']} — price history",
        body, "../", snapshot_date, generated_at, source_file,
    )


def history_index_page(history: dict, snapshot_date: str,
                       generated_at: str, source_file: str) -> str:
    """Index of every model with a verified price history."""
    meta = history["meta"]
    rows = "".join(
        "<tr><td><a href=\"history/{key}.html\">{brand} {model}</a></td>"
        "<td>{first}</td><td>{days}</td><td>{low}</td>"
        "<td>{low_ever}</td><td>{high_ever}</td></tr>".format(
            key=esc(m["key"]),
            brand=esc(m["brand"]),
            model=esc(m["model"]),
            first=esc(m["first_ranked_date"]),
            days=m["days_with_data"],
            low=money(m["points"][-1]["low"]),
            low_ever=money(m["low_ever"]),
            high_ever=money(m["high_ever"]),
        )
        for m in history["models"]
    )
    body = f"""<h1>Price history</h1>
<p>Daily lowest <strong>verified</strong> price per model — only
identifier-matched offers count. Coverage:
<strong>{esc(meta['coverage_start'])}</strong> to
<strong>{esc(meta['coverage_end'])}</strong>
({meta['days']} days, {meta['models_with_history']} models with a
history, {meta['total_points']} daily points). This is 25 days of
verified history, just short of the ~30 days this page was held for:
it is early December, so the page is live now and keeps growing one
day at a time. Nothing is padded to look longer.</p>
<div class="notice"><p><strong>How to read it.</strong> A model
appears only on days it actually had a matched offer; a missing day
is a gap in the line and a "No verified row" entry in the table —
never a zero, never interpolated. A model enters its history only
from the day its identifier was verified and its first matched row
was read; earlier quotes are not backfilled. Title-matched
(suspected) quotes never appear here: the P.C. Richard
WF-1000XM5 $329.95 &rarr; $178.99 move around 2026-11-30, for
example, is a feed quote with no identifier, so it is not on the
WF-1000XM5 chart — that chart is a flat $199.99 Best Buy line.</p>
<p>The shaded band on every chart is the Black Friday / Cyber
Monday sale window (2026-11-24–2026-12-01). A dip inside the band
that later returns to its pre-sale level is labelled as a sale
ending; the return is not a price rise. A dip still in effect on
the last day is labelled as a window low with no post-window
reading yet. Any other move carries no promo label.</p></div>
<table><tr><th>Model</th><th>History from</th><th>Days with data</th>
<th>Latest low</th><th>Lowest in window</th>
<th>Highest daily low</th></tr>{rows}</table>"""
    return render_page(
        "Price history — verified daily lows",
        body, "", snapshot_date, generated_at, source_file,
    )


def build_site(input_path: str, out_dir: str) -> dict:
    """Render the whole site into a temp dir, then move it into place."""
    with open(input_path, encoding="utf-8") as handle:
        data = json.load(handle)
    now = datetime.now(timezone.utc)
    generated_at = now.isoformat()
    snapshot_date = data["meta"]["snapshot_date"]
    source_file = os.path.basename(input_path)

    # Price history (DECISIONS 069/094): computed from the dated
    # identified files and the identifier timeline, and persisted
    # as data/price_history.json next to the input snapshot. If the
    # timeline is missing the history pages are skipped with a
    # warning — the rest of the site still builds.
    history = None
    history_path = os.path.join(
        os.path.dirname(os.path.abspath(input_path)),
        "price_history.json",
    )
    timeline_path = os.path.join(
        os.path.dirname(os.path.abspath(input_path)),
        "identifier_history.json",
    )
    if os.path.exists(timeline_path):
        history = build_price_history.build_history(
            data_dir=os.path.dirname(os.path.abspath(input_path))
        )
        with open(history_path, "w", encoding="utf-8") as handle:
            json.dump(history, handle, indent=2, ensure_ascii=False)
    else:
        print(
            "warning: no identifier_history.json next to the input; "
            "skipping price history pages"
        )
    history_keys = (
        {m["key"] for m in history["models"]} if history else set()
    )
    history_days: list[str] = []
    if history:
        start = datetime.fromisoformat(
            history["meta"]["coverage_start"]
        ).date()
        end = datetime.fromisoformat(
            history["meta"]["coverage_end"]
        ).date()
        day = start
        while day <= end:
            history_days.append(day.isoformat())
            day += timedelta(days=1)

    tmp = tempfile.mkdtemp(prefix="price-compare-site-")
    try:
        os.makedirs(os.path.join(tmp, "products"))
        pages = {}
        pages["index.html"] = home_page(
            data, now, snapshot_date, generated_at, source_file,
            has_history=bool(history))
        pages["method.html"] = method_page(
            data, snapshot_date, generated_at, source_file)
        pages["coverage.html"] = coverage_page(
            data, now, snapshot_date, generated_at, source_file)
        for model in data["models"]:
            pages[f"products/{model['key']}.html"] = product_page(
                model, now, snapshot_date, generated_at, source_file,
                has_history=model["key"] in history_keys)
        if history:
            os.makedirs(os.path.join(tmp, "history"))
            pages["history.html"] = history_index_page(
                history, snapshot_date, generated_at, source_file)
            for model in history["models"]:
                pages[f"history/{model['key']}.html"] = (
                    history_model_page(
                        model, history["meta"], history_days,
                        snapshot_date, generated_at, source_file)
                )
        for rel, content in pages.items():
            path = os.path.join(tmp, rel)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(content)
        if os.path.isdir(out_dir):
            shutil.rmtree(out_dir)
        shutil.move(tmp, out_dir)
    except Exception:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    return {
        "pages": len(pages),
        "models": len(data["models"]),
        "offers": data["meta"]["total_offers"],
        "matched_offers": data["meta"].get("matched_offers", 0),
        "verified_ranking_models": data["meta"].get(
            "verified_ranking_models", 0
        ),
        "history_models": len(history_keys),
        "history_points": (
            history["meta"]["total_points"] if history else 0
        ),
        "out_dir": out_dir,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render the price-compare static site."
    )
    parser.add_argument("--input", default=DEFAULT_INPUT)
    parser.add_argument("--out", default=DEFAULT_OUT)
    args = parser.parse_args()
    result = build_site(args.input, args.out)
    print(
        f"wrote {result['pages']} pages to {result['out_dir']}/ "
        f"({result['models']} models, {result['offers']} offers, "
        f"{result['matched_offers']} matched in "
        f"{result['verified_ranking_models']} verified rankings, "
        f"{result['history_models']} models with price history, "
        f"{result['history_points']} history points)"
    )


if __name__ == "__main__":
    main()
