"""Verify the raw cresci-stock-2018 files and write a JSON report.

Run from the project root:
    python3 src/data/verify_dataset.py

Input files (not in git, see .gitignore):
    data/raw/cresci-stock-2018/users.csv
    data/raw/cresci-stock-2018/botrepo/cresci-stock-2018.tsv

Output:
    artifacts/reports/cresci_stock_2018_verification.json
"""

from __future__ import annotations

import collections
import csv
import hashlib
import json
import statistics
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "cresci-stock-2018"
OUT = ROOT / "artifacts" / "reports" / "cresci_stock_2018_verification.json"

COLS = [
    "id", "name", "screen_name", "statuses_count", "followers_count",
    "friends_count", "favourites_count", "listed_count", "url", "lang",
    "time_zone", "location", "verified", "description", "created_at", "bot",
]
NUMERIC = ["statuses_count", "followers_count", "friends_count", "favourites_count", "listed_count"]
TEXT = ["screen_name", "name", "description"]
NA_LIKE = {"na", "n/a", "none", "null", "nan", "undefined"}
DATE_FMT = "%a %b %d %H:%M:%S %z %Y"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_users(path: Path):
    """Read users.csv. Return (well-formed rows, malformed rows)."""
    rows, malformed = [], []
    with path.open(newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f)
        header = next(reader)
        if header != COLS:
            raise ValueError(f"Unexpected header: {header}")
        for line_no, row in enumerate(reader, start=2):
            if len(row) == len(COLS):
                rows.append(dict(zip(COLS, row)))
            else:
                malformed.append({"line": line_no, "fields": len(row), "id": row[0] if row else ""})
    return rows, malformed


def load_tsv(path: Path) -> dict[str, str]:
    """Read the Bot Repository label file: '<id>\\t<bot|human>' per line."""
    labels = {}
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            uid, label = line.split("\t")
            labels[uid] = label
    return labels


def main() -> None:
    users_path = RAW / "users.csv"
    tsv_path = RAW / "botrepo" / "cresci-stock-2018.tsv"

    rows, malformed = load_users(users_path)
    tsv = load_tsv(tsv_path)

    # Agreement between the two label sources. Rows in users.csv use bot: 1/0.
    labelled = [r for r in rows if r["bot"] in ("0", "1")]
    users_labels = {r["id"]: ("bot" if r["bot"] == "1" else "human") for r in labelled}
    shared = sorted(set(users_labels) & set(tsv))
    disagreements = [i for i in shared if users_labels[i] != tsv[i]]

    # Primary dataset for the project: rows present in both files with the same label.
    ids_both = set(shared) - set(disagreements)
    data = [r for r in labelled if r["id"] in ids_both]

    def missing(col: str) -> dict:
        empty = sum(1 for r in data if r[col].strip() == "")
        return {"empty": empty, "empty_pct": round(100 * empty / len(data), 2),
                "na_like_token": sum(1 for r in data if r[col].strip().lower() in NA_LIKE)}

    numeric = {}
    for col in NUMERIC:
        vals = sorted(int(r[col]) for r in data)
        n = len(vals)
        numeric[col] = {
            "non_numeric": sum(1 for r in data if not r[col].strip().lstrip("-").isdigit()),
            "min": vals[0], "p25": vals[n // 4], "median": vals[n // 2], "p75": vals[3 * n // 4],
            "p95": vals[int(n * 0.95)], "p99": vals[int(n * 0.99)], "max": vals[-1],
            "zeros": sum(1 for v in vals if v == 0),
            "median_human": statistics.median(int(r[col]) for r in data if r["bot"] == "0"),
            "median_bot": statistics.median(int(r[col]) for r in data if r["bot"] == "1"),
        }

    dates = [datetime.strptime(r["created_at"], DATE_FMT) for r in data]
    years = collections.Counter(d.year for d in dates)
    text = {col: {"mean_len": round(statistics.mean(len(r[col]) for r in data), 1),
                  "median_len": statistics.median(len(r[col]) for r in data),
                  "max_len": max(len(r[col]) for r in data)}
            for col in TEXT}

    report = {
        "dataset": "cresci-stock-2018",
        "verified_on": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "source": {
            "users": "https://zenodo.org/records/2686862 (users.csv.zip), DOI 10.5281/zenodo.2686862",
            "labels": "https://botometer.osome.iu.edu/bot-repository/datasets/cresci-stock-2018/cresci-stock-2018.tar.gz",
            "papers": [
                "Cresci et al., $FAKE: Evidence of Spam and Bot Activity in Stock Microblogs on Twitter, ICWSM 2018",
                "Cresci et al., Cashtag Piggybacking, ACM TWEB 2019, DOI 10.1145/3313184",
            ],
            "zenodo_license": "CC BY 4.0",
            "bot_repository_terms": "Academic research only; entry says 'refer to the creator'; Twitter content policy applies",
            "label_method": "Signs of coordination (not manual annotation)",
        },
        "files": {
            "users.csv": {"sha256": sha256(users_path), "size_bytes": users_path.stat().st_size},
            "cresci-stock-2018.tsv": {"sha256": sha256(tsv_path), "size_bytes": tsv_path.stat().st_size},
        },
        "users_csv": {
            "columns": COLS,
            "rows_total": len(rows) + len(malformed),
            "rows_well_formed": len(rows),
            "rows_malformed": len(malformed),
            "malformed_rows": malformed,
            "malformed_rows_labelled": sum(1 for m in malformed if m["id"] in tsv),
            "labelled_rows": len(labelled),
            "labelled_counts": dict(collections.Counter(users_labels.values())),
        },
        "tsv_labels": {
            "rows": len(tsv),
            "unique_ids": len(set(tsv)),
            "counts": dict(collections.Counter(tsv.values())),
        },
        "label_agreement": {
            "shared_ids": len(shared),
            "disagreements": len(disagreements),
            "labelled_in_users_not_in_tsv": sorted(set(users_labels) - set(tsv)),
            "labelled_in_tsv_not_in_users": sorted(set(tsv) - set(users_labels)),
        },
        "primary_dataset": {
            "rows": len(data),
            "human": sum(1 for r in data if r["bot"] == "0"),
            "bot": sum(1 for r in data if r["bot"] == "1"),
            "bot_pct": round(100 * sum(1 for r in data if r["bot"] == "1") / len(data), 2),
            "rule": "Rows in users.csv with bot in {0,1} whose id is also in the TSV with the same label",
        },
        "missing": {c: missing(c) for c in COLS},
        "numeric": numeric,
        "categories": {
            "verified": dict(collections.Counter(r["verified"] or "<empty>" for r in data)),
            "lang_top10": collections.Counter(r["lang"] or "<empty>" for r in data).most_common(10),
            "lang_distinct": len({r["lang"] for r in data}),
            "time_zone_empty": sum(1 for r in data if not r["time_zone"].strip()),
            "time_zone_distinct_nonempty": len({r["time_zone"] for r in data if r["time_zone"].strip()}),
        },
        "text": text,
        "dates": {
            "bad": sum(1 for r in data if not r["created_at"].strip()),
            "min_year": min(years), "max_year": max(years),
            "by_year": dict(sorted(years.items())),
        },
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}")
    print(json.dumps({k: report[k] for k in ("primary_dataset", "label_agreement")}, indent=2))


if __name__ == "__main__":
    main()
