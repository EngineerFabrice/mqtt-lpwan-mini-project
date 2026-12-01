# Mini Project 4.1 — MQTT Publish/Subscribe and LPWAN Link-Budget Comparison

CE80762 Mobile Communications, Unit 4.

- **Part A** — an MQTT system (one sensor publisher, a dashboard subscriber, an alert subscriber)
  demonstrating topics, QoS 1, a retained message and a Last Will and Testament (LWT).
- **Part B** — a link-budget and battery-life comparison of NB-IoT, LTE-M and LoRaWAN for a
  200-sensor farm deployment, with a justified technology recommendation.

Assignment brief: `docs/reference/MC_MP_Unit4.pdf` (Mini Project 4.1).
Theory: `docs/reference/Unit4_MC.pdf` (Sections 4.2–4.4).

> The brief and lecture notes are course materials and are not included in this repository.

## Team — Group 3

| Name | Role |
|---|---|
| Lucide Pascale ISINGIZWE MPUHWE | Group Leader |
| Fabrice NDAYISABA | Technical Implementation Lead |
| Jean de la Croix NIYONKURU | Technical Implementation Lead |
| Fortunee SHIMWAMUBYEYI | Project presentation |
| Lorraine MWIZA NDONGOZI | Unit 4 presentation |
| Moise HABIMANA | Member |
| Joseph MUGISHA | Member |
| Pacifique CYUZUZO | Member |

The full write-up is in [`docs/report.md`](docs/report.md).

## Requirements

- Windows 10/11, PowerShell
- Python 3.12
- Mosquitto 2.x running locally on port 1883 (tested with 2.1.4 as a Windows service)

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Check the broker:

```powershell
# window 1
& "C:\Program Files\mosquitto\mosquitto_sub.exe" -h localhost -t "setup/check" -v
# window 2
& "C:\Program Files\mosquitto\mosquitto_pub.exe" -h localhost -t "setup/check" -m "hello"
```

## Project layout

```
part_a_mqtt/          Part A scripts (MQTT); web_dashboard/ = optional browser view
part_b_link_budget/   Part B script and documented assumptions
tests/                pytest tests for the Part B calculations
scripts/              PowerShell helpers for the demo
evidence/             console logs, screenshots and generated tables/charts
docs/                 reference PDFs, demo guide and the report
```

## Running Part A

One command opens the three scripts in separate windows, subscribers first:

```powershell
.\scripts\run_demo.ps1 -ClearRetained -ClearLogs
```

| Demo | What to do | What you see |
|---|---|---|
| Normal operation (step 8) | nothing | Dashboard prints every reading; the alert window prints only `ALERT` lines (> 90.0) |
| Retained message (step 9) | Ctrl+C in the Dashboard window, then run `& '.venv\Scripts\python.exe' 'part_a_mqtt\dashboard_subscriber.py'` in it | `[RETAINED]` latest temperature and status appear immediately |
| LWT (step 10) | `.\scripts\kill_publisher.ps1` | Dashboard shows `STATUS OFFLINE` and the alert window shows `ALERT factory/line3 sensor OFFLINE`, both published by the broker |

Each script appends its output to `evidence/logs/<script>.log`. The alert subscriber also logs
every non-alert reading to its file (not the console) as proof it receives every reading.

Scripts can also be run by hand from the project root, e.g.
`python part_a_mqtt/sensor_publisher.py --help`.

**Lab Task 1** (second sensor): run the alert subscriber with
`--topic factory/line3/+` and start `python part_a_mqtt/extensions/humidity_publisher.py`.

## Running Part B

```powershell
python part_b_link_budget/link_budget_compare.py              # NB-IoT, LTE-M, LoRaWAN
python part_b_link_budget/link_budget_compare.py --redcap --sweep   # + 5G RedCap, n sweep
```

| Option | Meaning |
|---|---|
| `--redcap` | add 5G RedCap (Lab Task 5) |
| `--sweep` | path-loss exponent n = 2.5, 3.0, 3.5, 4.0 (Lab Task 6) |
| `--out DIR` | output folder (default `evidence/outputs`) |
| `--no-save` | print only |

Outputs in `evidence/outputs/` (ready to copy into the report or slides):

| File | Content |
|---|---|
| `part_b_output.txt` | full console output; every table is valid Markdown |
| `part_b_results.csv` | one row per technology, all numbers |
| `chart_coverage_margin.png` | margin at 8 km per technology |
| `chart_battery_life.png` | battery life with the 5-year target line |
| `chart_margin_vs_n.png` | margin vs path-loss exponent (needs `--sweep`) |

Every current, time and sleep value is an assumption documented with sources and confidence in
`part_b_link_budget/assumptions.md`.

## Web dashboard (optional extra)

A browser view of both parts, in `part_a_mqtt/web_dashboard/`. It does not change the
required scripts: it is one more MQTT subscriber (`factory/#`) and reuses `config.py` and
the Part B functions in `link_budget_compare.py`. It works offline (Chart.js is vendored).

```powershell
.\scripts\run_dashboard.ps1                    # or: python part_a_mqtt/web_dashboard/app.py
# -> http://localhost:5000
```

| Page | Shows |
|---|---|
| **Live Monitor** `/` | broker connection, sensor ONLINE/OFFLINE (toast when the LWT arrives), gauge, last 60 readings with the 90 C threshold, KPIs, alerts, event log with RETAINED badges, and a panel mapping the view to procedure steps 8-10 |
| **LPWAN Comparison** `/lpwan` | scenario, results table with pass/fail, MCL and path-loss formulas, margin and battery charts, slider for n (Lab Task 6), RedCap toggle (Lab Task 5), recommendation with the six Section 4.3 axes |

Opening the Live Monitor subscribes again, so the broker re-sends the retained temperature and
status, which appear labelled *restored from retained message* (step 9).
`/lpwan?n=4.0&redcap=1&theme=dark` opens a specific view. Screenshots:
`evidence/screenshots/dashboard_*.png`.

## Tests

```powershell
pytest
```

## Deliverables checklist

- [ ] `sensor_publisher.py`, `dashboard_subscriber.py`, `alert_subscriber.py`
- [ ] Evidence: normal operation, retained message on a late subscriber, LWT on ungraceful disconnect
- [ ] `link_budget_compare.py` with comparison table
- [ ] Justification paragraph against the numbers and the Section 4.3 decision axes (`docs/report.md`)
