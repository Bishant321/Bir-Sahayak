# Individual project by Bishant Gharti Chhetri
"""Profile the fictional fixture and export three offline exploratory charts."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

import pandas as pd
import plotly.express as px

from studentbank.settings import ROOT
from studentbank.transactions import load_transactions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=ROOT / "data/sample_transactions.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "dist/exploration")
    args = parser.parse_args()
    raw = args.csv.read_bytes()
    frame = load_transactions(raw)
    # This is descriptive exploration, not a held-out performance measurement.
    frame["GBP"] = frame.amount_pence / 100
    profile = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "dataset_sha256": hashlib.sha256(raw).hexdigest(),
        "rows": len(frame), "source_columns": [c for c in frame if c not in {"GBP", "amount_pence"}],
        "validated_types": {c: str(t) for c, t in frame.dtypes.items()},
        "blank_counts": {c: int(frame[c].astype(str).str.strip().eq("").sum()) for c in frame},
        "null_counts": {c: int(n) for c, n in frame.isna().sum().items()},
        "duplicate_ids": int(frame.transaction_id.duplicated().sum()),
        "duplicate_descriptions": int(frame.description.duplicated().sum()),
        "date_range": [frame.date.min(), frame.date.max()],
        "total_pence": sum(int(v) for v in frame.amount_pence),
        "amount_pence_statistics": frame.amount_pence.describe().to_dict(),
        "reference_class_counts": frame.category.value_counts().to_dict() if "category" in frame else None,
        "interpretation": "Whole-fixture exploration of fictional spending; not representative student behaviour or model evaluation. Amounts are not classifier inputs."
    }
    plots = [px.histogram(frame, x="GBP", nbins=30, title="Distribution of fictional outgoing amounts",
                          labels={"GBP": "Outgoing amount (GBP)", "count": "Transactions"})]
    # Description length is available even for unlabelled uploaded fixtures.
    frame["description_length"] = frame.description.str.len()
    plots.append(px.scatter(frame, x="description_length", y="GBP", opacity=0.55,
                            title="Description length and fictional amount",
                            labels={"description_length": "Description length (characters)", "GBP": "Outgoing amount (GBP)"}))
    daily = frame.groupby("date", as_index=False).amount_pence.sum()
    daily["GBP"] = daily.amount_pence / 100
    plots.append(px.line(daily, x="date", y="GBP", markers=True, title="Daily fictional outgoing totals",
                         labels={"date": "Date", "GBP": "Total outgoing (GBP)"}))
    plots[0].update_yaxes(title_text="Transactions (count)")
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "profile.json").write_text(json.dumps(profile, indent=2) + "\n")
    html = '<!doctype html><html lang="en"><meta charset="utf-8"><title>StudentBank data exploration</title><body><h1>Fictional data exploration</h1><p>' + profile["interpretation"] + '</p>'
    for i, fig in enumerate(plots):
        html += fig.to_html(full_html=False, include_plotlyjs=True if i == 0 else False)
    (args.output / "exploration.html").write_text(html + '</body></html>')
    print(json.dumps({"rows": len(frame), "total_pence": profile["total_pence"], "output": str(args.output)}))


if __name__ == "__main__":
    main()
