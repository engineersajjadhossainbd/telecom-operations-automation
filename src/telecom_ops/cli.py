"""CLI: generate incidents, compute KPIs, apply automation rules, report + chart.
Usage: python -m telecom_ops.cli --n 5000 --out results/
"""
from __future__ import annotations
import argparse, json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .incidents import generate_incidents, kpi_report, apply_automation_rules, automation_impact

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=5000); ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="results")
    args = ap.parse_args(argv)
    df = apply_automation_rules(generate_incidents(args.n, args.seed))
    metrics = {"kpis": kpi_report(df), "automation": automation_impact(df)}
    os.makedirs(args.out, exist_ok=True)
    df.to_csv(os.path.join(args.out, "incidents_sample.csv"), index=False)
    json.dump(metrics, open(os.path.join(args.out, "metrics.json"), "w"), indent=2)
    cats = list(metrics["kpis"]["by_category"])
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    axes[0].barh(cats, [metrics["kpis"]["by_category"][c]["incidents"] for c in cats], color="#0B2C4A")
    axes[0].set_title("Incidents by category (30 days, simulated)"); axes[0].set_xlabel("Incidents")
    acts = metrics["automation"]["action_counts"]
    axes[1].bar(list(acts), list(acts.values()), color="#1E7B34")
    axes[1].set_title("Automation rules outcome"); axes[1].tick_params(axis="x", rotation=20)
    fig.tight_layout(); fig.savefig(os.path.join(args.out, "results.png"), dpi=150)
    print(json.dumps(metrics, indent=2)); return metrics

if __name__ == "__main__":
    main()
