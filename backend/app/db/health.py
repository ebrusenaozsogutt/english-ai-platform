from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.logging import logger
from app.db.session import engine


def check_database_health() -> bool:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        logger.warning("Database health check failed")
        return False

    return True
