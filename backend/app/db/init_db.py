"""Create the current application schema for a fresh installation."""
from sqlalchemy import text

from app.db.base import Base
from app.db.session import engine
from app.core.config import settings
from app.core.logging_config import get_logger

# import every model so Base.metadata knows about all tables
from app.models import (  # noqa: F401
    event, fl_round_record, geo_v2, gps_ping, historical_memory,
    live_ingestion, region, segment,
)

logger = get_logger(__name__)


def init_db() -> None:
    configured_database = settings.POSTGRES_DB.strip()
    if configured_database.casefold() == "fedrouteai":
        raise RuntimeError(
            "The original 'fedrouteai' database is protected. "
            "Configure this testing copy to use 'fedrouteai_to_frnd'."
        )

    with engine.begin() as conn:
        current_database = conn.execute(text("SELECT current_database()")).scalar_one()
        if current_database != configured_database:
            raise RuntimeError(
                f"Database safety check failed: connected to '{current_database}', "
                f"expected '{configured_database}'. No schema changes were made."
            )
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis"))
        Base.metadata.create_all(bind=conn)
    logger.info("Database schema initialized for '%s'.", configured_database)


if __name__ == "__main__":
    init_db()
