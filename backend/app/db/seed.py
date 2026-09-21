"""Idempotent baseline data for a fresh FedRouteAI installation."""
from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.logging_config import get_logger
from app.db.session import SessionLocal
from app.models.event import Event
from app.models.geo_v2 import GeoSegmentMetadata
from app.models.historical_memory import HistoricalMemory
from app.models.region import Region
from app.models.segment import Segment
from app.repositories.geo_v2_repository import GeoV2Repository
from app.services.geo_v2.network import load_overpass_json


logger = get_logger(__name__)
ROOT = Path(__file__).resolve().parents[3]
V1_DATA = ROOT / "data" / "raw" / "fedrouteai_dataset"
GEO_V2_DATA = ROOT / "data" / "geo_v2" / "beeramguda_roads.osm.json"


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def _seed_v1(db: Session) -> None:
    for row in _rows(V1_DATA / "road_network" / "regions.csv"):
        region = db.get(Region, row["region_id"])
        if region is None:
            db.add(Region(
                region_id=row["region_id"], pincode=int(row["pincode"]),
                center_lat=float(row["center_lat"]), center_lon=float(row["center_lon"]),
                segment_count=int(row["segment_count"]),
            ))

    db.flush()
    for row in _rows(V1_DATA / "road_network" / "segments.csv"):
        segment = db.get(Segment, row["segment_id"])
        if segment is None:
            db.add(Segment(
                segment_id=row["segment_id"], road_name=row["road_name"], road_type=row["road_type"],
                region_id=row["region_id"], pincode=int(row["pincode"]),
                start_lat=float(row["start_lat"]), start_lon=float(row["start_lon"]),
                end_lat=float(row["end_lat"]), end_lon=float(row["end_lon"]),
                segment_length_m=float(row["segment_length_m"]), number_of_lanes=int(row["number_of_lanes"]),
                road_width_m=float(row["road_width_m"]), max_speed_kmph=float(row["max_speed_kmph"]),
                road_direction=row["road_direction"], flood_prone=row["flood_prone"] == "True",
                neighbor_segments=row["neighbor_segments"],
            ))

    db.flush()
    for row in _rows(V1_DATA / "global" / "segment_historical_memory.csv"):
        existing = db.query(HistoricalMemory).filter_by(
            segment_id=row["segment_id"], hour_of_day=int(row["hour_of_day"]),
        ).one_or_none()
        if existing is None:
            db.add(HistoricalMemory(
                segment_id=row["segment_id"], hour_of_day=int(row["hour_of_day"]),
                avg_speed_kmph=float(row["avg_speed_kmph"]), std_speed_kmph=float(row["std_speed_kmph"]),
                avg_vehicle_count=float(row["avg_vehicle_count"]), uturn_rate=float(row["uturn_rate"]),
                sample_size=int(row["sample_size"]),
            ))

    for row in _rows(V1_DATA / "global" / "event_log.csv"):
        if db.get(Event, row["event_id"]) is None:
            db.add(Event(
                event_id=row["event_id"], event_type=row["event_type"], region_id=row["region_id"],
                primary_segment_id=row["primary_segment_id"], start_time=datetime.fromisoformat(row["start_time"]),
                end_time=datetime.fromisoformat(row["end_time"]), duration_hours=int(row["duration_hours"]),
                severity=float(row["severity"]), confidence=1.0,
                affected_neighbors=row["affected_neighbors"], source="ground_truth",
            ))


def _seed_geo_v2(db: Session) -> None:
    if not GEO_V2_DATA.is_file():
        logger.warning("Geo V2 source data is missing; skipping Geo V2 baseline import.")
        return
    exists = db.query(GeoSegmentMetadata.segment_id).filter_by(
        network_version=settings.GEO_V2_NETWORK_VERSION,
    ).first()
    if exists is None:
        network = load_overpass_json(GEO_V2_DATA)
        GeoV2Repository(db).replace_network(
            network,
            network_version=settings.GEO_V2_NETWORK_VERSION,
            network_source=settings.GEO_V2_NETWORK_SOURCE,
            imported_at=datetime.utcnow(),
        )
        logger.info("Imported Geo V2 baseline network.")


def seed_baseline() -> None:
    """Seed static baseline data without touching runtime observations."""
    with SessionLocal() as db:
        _seed_v1(db)
        db.commit()
        _seed_geo_v2(db)
        db.commit()
    logger.info("Baseline data is ready; runtime tables remain untouched.")
