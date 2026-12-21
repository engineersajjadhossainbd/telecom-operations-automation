"""Telecom incident-log analytics + auto-triage/escalation rules engine.

Generates a realistic synthetic incident log (categories, priorities, SLA
targets, resolution times), computes SOC/TOC KPIs, and applies automation
rules: auto-triage, escalation of SLA-breaching incidents, and auto-close
candidates. Synthetic data for method demonstration.
"""
from __future__ import annotations
import numpy as np
import pandas as pd

CATEGORIES = {"power_failure": (0.30, 240), "transmission_link": (0.22, 180),
              "hardware_fault": (0.16, 360), "software_alarm": (0.14, 120),
              "fiber_cut": (0.08, 480), "environmental": (0.10, 300)}  # (share, SLA min)
PRIORITIES = ["P1_critical", "P2_high", "P3_medium", "P4_low"]

def generate_incidents(n: int = 5000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    cats = list(CATEGORIES); shares = np.array([CATEGORIES[c][0] for c in cats])
    category = rng.choice(cats, size=n, p=shares / shares.sum())
    priority = rng.choice(PRIORITIES, size=n, p=[0.06, 0.24, 0.45, 0.25])
    sla = np.array([CATEGORIES[c][1] for c in category], dtype=float)
    sla *= np.where(priority == "P1_critical", 0.5, np.where(priority == "P2_high", 0.75, 1.0))
    # Log-normal resolution times; critical incidents handled faster on average
    speed = np.where(priority == "P1_critical", 0.55, np.where(priority == "P2_high", 0.8, 1.0))
    resolution = rng.lognormal(mean=np.log(sla * 0.55 * speed), sigma=0.65)
    created = pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.uniform(0, 30 * 24 * 60, n), unit="min")
    return pd.DataFrame({"incident_id": [f"INC{i:06d}" for i in range(n)],
                         "created_at": created, "category": category,
                         "priority": priority, "sla_minutes": sla,
                         "resolution_minutes": resolution.round(1),
                         "site_id": rng.integers(1, 850, n),
                         "auto_resolvable": rng.random(n) < 0.28})

def kpi_report(df: pd.DataFrame) -> dict:
    df = df.copy(); df["sla_met"] = df.resolution_minutes <= df.sla_minutes
    by_cat = df.groupby("category").agg(
        incidents=("incident_id", "count"), sla_pct=("sla_met", "mean"),
        mttr_min=("resolution_minutes", "mean")).round(3)
    return {"total_incidents": int(len(df)),
            "sla_compliance_pct": round(float(df.sla_met.mean() * 100), 2),
            "mttr_minutes": round(float(df.resolution_minutes.mean()), 1),
            "median_resolution_minutes": round(float(df.resolution_minutes.median()), 1),
            "p1_incidents": int((df.priority == "P1_critical").sum()),
            "by_category": {k: {"incidents": int(v.incidents),
                                "sla_pct": round(float(v.sla_pct * 100), 1),
                                "mttr_min": round(float(v.mttr_min), 1)}
                            for k, v in by_cat.iterrows()}}

def apply_automation_rules(df: pd.DataFrame) -> pd.DataFrame:
    """Rules engine: assign an automation action to every incident.

    R1 auto-close: auto-resolvable + low/medium priority  -> RPA auto-remediation
    R2 escalate:   P1/P2 predicted to breach SLA           -> duty-manager escalation
    R3 fast-track: power/fiber categories                  -> field-team dispatch
    R4 standard:   everything else                         -> normal queue
    """
    df = df.copy()
    def action(r):
        if r.auto_resolvable and r.priority in ("P3_medium", "P4_low"):
            return "auto_close_rpa"
        if r.priority in ("P1_critical", "P2_high") and r.resolution_minutes > r.sla_minutes:
            return "escalate_duty_manager"
        if r.category in ("power_failure", "fiber_cut"):
            return "dispatch_field_team"
        return "standard_queue"
    df["automation_action"] = df.apply(action, axis=1)
    return df

def automation_impact(df: pd.DataFrame, minutes_saved_per_auto_close: float = 18.0) -> dict:
    counts = df.automation_action.value_counts().to_dict()
    auto = int(counts.get("auto_close_rpa", 0))
    return {"action_counts": {k: int(v) for k, v in counts.items()},
            "auto_closed_pct": round(100 * auto / len(df), 1),
            "engineer_hours_saved": round(auto * minutes_saved_per_auto_close / 60, 1)}
