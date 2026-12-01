# Mini Project 4.1 — MQTT Publish/Subscribe and LPWAN Link-Budget Comparison

CE80762 Mobile Communications, Unit 4.

- **Part A** — an MQTT system (one sensor publisher, a dashboard subscriber, an alert subscriber)
  demonstrating topics, QoS 1, a retained message and a Last Will and Testament (LWT).
- **Part B** — a link-budget and battery-life comparison of NB-IoT, LTE-M and LoRaWAN for a
  200-sensor farm deployment, with a justified technology recommendation.

Assignment brief: `docs/reference/MC_MP_Unit4.pdf` (Mini Project 4.1).
Theory: `docs/reference/Unit4_MC.pdf` (Sections 4.2–4.4).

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
part_a_mqtt/          Part A scripts (MQTT)
part_b_link_budget/   Part B script and documented assumptions
tests/                pytest tests for the Part B calculations
scripts/              PowerShell helpers for the demo
evidence/             console logs, screenshots and generated tables/charts
docs/                 reference PDFs, demo guide and the report
```

## Running Part A

_To be completed in step 3–5._

## Running Part B

_To be completed in step 6–7._

## Tests

```powershell
pytest
```

## Deliverables checklist

- [ ] `sensor_publisher.py`, `dashboard_subscriber.py`, `alert_subscriber.py`
- [ ] Evidence: normal operation, retained message on a late subscriber, LWT on ungraceful disconnect
- [ ] `link_budget_compare.py` with comparison table
- [ ] Justification paragraph against the numbers and the Section 4.3 decision axes (`docs/report.md`)
