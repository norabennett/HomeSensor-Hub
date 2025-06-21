# HomeSensor Hub

A solo weekend project: a lightweight hub for aggregating readings from DIY home sensors (temperature, humidity, CO2, motion) with simple rules and a tiny web UI.

This repo tracks incremental progress in small, realistic commits. The implementation favors clarity over completeness; it’s meant as a scaffold to iterate on.

## Goals
- Collect sensor readings via a simple local HTTP API
- Store recent readings on disk (JSONL for now)
- Provide a tiny dashboard to view latest values
- Offer basic rule engine (e.g., alert if temp > threshold)

## Roadmap
- v0: Project skeleton, config scaffolding, logging
- v1: Ingest endpoint + JSONL storage
- v2: Minimal dashboard (vanilla HTML)
- v3: Rules runner + CLI
- v4: Export CSV, add tests

## Dev Notes
- Language: Python 3.11+
- No external services required
- Keep modules small and composable

## Quickstart
- Serve API/UI: `python -m hshub.app`
- CLI serve: `hshub serve --port 8787`
- Try ingest: see `scripts/sample_requests.http`
- Export CSV: `python scripts/export_csv.py`
