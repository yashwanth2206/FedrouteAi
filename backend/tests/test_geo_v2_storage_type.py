from sqlalchemy import create_engine
from sqlalchemy.dialects import postgresql
from sqlalchemy.schema import CreateTable

from app.db.base import Base
from app.models import event, fl_round_record, geo_v2, gps_ping, historical_memory, live_ingestion, region, segment  # noqa: F401
from app.models.geo_v2 import LineStringStorage


def test_geo_v2_metadata_initializes_on_sqlite_and_keeps_postgis_variant():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    geometry = Base.metadata.tables["geo_segment_metadata"].c.geometry.type
    assert isinstance(geometry, LineStringStorage)
    assert "TEXT" in str(geometry.dialect_impl(engine.dialect)).upper()

    ddl = str(CreateTable(Base.metadata.tables["geo_segment_metadata"]).compile(
        dialect=postgresql.dialect(),
    ))
    assert "geometry" in ddl
    assert "LINESTRING" in ddl
    assert "4326" in ddl