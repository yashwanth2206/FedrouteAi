# FedRouteAI Friend Run Guide

This package is the tested FedRouteAI testing copy. Run all commands from the extracted project root.

## Requirements

Install these on Windows:

- Python 3.12 or newer
- Node.js 18 or newer, including npm
- PostgreSQL with the PostGIS extension
- PowerShell

A GPU is not required for the packaged inference runtime. Do not retrain the model.

## First-Time Setup

1. Extract the package to a writable folder.
2. Create the Python environment and install the existing dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

3. Install frontend dependencies:

```powershell
Set-Location frontend
npm install
Set-Location ..
```

4. Create the PostgreSQL role and database if they do not already exist. These commands target only the testing database:

```sql
CREATE USER fedrouteai_to_frnd WITH PASSWORD 'root';
CREATE DATABASE fedrouteai_to_frnd OWNER fedrouteai_to_frnd;
```

If the role or database already exists, leave it unchanged. Enable PostGIS in `fedrouteai_to_frnd` if the local PostgreSQL installation requires it:

```sql
CREATE EXTENSION IF NOT EXISTS postgis;
```

5. Confirm `backend\.env` contains:

```dotenv
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=fedrouteai_to_frnd
POSTGRES_USER=fedrouteai_to_frnd
POSTGRES_PASSWORD=root
LIVE_INGEST_API_KEY=abhirama_fedrouteai_company_secret_key
```

The application must never be configured with the original `fedrouteai` database.

## Normal Startup

```powershell
python run_project.py
```

This starts the FastAPI backend and Vite frontend. On backend startup, the application automatically verifies the configured database, enables PostGIS, creates missing tables, imports the packaged static baseline, and seeds missing reference data. No Alembic command is required for normal startup.

Open:

- Frontend: http://127.0.0.1:5173
- Traffic map: http://127.0.0.1:5173/map
- Backend: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs

If port 5173 is busy, the launcher may use another available frontend port. Use the URL printed in the terminal.

## Live Simulator

The normal V1 live simulator can be run with ingestion for ten ticks:

```powershell
$env:LIVE_INGEST_API_KEY = "abhirama_fedrouteai_company_secret_key"
python run_project.py --backend-only --with-ingestion --simulator-ticks 10
```

The map demo controls use these vehicle-count choices:

- `100`: small test run
- `250`: medium demonstration run
- `1000`: full demonstration run

These are vehicle counts for the controlled Geo V2 demo. The standalone launcher simulator defaults to 1,000 observations per tick and can be limited with `--simulator-ticks`.

## Geo V2 Beeramguda

Open the Traffic Map and choose `Geo V2 — Beeramguda`. This mode loads the real packaged Geo V2 network from the backend using `network_source=osm_geo_v2`.

To test Beeramguda vehicles and predictions:

1. Select `Geo V2 — Beeramguda`.
2. Select route origin and destination on the Beeramguda map.
3. Calculate a route.
4. Start the Geo V2 demo from the route demonstration controls.
5. The demo uses the packaged Beeramguda network and trained Geo V2 model.

The `Old Map` mode remains available as a fallback and uses the original V1 network/live simulator stream.

## Stop and Restart

Press `Ctrl+C` in the launcher terminal. Start it again with:

```powershell
python run_project.py
```

Startup is idempotent. Existing tables, baseline records, and runtime data are preserved.

## Troubleshooting

### PostgreSQL is not running
Start the PostgreSQL Windows service and confirm port 5432 is listening. Do not point the application at `fedrouteai`.

### Database connection failure
Check `backend\.env`, confirm the role/database are named `fedrouteai_to_frnd`, and verify that PostGIS is installed. The application creates its schema automatically; do not run Alembic for normal startup.

### Python interpreter mismatch
Run `python --version`, recreate `.venv` with Python 3.12 or newer, activate it, and reinstall `backend\requirements.txt`.

### Frontend dependencies are missing
From the project root run:

```powershell
Set-Location frontend
npm install
Set-Location ..
```

### Port already in use
Use the existing launcher port options, for example:

```powershell
python run_project.py --backend-port 8010 --frontend-port 5180
```

### Model artifact missing
Do not retrain or replace the model. Confirm that the packaged file exists at:

```text
backend\app\ml\artifacts\geo_v2\federated\robust-v2-hs1-prior2-unweighted-bw3-22-50r2e-seed42\best_model.pt
```

### No vehicles on Geo V2
The normal V1 simulator uses V1 segment IDs and is intended for `Old Map`. Use the existing route-based Geo V2 demo for Beeramguda vehicles and predictions.
