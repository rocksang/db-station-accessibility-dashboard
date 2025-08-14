## DB Station Accessibility Dashboard

A Streamlit dashboard that displays real-time elevator and escalator status from Deutsche Bahn's FaSta API to support accessibility status (e.g., ACTIVE/INACTIVE) for mobility-impaired passengers.

---

## Purpose

The dashboard visualizes facility statuses for stations like Aachen Hbf (stationnumber 1) and Berlin Ostbahnhof (stationnumber 530), showing:
A table of facility details.
A bar chart of inactive facilities by station.
A line chart of inactive facilities over the last 7 days.

---

## Features
- **Live facility status** (elevators and escalators)
- **Data refresh every 15 minutes** using a scheduler
- **SQLite storage** to keep a historical record
- **Interactive dashboard** built with Streamlit and Plotly
- **Secure API key management** with `.env`
- **Easy deployment** and GitHub integration

---

## Tech Stack
- Python: `requests`, `schedule`, `pandas`
- Database: SQLite
- Frontend: Streamlit + Plotly
- Environment: `python-dotenv` for secret management
- Version Control: Git + GitHub



