"""Identifier history: what the catalog verified, and when.

The catalog's verified identifiers change over time (a model flips
pending -> verified when a second source states its identifier, a
model gains an MPN, a batch adds new models). The price-history page
must match each day's quotes against the identifiers that were
verified *on that day*: matching November quotes against today's
catalog would backfill the ranking for models verified weeks later
(103 of the 195 models with identifier-bearing quotes have Shopify
rows dated 2026-11-07 but verification dates of 2026-11-09..22 —
their ranking did not exist on Nov 7, and the history must not
pretend it did).

The record of when each identifier became verified lives in git:
``price_agent/catalog.py`` is append-only in practice and every
verification lands as a commit. This module parses that history
with ``ast`` (no regexes over source) and writes a compact timeline
file, ``data/identifier_history.json``:

    {"models": {"<key>": [{"date": "2026-11-09", "status": "verified",
                           "identifiers": {"UPC": "..."}}, ...]}}

One entry per change of (status, identifiers), dated by the commit
date (PST, the same day basis as the snapshot dates). A model with
no entry on or before a date did not exist in the catalog then.

Maintenance: regenerate the timeline whenever catalog.py gains a
verification or a new batch (``python3 -m
price_agent.identifier_history``). The test suite fails if the
timeline's last entry per model disagrees with the current catalog,
so a stale timeline cannot silently ship.

Stdlib only.
"""

from __future__ import annotations

import ast
import json
import os
import subprocess
from datetime import datetime, timezone

CATALOG_PATH = "price_agent/catalog.py"
DEFAULT_OUT = "data/identifier_history.json"


def parse_catalog_source(text: str) -> dict[str, dict]:
    """Parse catalog.py source into {key: {status, identifiers}}.

    Walks the AST for ``EvalProduct(...)`` calls and literal-evals
    their keyword arguments. Raises on any non-literal argument so a
    catalog the parser cannot read fails loudly instead of silently
    dropping models.
    """
    tree = ast.parse(text)
    products: dict[str, dict] = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        name = getattr(func, "id", None) or getattr(func, "attr", None)
        if name != "EvalProduct":
            continue
        kwargs = {}
        for kw in node.keywords:
            if kw.arg is None:
                raise ValueError("EvalProduct call with **kwargs")
            kwargs[kw.arg] = ast.literal_eval(kw.value)
        key = kwargs["key"]
        products[key] = {
            "status": kwargs.get("status", "pending"),
            "identifiers": dict(kwargs.get("identifiers") or {}),
        }
    return products


def _repo_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _git(*args: str, cwd: str) -> str:
    result = subprocess.run(
        ["git", *args], capture_output=True, text=True, cwd=cwd,
        check=True,
    )
    return result.stdout


def build_timeline(repo_root: str | None = None) -> dict:
    """Build the per-model identifier timeline from git history.

    Returns {"meta": {...}, "models": {key: [entries]}} where each
    entry is {"date", "status", "identifiers"} and entries are in
    chronological order with at most one per date (end-of-day state).
    """
    root = repo_root or _repo_root()
    log = _git(
        "log", "--reverse", "--format=%H %cI", "--", CATALOG_PATH,
        cwd=root,
    )
    commits = [line.split(" ", 1) for line in log.splitlines() if line]
    models: dict[str, list[dict]] = {}
    last_state: dict[str, tuple[str, dict]] = {}
    for commit_hash, commit_date in commits:
        # Committer date carries its own offset (-0800 here); the
        # date part is the PST date, matching the snapshot dates.
        date = commit_date[:10]
        text = _git(
            "show", f"{commit_hash}:{CATALOG_PATH}", cwd=root,
        )
        current = parse_catalog_source(text)
        for key, state in current.items():
            status = state["status"]
            identifiers = state["identifiers"]
            previous = last_state.get(key)
            if previous is None or previous != (status, identifiers):
                entries = models.setdefault(key, [])
                if entries and entries[-1]["date"] == date:
                    # Same-day follow-up commit: keep end-of-day.
                    entries[-1] = {
                        "date": date, "status": status,
                        "identifiers": identifiers,
                    }
                else:
                    entries.append({
                        "date": date, "status": status,
                        "identifiers": identifiers,
                    })
                last_state[key] = (status, identifiers)
    return {
        "meta": {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "source": "git log price_agent/catalog.py",
            "commits": len(commits),
            "models": len(models),
        },
        "models": models,
    }


def load_timeline(path: str = DEFAULT_OUT) -> dict:
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def identifiers_as_of(
    timeline: dict, key: str, date: str,
) -> tuple[str, dict] | None:
    """(status, identifiers) for a model on a date, or None if the
    model was not in the catalog yet. ``date`` is YYYY-MM-DD."""
    entries = timeline["models"].get(key)
    if not entries:
        return None
    state = None
    for entry in entries:
        if entry["date"] <= date:
            state = entry
        else:
            break
    if state is None:
        return None
    return state["status"], dict(state["identifiers"])


def main() -> None:
    timeline = build_timeline()
    with open(DEFAULT_OUT, "w", encoding="utf-8") as handle:
        json.dump(timeline, handle, indent=2, ensure_ascii=False)
    print(
        f"wrote {DEFAULT_OUT}: {timeline['meta']['models']} models, "
        f"{timeline['meta']['commits']} catalog commits"
    )


if __name__ == "__main__":
    main()
