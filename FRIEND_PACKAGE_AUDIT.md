# FedRouteAI Friend Package Audit

This audit describes the final portable package built from the current testing copy. No application source code was changed during packaging. The original `fedrouteai` project and database were not accessed.

## Packaging Policy

The archive is intentionally a runtime package, not a copy of the development machine. It includes backend/frontend source, launcher scripts, required static seed data, Beeramguda Geo V2 source data, the Geo V2 inference baseline, and trained model artifacts. It excludes development documentation, research-only bulk datasets, caches, virtual environments, dependency installations, and Git metadata.

## Inclusion Table

| Item | Included in ZIP? | Required? | Notes |
|---|---:|---:|---|
| backend source | Yes | Yes | FastAPI, models, services, bootstrap, and APIs |
| frontend source | Yes | Yes | React/Vite application source and configuration |
| `run_project.py` | Yes | Yes | Normal launcher |
| scripts | Yes | Yes | Existing simulator/import/support scripts |
| Geo V2 Beeramguda data | Yes | Yes | `data/geo_v2/beeramguda_roads.osm.json` |
| trained model artifacts | Yes | Yes | 22 physically present `.pt` files under `backend/app/ml/artifacts` |
| required static data | Yes | Yes | V1 seed CSVs and Geo V2 baseline CSV |
| `requirements.txt` | Yes | Yes | `backend/requirements.txt` |
| `package.json` | Yes | Yes | `frontend/package.json` |
| `backend/.env` | Yes | Yes for this tested copy | Contains only the isolated `fedrouteai_to_frnd` demo configuration and ingestion key |
| `backend/.env.example` | Yes | Yes | Same project-local configuration template |
| `README.md` | Yes | Useful | Project orientation |
| `HOW_TO_RUN_PROJECT.md` | Yes | Useful | Existing run instructions |
| `.venv` | No | No | Recreate on the friend laptop |
| `node_modules` | No | No | Recreate with `npm install` |
| `.git` and `.git/*` | No | No | Source-control metadata excluded |
| `docs/` | No | No for runtime | Explicitly excluded per packaging request |
| session files | No | No | `session-ses_ff68.md` and `session-ses_ff68_v2.md` excluded |
| `CLAUDE.md` | No | No | Explicitly excluded |
| `opencode.json` | No | No | Explicitly excluded |
| research-only bulk Geo V2 datasets | No | No | Multi-gigabyte generated datasets are not loaded by startup/runtime |
| calibration outputs | No | No | Research artifacts, not runtime dependencies |
| results outputs | No | No | Not required by the launcher/runtime |

## Exact Runtime Data Included

- `data/raw/fedrouteai_dataset/road_network/regions.csv`
- `data/raw/fedrouteai_dataset/road_network/segments.csv`
- `data/raw/fedrouteai_dataset/global/segment_historical_memory.csv`
- `data/raw/fedrouteai_dataset/global/event_log.csv`
- `data/geo_v2/beeramguda_roads.osm.json`
- `data/geo_v2/fedrouteai_dataset_geo_v2_ml_v1/normal_prehistory_baselines/train.csv`

The runtime seed does not include the large raw GPS training table and does not retrain or regenerate the model.

## Model Audit

The final package includes these 22 `.pt` files under `backend/app/ml/artifacts/`:

- `geo_v2/federated/practical-8r-2e-seed42/best_model.pt`
- `geo_v2/federated/practical-8r-2e-seed42/final_model.pt`
- `geo_v2/federated/robust-hc-prior2-powerw-30r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-hc-prior2-powerw-30r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-hc-prior2-unweighted-30r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-hc-prior2-unweighted-30r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-hs-prior2-unweighted-30r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-hs-prior2-unweighted-30r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-hs1-prior2-unweighted-30r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-hs1-prior2-unweighted-30r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-hs1-prior2-unweighted-40r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-hs1-prior2-unweighted-40r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-v2-hc-prior2-unweighted-40r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-v2-hc-prior2-unweighted-40r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-powerw-40r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-powerw-40r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-unweighted-40r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-unweighted-40r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-unweighted-bw3-22-40r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-unweighted-bw3-22-40r2e-seed42/final_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-unweighted-bw3-22-50r2e-seed42/best_model.pt`
- `geo_v2/federated/robust-v2-hs1-prior2-unweighted-bw3-22-50r2e-seed42/final_model.pt`

The configured runtime model is the `robust-v2-hs1-prior2-unweighted-bw3-22-50r2e-seed42/best_model.pt` file.

## Configuration Audit

`backend/.env` is included because this is the isolated testing/friend package and it contains only the project-local database name/user/password and live-ingestion key already used by the tested copy. It must not be reused for an unrelated production deployment. The friend must use only `fedrouteai_to_frnd`; the original `fedrouteai` database is off-limits.

## Final Archive

- Final ZIP path: `D:\fedrouteai_to_frnd.zip`
- Final ZIP size: 2,227,804 bytes
- Included file count: 498

## Previously Established Runtime Results

These are recorded from the completed runtime acceptance testing; packaging does not rerun or modify the database:

- Backend startup: passed
- Frontend startup: passed
- Automatic schema bootstrap: passed
- PostGIS initialization: passed
- Geo V2 Beeramguda geometry: passed
- Packaged model loading and prediction: passed
- Live ingestion: passed
- Idempotent restart: passed
- Backend regression suite: 118 passed
- Frontend regression suite: 47 passed

No Alembic command is required for normal startup. The normal command remains:

```powershell
python run_project.py
```
