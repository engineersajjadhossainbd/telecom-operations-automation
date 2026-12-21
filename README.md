# 📡 Telecom Operations Automation — Industry Case Studies

**RPA, analytics, and fault-management automation from operating telecom networks at national scale (ZTE SOC & Edotco TOC).**

[![Scale](https://img.shields.io/badge/Scale-84M_%2B_57M_subscribers_supported-0B2C4A?style=flat-square)](https://sajjad-shawon.vercel.app)
[![Author](https://img.shields.io/badge/Author-Sajjad_Hossain_Shawon-0B2C4A?style=flat-square)](https://github.com/engineersajjadhossainbd)

> ⚠️ **Repository status:** This is an industry case-study showcase. The automation work described was done inside employer operations environments (ZTE / Edotco), so proprietary code, data, and internal tooling are **not** published here; a synthetic-data analytics/rules implementation is included below. This repository documents the problems, approaches, and measured outcomes at a level appropriate for public sharing.

## 📌 Overview

For 7+ years I have operated critical telecom infrastructure in Bangladesh:

- **SOC Engineer, ZTE Corporation** (Feb 2025 – present) — supporting Grameenphone (~**84M subscribers**)
- **TOC Engineer, Edotco Group** (Jan 2022 – Jan 2025) — supporting Robi Axiata (~**57M subscribers**)

This repository summarizes the automation and analytics work from those roles — the field experience that now motivates my research on AI fault detection and predictive maintenance.

## 🧩 Case Study 1 — RPA Automation at ZTE SOC

- **Problem:** Repetitive manual tasks in service operations consumed engineer time needed for fault analysis.
- **Approach:** Developed **Robotic Process Automation (RPA)** for manual operational workflows; applied data analytics (SQL, Power BI) for system optimization; root-cause analysis to minimize recurring faults.
- **Outcome:** **40% reduction in manual workload**, **25% improvement in incident resolution time**, and **15% improvement in network uptime** (as recorded in my portfolio).

## 🧩 Case Study 2 — Incident & Energy Optimization at Edotco TOC

- **Problem:** High-volume incident handling across tower infrastructure — **20,000+ monthly service incidents** — while controlling operational cost and energy use.
- **Approach:** Real-time monitoring and incident handling; automation tools to improve operational efficiency; energy optimization across sites; led cross-functional field teams of 50+ in customer-complaints management.
- **Outcome:** **95% SLA compliance**, **20% faster service restoration**, and **15% OPEX reduction** through energy optimization.

## 🛠️ Tools & Skills

![UiPath](https://img.shields.io/badge/UiPath_RPA-FA4616?style=flat-square&logo=uipath&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

SCADA/HMI monitoring · alarm & event trend analysis · 24/7 SOC/TOC operations · ZTE Saver / VMAX · Huawei iMaster · BMC Remedy · GSM/LTE/5G network monitoring · incident, SLA & KPI management

**Certifications:** RPA with UiPath (LinkedIn Learning) · Power BI with Excel · Microsoft Office Specialist: Excel Expert · Certified Network Security Specialist (CNSS) — among 13 professional certifications.

## 🏆 Recognition

- ⭐ Star Performer, ZTE Corporation Bangladesh (Jan 2026)
- 🏅 Excellence in Performance Award, Edotco Group Bangladesh (Apr 2024)

## 🔗 Links

- 🌐 Portfolio: [sajjad-shawon.vercel.app](https://sajjad-shawon.vercel.app)
- 💼 LinkedIn: [sajjad-hossain-engineer](https://linkedin.com/in/sajjad-hossain-engineer)
- ✉️ Contact: [engineer.sajjad.hossain.bd@gmail.com](mailto:engineer.sajjad.hossain.bd@gmail.com)

---

*Operating networks at this scale taught me where faults hide — my research now builds AI to find them earlier: see [AI-Based Fault Detection for Wind-Turbine Systems](https://github.com/engineersajjadhossainbd/ai-fault-detection-wind-turbine).*

---

## 💻 Code in this repository

Runnable incident-analytics + automation rules engine (synthetic incident log; no employer data/code):

- `src/telecom_ops/incidents.py` — incident generator (6 categories, priorities, SLA targets), KPI report (SLA compliance, MTTR), rules engine (RPA auto-close, duty-manager escalation, field dispatch, standard queue), impact estimate
- `src/telecom_ops/cli.py` — end-to-end run, metrics + charts

```bash
pip install -r requirements.txt
python examples/run_demo.py
python -m pytest tests/ -q
```

### Example results (5,000 simulated incidents, 30 days)

![Results](results/results.png)

| KPI | Value |
|---|---|
| SLA compliance | 85.1% |
| MTTR | 147.6 min |
| Auto-closed by RPA rules | 960 incidents (19.2%) |
| Escalated to duty manager | 133 |
| Engineer hours saved (est.) | 288 h |

Full breakdown in `results/metrics.json`. MIT licensed.
