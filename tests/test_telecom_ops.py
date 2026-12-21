from telecom_ops.incidents import (generate_incidents, kpi_report,
                                   apply_automation_rules, automation_impact)

def test_generation_and_kpis():
    df = generate_incidents(2000, seed=1)
    assert len(df) == 2000
    k = kpi_report(df)
    assert 0 < k["sla_compliance_pct"] <= 100 and k["mttr_minutes"] > 0
    assert sum(v["incidents"] for v in k["by_category"].values()) == 2000

def test_rules_cover_all_incidents():
    df = apply_automation_rules(generate_incidents(2000, seed=2))
    assert df.automation_action.notna().all()
    impact = automation_impact(df)
    assert sum(impact["action_counts"].values()) == 2000
    assert impact["auto_closed_pct"] > 0 and impact["engineer_hours_saved"] > 0

def test_critical_never_auto_closed():
    df = apply_automation_rules(generate_incidents(3000, seed=3))
    bad = df[(df.priority == "P1_critical") & (df.automation_action == "auto_close_rpa")]
    assert len(bad) == 0
